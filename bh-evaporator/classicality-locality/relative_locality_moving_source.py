"""Moving Hartree background and its three-mode fluctuation candidate.

Finite-N instantaneous matrix checks are separate from a finite-time error
bound. No source-dependent regulator-uniform bound is claimed by this code.
"""

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.special import gammaln
from scipy.sparse.linalg import expm_multiply
from relative_locality_parity import oscillator, chirped_vacuum
from relative_locality_fluctuation import native_rectangle, native_odd_mask


def hartree_coefficients(frame):
    covariance = .5 * (frame @ frame.T).real
    qvar, pvar = covariance[0, 0], covariance[1, 1]
    return 1 - qvar, 2 * qvar - pvar


def quadratic_coefficients(frames):
    q = (frames[:, 0, 0] + 1j * frames[:, 0, 1]) / np.sqrt(2)
    p = (frames[:, 1, 0] + 1j * frames[:, 1, 1]) / np.sqrt(2)
    c = [np.sqrt(2) * q[0]**2, q[0] * q[1], np.sqrt(2) * q[1]**2]
    d = [np.sqrt(2) * p[0]**2, p[0] * p[1], np.sqrt(2) * p[1]**2]
    diagonal = [2 * abs(c[0])**2 - 2 * np.real(c[0] * d[0].conjugate()),
                -4 * np.real(c[1] * d[1].conjugate()),
                2 * abs(c[2])**2 - 2 * np.real(c[2] * d[2].conjugate())]
    pair = [2 * c[0]**2 - 2 * c[0] * d[0], -4 * c[1] * d[1],
            2 * c[2]**2 - 2 * c[2] * d[2]]
    return np.array(diagonal), np.array(pair)


def moving_rhs(time, state):
    frames = state[:8].reshape(2, 2, 2)
    frame_dot = []
    for frame in frames:
        a, b = hartree_coefficients(frame)
        frame_dot.append(np.array([[0, 2*a], [-2*b, 0]]) @ frame)
    diagonal, pair = quadratic_coefficients(frames)
    z, c0 = state[8:11], state[11:14]
    z_dot = -1j * (pair + 2 * diagonal * z + pair.conj() * z**2)
    c0_dot = -.5j * pair.conj() * z * c0
    return np.concatenate([np.array(frame_dot).ravel(), z_dot, c0_dot])


def moving_solution(theta, times, rtol=1e-11, atol=1e-13):
    times = np.asarray(times, dtype=float)
    if times.ndim != 1 or len(times) == 0 or times[0] < 0 or np.any(np.diff(times) <= 0):
        raise ValueError("Times must be nonnegative and strictly increasing")
    frames = np.array([[[1., 0.], [theta, 1.]], np.eye(2)])
    initial = np.concatenate([frames.ravel(), np.zeros(3), np.ones(3)]).astype(complex)
    if times[-1] == 0:
        states = initial[:, None]
    else:
        solution = solve_ivp(moving_rhs, (0., times[-1]), initial, t_eval=times,
                             rtol=rtol, atol=atol, method="DOP853")
        if not solution.success:
            raise RuntimeError(solution.message)
        states = solution.y
    z, c0 = states[8:11], states[11:14]
    return {"times": times, "states": states,
            "probability": 1 - np.sqrt(1 - np.abs(z[1])**2),
            "normalization": np.abs(c0)**2 / np.sqrt(1 - np.abs(z)**2)}


def moving_operator_triples(cap, frames):
    cutoff = cap + 3
    q, p = oscillator(cutoff)
    eye = sparse.eye(cutoff, format="csr")
    qs, ps = [], []
    for i, frame in enumerate(frames):
        qi = frame[0, 0] * q + frame[0, 1] * p
        pi = frame[1, 0] * q + frame[1, 1] * p
        qs.append(sparse.kron(qi, eye, format="csr") if i == 0 else sparse.kron(eye, qi, format="csr"))
        ps.append(sparse.kron(pi, eye, format="csr") if i == 0 else sparse.kron(eye, pi, format="csr"))
    modes = [(a, total-a) for total in range(0, cap+1, 2) for a in range(total+1)]
    selected = [a*cutoff+b for a, b in modes]
    qops = [qs[0] @ qs[0], qs[1] @ qs[1], qs[0] @ qs[1]]
    pops = [ps[0] @ ps[0], ps[1] @ ps[1], ps[0] @ ps[1]]
    triples = [tuple(op[selected, :][:, selected].tocsc() for op in [qo, po, qo @ po])
               for qo, po in zip(qops, pops)]
    extra = []
    for i in range(2):
        a, b = hartree_coefficients(frames[i])
        extra.extend([(-a, triples[i][1]), (-b, triples[i][0])])
    return triples, extra


def moving_fluctuation_matrix(basis, diagonal, pair):
    modes = [basis.modes.index(mode) for mode in [(2, 0), (1, 1), (0, 2)]]
    allowed = {0, *modes}
    lookup = {tuple(occupation): i for i, occupation in enumerate(basis.occupations)}
    rows, columns, values = [], [], []
    for column, occupation in enumerate(basis.occupations):
        if any(count for i, count in enumerate(occupation) if i not in allowed):
            continue
        rows.append(column)
        columns.append(column)
        values.append(sum(diagonal[j] * occupation[mode] for j, mode in enumerate(modes)))
        for j, mode in enumerate(modes):
            n = occupation[mode]
            for change in [-2, 2]:
                if n + change < 0 or occupation[0] - change < 0:
                    continue
                altered = occupation.copy()
                altered[mode] += change
                altered[0] -= change
                row = lookup.get(tuple(altered))
                if row is not None:
                    coefficient = pair[j] * np.sqrt((n+1)*(n+2))/2 if change == 2 else pair[j].conjugate()*np.sqrt(n*(n-1))/2
                    rows.append(row)
                    columns.append(column)
                    values.append(coefficient)
    return sparse.coo_matrix((values, (rows, columns)), shape=(basis.dimension, basis.dimension)).tocsr()


def moving_defect(flavors, cap, frames):
    triples, extra = moving_operator_triples(cap+4, frames)
    basis, columns, native, _ = native_rectangle(flavors, cap, trial_only=True,
                                                operator_triples=triples, extra_onebody=extra)
    diagonal, pair = quadratic_coefficients(frames)
    fluctuation = moving_fluctuation_matrix(basis, diagonal, pair)
    return np.linalg.norm((native - fluctuation[:, columns]).data)


def symmetric_chirp_state(basis, columns, theta):
    coefficients, missing_single = chirped_vacuum(basis.cap+1, theta)
    # Undo the single-oscillator projection normalization before constructing
    # the N-flavor product's exact projected coefficients.
    coefficients *= np.sqrt(1-missing_single)
    state = np.zeros(len(columns), dtype=complex)
    for column, index in enumerate(columns):
        occupation = basis.occupations[index]
        if any(count and b != 0 for (a, b), count in zip(basis.modes, occupation)):
            continue
        log_factor = .5 * (gammaln(basis.flavors+1) - np.sum(gammaln(occupation+1)))
        amplitude = np.exp(log_factor)
        for (a, _), count in zip(basis.modes, occupation):
            if count:
                amplitude *= coefficients[a]**count
        state[column] = amplitude
    norm = np.linalg.norm(state)
    return state/norm, max(0., 1-norm**2)


def finite_source_report(flavors, cap, theta, time, reference_theta=0.):
    basis, columns, rectangle, _ = native_rectangle(flavors, cap)
    h = rectangle[columns, :]
    probabilities, missing = [], []
    for phase in [reference_theta, theta]:
        state, lost = symmetric_chirp_state(basis, columns, phase)
        state = expm_multiply(-1j*time*h, state)
        probabilities.append(float(np.sum(np.abs(state[native_odd_mask(basis)[columns]])**2)))
        missing.append(lost)
    prediction = moving_solution(theta, [time])["probability"][0] - moving_solution(reference_theta, [time])["probability"][0]
    return {"N": flavors, "cap": cap, "theta": theta, "reference_theta": reference_theta, "time": time,
            "signal": probabilities[1]-probabilities[0], "probabilities": probabilities,
            "prediction": prediction, "initial_missing_norm2": missing}


def symmetric_radial_source(basis, columns, amplitude):
    mode = basis.modes.index((2, 0))
    state = np.zeros(len(columns), dtype=complex)
    state[0] = 1.
    for column, index in enumerate(columns):
        occupation = basis.occupations[index]
        if occupation[0] == basis.flavors-1 and occupation[mode] == 1:
            state[column] = 1j*amplitude
            return state/np.sqrt(1+amplitude**2)
    raise ValueError("Projection must contain the radial excitation")


def projected_channel_bound(flavors, cap, theta, time, steps=200, preparation="chirp"):
    """Opposite finite-support source states, same H in every outer regulator.

    A short-interval Taylor bound uses Hermiticity, not an uncertified
    quadrature error estimate. Matrix arithmetic is still floating point.
    """
    if time <= 0 or steps < 1:
        raise ValueError("Need positive time and steps")
    basis, columns, rectangle, _ = native_rectangle(flavors, cap)
    h = rectangle[columns, :]
    escape = rectangle[basis.energy > cap, :]
    escape_norm = np.linalg.norm(escape.data)
    dt = time/steps
    odd = native_odd_mask(basis)[columns]
    probabilities, integral_bounds, missing = [], [], []
    for phase in [-theta, theta]:
        if preparation == "chirp":
            initial, lost = symmetric_chirp_state(basis, columns, phase)
        elif preparation == "radial":
            initial, lost = symmetric_radial_source(basis, columns, phase), 0.
        else:
            raise ValueError("Unknown preparation")
        states = expm_multiply(-1j*h, initial, start=0., stop=time, num=steps+1)
        h3_norm = np.linalg.norm(h @ (h @ (h @ initial)))
        integral = 0.
        for state in states[:-1]:
            hstate = h @ state
            integral += dt*np.linalg.norm(escape @ state)
            integral += dt**2/2*np.linalg.norm(escape @ hstate)
            integral += dt**3/6*np.linalg.norm(escape @ (h @ hstate))
        integral += time*dt**3/24*escape_norm*h3_norm
        probabilities.append(float(np.sum(np.abs(states[-1, odd])**2)))
        integral_bounds.append(integral)
        missing.append(lost)
    signal = probabilities[1]-probabilities[0]
    error_bound = sum(2*np.sqrt(probability)*error + error**2
                      for probability, error in zip(probabilities, integral_bounds))
    return {"N": flavors, "cap": cap, "time": time, "theta": theta, "steps": steps,
            "preparation": preparation,
            "probabilities": probabilities, "signal": signal,
            "integral_bounds": integral_bounds, "signal_error_bound": error_bound,
            "absolute_signal_lower_bound": abs(signal)-error_bound,
            "gaussian_projection_missing_norm2": missing}


if __name__ == "__main__":
    for theta in [0., .3]:
        result = moving_solution(theta, [.05, .1, .2])
        print(theta, result["probability"], flush=True)
    for n in [8, 32]:
        print(finite_source_report(n, 12, .3, .1), flush=True)
