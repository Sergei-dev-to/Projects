"""Energy-conserving emission and correlated-noise mass tracking controls.

This point-emitter model does not identify outgoing flux noise with horizon
fluctuations. Its Poisson counts are not thermal bosonic counting statistics.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import binom


def jump_operators(rates, step):
    """rates[m,q-1] is the rate for losing q mass-grid units."""
    rates = np.asarray(rates, float)
    if rates.ndim != 2 or not np.all(np.isfinite(rates)) or np.any(rates < 0) or step < 0:
        raise ValueError("Finite nonnegative rates and step required")
    dimension, channels = rates.shape
    if np.any(rates[np.arange(dimension)[:, None] < np.arange(1, channels+1)]):
        raise ValueError("Cannot emit more energy than the source contains")
    probability = step*rates.sum(axis=1)
    if np.any(probability > 1):
        raise ValueError("Step permits more than unit emission probability")
    operators = [np.diag(np.sqrt(1-probability))]
    for q in range(1, channels+1):
        operator = np.zeros((dimension, dimension))
        columns = np.arange(q, dimension)
        operator[columns-q, columns] = np.sqrt(step*rates[columns, q-1])
        operators.append(operator)
    return operators


def emission_unitary(operators):
    """Energy-sector Householder completion; environment-major ordering."""
    dimension = len(operators[0])
    full_size = dimension*len(operators)
    isometry = np.vstack(operators)
    unitary = np.eye(full_size)
    for m in range(dimension):
        initial = np.zeros(full_size)
        initial[m] = 1
        difference = initial-isometry[:, m]
        norm = np.linalg.norm(difference)
        if norm > 1e-15:
            direction = difference/norm
            unitary -= 2*np.outer(direction, direction)
    return unitary


def quantum_outcomes(rho, operators, efficiency):
    """Unnormalized source states conditional on vacuum or each seen energy."""
    if not 0 <= efficiency <= 1:
        raise ValueError("Efficiency must be in [0,1]")
    emitted = [k @ rho @ k.conj().T for k in operators[1:]]
    no_click = operators[0] @ rho @ operators[0].conj().T
    no_click += (1-efficiency)*sum(emitted, np.zeros_like(no_click))
    return [no_click]+[efficiency*state for state in emitted]


def diagonal_outcomes(prior, rates, step, efficiency):
    """Independent classical filter, derived by enumerating energy losses."""
    prior, rates = np.asarray(prior), np.asarray(rates)
    dimension, channels = rates.shape
    outcomes = np.zeros((channels+1, dimension))
    outcomes[0] = prior*(1-step*rates.sum(axis=1))
    for q in range(1, channels+1):
        probability = step*rates[q:, q-1]*prior[q:]
        outcomes[0, :dimension-q] += (1-efficiency)*probability
        outcomes[q, :dimension-q] = efficiency*probability
    return outcomes


def count_filter_coefficients(energies, rates, derivatives):
    """Discrete spectral integrals; rates already include bin widths."""
    energies, rates, derivatives = map(np.asarray, (energies, rates, derivatives))
    if np.any(rates <= 0):
        raise ValueError("Positive rates required in retained channels")
    k = -np.dot(energies, derivatives)
    noise = np.dot(energies**2, rates)
    information = np.dot(derivatives/rates, derivatives)
    return float(k), float(noise), float(information)


def variance_derivative(variance, k, noise, information, efficiency):
    return (2*(1-efficiency)*k*variance+(1-efficiency)*noise
            -efficiency*information*variance**2)


def gaussian_observation_step(variance, energies, rates, derivatives, efficiency, step):
    """Independent Gaussian joint-covariance construction for one Euler step.

    Counts have covariance f*rate*dt and recoil/count covariance -omega*f*rate*dt.
    The update uses a Schur complement, not the simplified Riccati identity.
    """
    energies, rates, derivatives = map(np.asarray, (energies, rates, derivatives))
    k = -np.dot(energies, derivatives)
    process_noise = np.dot(energies**2, rates)
    predicted = (1+k*step)**2*variance+process_noise*step
    if efficiency == 0:
        return float(predicted)
    response = efficiency*derivatives*step
    observation = np.outer(response, response)*variance+np.diag(efficiency*rates*step)
    cross = (1+k*step)*variance*response-efficiency*energies*rates*step
    return float(predicted-cross @ np.linalg.solve(observation, cross))


def stationary_variance(k, noise, information, efficiency):
    if not 0 < efficiency <= 1 or information <= 0 or noise < 0:
        raise ValueError("Positive efficiency/information and nonnegative noise required")
    linear = (1-efficiency)*k
    return float((linear+np.sqrt(linear**2+efficiency*(1-efficiency)*information*noise))
                 /(efficiency*information))


def evaporation_variance(mass_ratio, initial_variance, alpha, beta, fisher, efficiency):
    """Poisson linear-noise solution with L=alpha/M^2, Q=beta/M^3, J=fisher/M^3.

    The independent variable is log(M_initial/M). Physical time, not the
    source mass itself, drives the stochastic process before this change.
    """
    ratios = np.atleast_1d(np.asarray(mass_ratio, float))
    if np.any(ratios <= 0) or np.any(ratios > 1) or alpha <= 0:
        raise ValueError("Require positive alpha and 0 < mass ratios <= 1")
    times = -np.log(ratios)
    if times.max() == 0:
        return np.full_like(ratios, initial_variance)
    solution = solve_ivp(lambda _, v: variance_derivative(v, 2*alpha, beta, fisher,
                                                         efficiency)/alpha,
                         [0, times.max()], [initial_variance], dense_output=True,
                         rtol=2e-11, atol=2e-12)
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.sol(times)[0]


def prior_variance_rate(masses, prior, energies, rate_table, efficiency):
    """Exact dt=0 rate of mean posterior variance for an arbitrary mass prior.

    rate_table[m,q] includes energy quadrature weights. Bayes conditioning
    on an observed energy shifts the source mass by that SAME energy.
    No Gaussian-prior closure or derivatives of the spectrum are used here.
    """
    masses, prior, energies, rate_table = map(np.asarray, (masses, prior, energies, rate_table))
    center = np.dot(masses, prior)
    average_rate = prior @ rate_table
    centered_rate = (prior*(masses-center)) @ rate_table
    noise = np.dot(energies**2, average_rate)
    drift_covariance = np.dot(energies, centered_rate)
    valid = average_rate > 0
    information_gain = np.sum((centered_rate[valid]-energies[valid]*average_rate[valid])**2
                              /average_rate[valid])
    return float(noise-2*drift_covariance-efficiency*information_gain)


def thermal_split_distribution(occupation, efficiency, max_count):
    """Joint P(total emitted, observed) from a geometric mode and vacuum loss.

    The omitted geometric tail is returned, not silently renormalized.
    """
    if occupation < 0 or not 0 <= efficiency <= 1 or max_count < 0:
        raise ValueError("Invalid occupation, efficiency or cutoff")
    total = np.arange(max_count+1)
    geometric = (occupation/(1+occupation))**total/(1+occupation)
    observed = total.copy()
    joint = geometric[:, None]*binom.pmf(observed[None, :], total[:, None], efficiency)
    tail = (occupation/(1+occupation))**(max_count+1)
    return joint, float(tail)


def thermal_filter_coefficients(energies, mode_rates, occupations, derivatives, efficiency):
    """Coefficients (a,b,c) in Vdot=-a*V^2+2*b*V+c for thermal boson modes.

    derivatives are d occupation/d source mass at FIXED physical mode.
    mode_rates count independent wavepacket modes per unit time. Finite
    efficiencies refer to a vacuum multiport split of each radiation mode.
    """
    energies, mode_rates, n, dn = map(np.asarray, (energies, mode_rates, occupations, derivatives))
    if not 0 <= efficiency <= 1 or np.any(n <= 0) or np.any(mode_rates < 0):
        raise ValueError("Positive retained occupations and valid mode rates/efficiency required")
    denominator = 1+efficiency*n
    a = np.sum(mode_rates*efficiency*dn**2/(n*denominator))
    b = -np.sum(mode_rates*(1-efficiency)*energies*dn/denominator)
    c = np.sum(mode_rates*(1-efficiency)*energies**2*n*(1+n)/denominator)
    return float(a), float(b), float(c)


def scale_free_thermal_coefficients(z, weights, occupation, derivative, mass, efficiency,
                                    kappa=8*np.pi):
    """Integrate one scale-free mode family; z=kappa*M*omega.

    Supply actual greybody occupations before making a black-hole claim.
    Frequency-independent vacuum-port efficiency is assumed.
    """
    return thermal_filter_coefficients(np.asarray(z)/(kappa*mass),
                                       np.asarray(weights)/(2*np.pi*kappa*mass),
                                       occupation, np.asarray(derivative)*z/mass,
                                       efficiency)


def benchmarks():
    ratios = [1, .8, .5, .2]
    rows = []
    for f in (0, .01, .1, 1):
        rows.append(dict(efficiency=f, mass_ratios=ratios,
                         known_initial_mass_variance=evaporation_variance(ratios, 0, 6, 24, 8, f).tolist(),
                         uncertain_initial_mass_variance=evaporation_variance(ratios, 100, 6, 24, 8, f).tolist(),
                         stationary_variance=None if f == 0 else stationary_variance(12, 24, 8, f)))
    n, f = 4, .17
    return dict(status="unitary emitter and filtering controls; not validated black-hole dynamics",
                poisson_boltzmann_shape=dict(kappa=1, alpha=6, beta=24, fisher=8, rows=rows),
                thermal_single_mode=dict(occupation=n, efficiency=f,
                                         observed_count_variance=f*n*(1+f*n),
                                         recoil_observation_covariance=-f*n*(1+n),
                                         mean_conditional_emitted_count_variance=(1-f)*n*(1+n)/(1+f*n)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(benchmarks(), indent=2)
    if args.output:
        args.output.write_text(serialized+"\n", encoding="ascii")
        print(f"Wrote {args.output}")
    else:
        print(serialized)
