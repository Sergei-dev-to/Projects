"""No-record control for a commuting rank-one collective hopping term."""

import numpy as np


def ring_evolve(state, hopping, collective, time):
    state = np.asarray(state, dtype=complex)
    if state.ndim != 1 or len(state) < 3 or not np.isclose(np.vdot(state, state), 1):
        raise ValueError("A normalized ring state with at least three sites is required")
    energies = -2*hopping*np.cos(2*np.pi*np.arange(len(state))/len(state))
    energies[0] -= collective
    return np.fft.ifft(np.exp(-1j*time*energies)*np.fft.fft(state))


def pure_collective_distance(bright_population, phase):
    if not 0 <= bright_population <= 1:
        raise ValueError("Bright population must lie in [0,1]")
    return float(2*abs(np.sin(phase/2))*np.sqrt(bright_population*(1-bright_population)))


def diagonal_input_bound(sites, phase):
    if not isinstance(sites, int) or sites < 2:
        raise ValueError("At least two sites required")
    return pure_collective_distance(1/sites, phase)


def quarter_receiver_comparison(sites, hopping=1., collective=4.):
    """Same support and couplings; coherent block versus its diagonal mixture."""
    if sites < 16 or sites % 8 or collective <= 0:
        raise ValueError("Use a multiple of eight >=16 and positive collective coupling")
    size = sites//4
    time = np.pi/collective
    initial = np.zeros(sites)
    initial[:size] = 1/np.sqrt(size)
    receiver = slice(sites//2, 3*sites//4)
    full = ring_evolve(initial, hopping, collective, time)
    local = ring_evolve(initial, hopping, 0., time)
    dark_initial = initial.copy()
    dark_initial[:size//2] *= -1
    dark = ring_evolve(dark_initial, hopping, collective, time)
    # Translation invariance supplies every column of the propagator.
    point = np.zeros(sites)
    point[0] = 1
    full_column = ring_evolve(point, hopping, collective, time)
    local_column = ring_evolve(point, hopping, 0., time)
    mixed_full = sum(np.abs(np.roll(full_column, j)[receiver])**2 for j in range(size))/size
    mixed_local = sum(np.abs(np.roll(local_column, j)[receiver])**2 for j in range(size))/size
    return {"sites": sites, "time": time,
            "coherent_full_receiver": float(np.vdot(full[receiver], full[receiver]).real),
            "coherent_local_receiver": float(np.vdot(local[receiver], local[receiver]).real),
            "coherent_dark_receiver": float(np.vdot(dark[receiver], dark[receiver]).real),
            "mixed_full_receiver": float(mixed_full.sum()),
            "mixed_local_receiver": float(mixed_local.sum()),
            "all_diagonal_input_trace_distance_bound": diagonal_input_bound(sites, collective*time)}


if __name__ == "__main__":
    import json

    print(json.dumps([quarter_receiver_comparison(n) for n in (64, 256, 1024)], indent=2))
