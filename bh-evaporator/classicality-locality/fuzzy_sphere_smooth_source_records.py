"""Cap-silent smooth-source compatibility check in the common harmonic model.

This is not geometry formation: the background and receiver algebras are
chosen in advance, and the diagonal-chain counter-control still applies.
"""
import json
import numpy as np
from fuzzy_sphere_direct_records import model, evaluate
from fuzzy_sphere_shared_operator import cap_silent_source


def compare(n=10, times=(0., 1., 1.75), budget=32.):
    native = model(n)
    smooth = dict(native)
    source = cap_silent_source(native['background'])
    smooth['source_vector'] = np.einsum('aijk,ikj->a', native['basis'], source).real
    # The old source tuple now names only the comparator, not this distributed
    # polynomial's support. Reports below label preparations explicitly.
    rows, preparations = [], []
    for profile, m in (('central_rank_two', native), ('cap_silent_degree_five', smooth)):
        u, omega = m['source_vector'], m['omega']
        preparations.append(dict(profile=profile,
            occupation=budget/4,
            excitation_energy=float(budget*np.sum(omega**2*u*u)/(4*np.sum(omega*u*u))),
            displacement_amplitude=float(np.sqrt(budget/(2*np.sum(omega*u*u))))))
        for time in times:
            result = evaluate(m, time, budget)
            rows.append(dict(profile=profile, time=time,
                q_errors=[r['label_q_error'] for r in result['singles']],
                phase_advantage_bounds=[r['cat_phase_guessing_advantage_upper_bound'] for r in result['singles']],
                source_fidelity=result['evolved_squared_fidelity']))
    return dict(n=n, budget=budget, preparations=preparations, rows=rows,
        interpretation='Same source distinguishability and norm; different spatial profile. '
        'Energy is reported, not held fixed. Chosen restricted cap algebras, common harmonic unitary, '
        'not a native finite-h certificate.')


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2))
