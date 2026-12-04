"""Exact radial orbit and infinitesimal native multiplet Floquet response.

Classical stability/response diagnostic; not quantum records or a prescribed
source replacement for the full quantum Hamiltonian.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp


def stiffness(radius, ell, polarization):
    if ell < 1 or polarization not in ('plus', 'minus'):
        raise ValueError('Require ell>=1 and a plus/minus polarization.')
    if polarization == 'plus':
        return radius*ell*(radius*(ell-1)+2)
    return radius*(ell+1)*(radius*(ell+2)-2)


def radial_acceleration(radius):
    return -2*radius**2*(radius-1)


def period(amplitude, rtol=1e-12):
    if not 0 < amplitude < .1:
        raise ValueError('This diagnostic admits 0<turning amplitude<0.1.')

    def minimum(t, state):
        return state[1]
    minimum.direction = 1
    minimum.terminal = True
    solution = solve_ivp(lambda t, state: (state[1], radial_acceleration(state[0])),
                         (0., 10.), (1+amplitude, 0.), events=minimum,
                         rtol=rtol, atol=rtol*.01)
    if not solution.success or len(solution.t_events[0]) != 1:
        raise RuntimeError('Failed to find the first radial minimum.')
    return 2*float(solution.t_events[0][0])


def coefficient(ell, polarization):
    """Nondegenerate O(energy) probe frequency shift; exclude ell=1."""
    if ell < 2 or polarization not in ('plus', 'minus'):
        raise ValueError('The degenerate ell=1 Floquet problem needs separate treatment.')
    omega = np.sqrt(ell*(ell+1))
    if polarization == 'plus':
        linear, quadratic = 2*ell**2, ell*(ell-1)
    else:
        linear, quadratic = 2*(ell+1)**2, (ell+1)*(ell+2)
    mean_stiffness = -linear+quadratic/2
    return mean_stiffness/(2*omega)-linear**2/(4*omega*(4*omega**2-2))


def evaluate(amplitude=.01, ell=2, polarization='plus', rtol=1e-12):
    duration = period(amplitude, rtol)

    def rhs(t, state):
        radius, speed, q1, p1, q2, p2, integral = state
        k = stiffness(radius, ell, polarization)
        return (speed, radial_acceleration(radius), p1, -k*q1, p2, -k*q2, radius)

    solution = solve_ivp(rhs, (0., duration), (1+amplitude, 0., 1., 0., 0., 1., 0.),
                         rtol=rtol, atol=rtol*.01)
    if not solution.success:
        raise RuntimeError(solution.message)
    radius, speed, q1, p1, q2, p2, integral = solution.y[:, -1]
    monodromy = np.asarray([[q1, q2], [p1, p2]])
    trace_half = float(np.trace(monodromy)/2)
    omega = np.sqrt(ell*(ell+1))
    # Energy per radial mass, evaluated without cancellation near r=1.
    energy = amplitude**2+4*amplitude**3/3+amplitude**4/2
    frequency = None
    if ell > 1 and abs(trace_half) <= 1:
        angle = np.arccos(trace_half)
        candidates = [(2*np.pi*k+sign*angle)/duration for k in range(2*ell+3) for sign in (-1, 1)]
        frequency = min(candidates, key=lambda f: abs(f-omega))
    determinant_error = float(abs(np.linalg.det(monodromy)-1))
    # A diagnostic tolerance, not a rigorous integration-error enclosure.
    margin = max(1e-10, 10*determinant_error)
    if abs(abs(trace_half)-1) <= margin:
        classification, growth = 'near-neutral; unresolved numerically', None
    elif abs(trace_half) > 1:
        classification, growth = 'hyperbolic', float(np.arccosh(abs(trace_half))/duration)
    else:
        classification, growth = 'elliptic', 0.
    return dict(amplitude=amplitude, ell=ell, polarization=polarization, period=duration,
        energy_per_radial_mass=energy, mean_radius=integral/duration,
        monodromy=monodromy.tolist(), trace_half=trace_half,
        determinant_error=determinant_error, numerical_classification=classification,
        orbit_return_error=float(np.hypot(radius-1-amplitude, speed)),
        floquet_growth=growth, frequency=frequency,
        shift_per_energy=None if frequency is None else float((frequency-omega)/energy),
        predicted_shift_per_energy=None if ell == 1 else float(coefficient(ell, polarization)),
        interpretation='Native radial classical orbit with infinitesimal physical probes. '
        'Floquet branch chosen continuously from the reference frequency away from degeneracies. '
        'No quantum source/record certificate or common-emergence claim.')


if __name__ == '__main__':
    print(json.dumps([evaluate(.01, ell, p) for ell in (1, 2, 4) for p in ('plus', 'minus')], indent=2))
