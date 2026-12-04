"""Known three-party classical process with unitary dilation and copied outcomes.

Audit control: outcome redundancy is not emergent causal order. The process
and its unitary extension are prior work, not proposed new dynamics.
"""

import itertools
import json
from pathlib import Path

import numpy as np


BITS = np.array(list(itertools.product((0, 1), repeat=3)), dtype=int)


def process_function(outputs):
    a, b, c = outputs
    return np.array([(1-b)*c, (1-c)*a, (1-a)*b])


def fixed_point_counts():
    maps = list(itertools.product((0, 1), repeat=2))
    counts = []
    for local in itertools.product(maps, repeat=3):
        count = 0
        for outputs in BITS:
            inputs = process_function(outputs)
            count += all(local[j][inputs[j]] == outputs[j] for j in range(3))
        counts.append(count)
    return counts


def composed_unitary(local):
    """Global map P,a_A,a_B,a_C -> F,b_A,b_B,b_C, with equal ancilla dims.

    Each local unitary is ordered (system, ancilla). Environmental extension
    maps (P,o) to (w(o) xor P, F=o).
    """
    anc = len(local[0])//2
    anc_states = list(itertools.product(range(anc), repeat=3))
    size = 8*anc**3
    result = np.zeros((size, size), complex)
    for oi, outputs in enumerate(BITS):
        wire = process_function(outputs)
        for pi, past in enumerate(BITS):
            inputs = wire ^ past
            block = np.array([[1.]], complex)
            for j in range(3):
                u = local[j].reshape(2, anc, 2, anc)
                block = np.kron(block, u[outputs[j], :, inputs[j], :])
            result[oi*len(anc_states):(oi+1)*len(anc_states),
                   pi*len(anc_states):(pi+1)*len(anc_states)] = block
    return result


def game_with_records(copies=3):
    """Computational-basis SWAP labs: output settings x, outcome w(x).

    Copy each final classical outcome into independent fresh registers.
    Registers are in the global future, not spacetime-localised throughout.
    """
    rows = []
    for settings in BITS:
        outcome = process_function(settings)
        rows.append({'settings': settings.tolist(), 'outcome': outcome.tolist(),
                     'records': np.tile(outcome[:, None], (1, copies)).tolist()})
    return rows


def temporal_swap_circuit(settings, past=(0, 0, 0), copies=3):
    """Classical specialization of Wechs et al., supplementary Eqs. 51-54.

    Persistent copies of intermediate values do not alter this permutation
    computation. Charlie's first and final ancillary outputs need not agree.
    """
    settings, past = list(settings), list(past)
    q, gamma = settings[2], past[2]
    first, second = (0, 1) if q == 0 else (1, 0)
    target, spare = past[first], past[second]
    outcomes = [None, None, gamma]
    transcript = [('C_initial', gamma)]
    outcomes[first], t1 = target, settings[first]
    transcript.append(('AB_first', target))
    target2 = spare ^ (t1 if q == 0 else 1-t1)
    outcomes[second], t2 = target2, settings[second]
    transcript.append(('AB_second', target2))
    # The final controlled U_C X U_C^dagger is I tensor X for a SWAP lab.
    z = (t2, t1, q)
    repair = z in ((1, 0, 0), (0, 1, 1))
    outcomes[2] = gamma ^ repair
    transcript.append(('C_final', outcomes[2]))
    final_map = {(0, 0, 0): (0, 0, 0), (0, 0, 1): (0, 0, 1),
                 (0, 1, 0): (1, 0, 0), (1, 0, 1): (1, 0, 1),
                 (1, 1, 0): (1, 1, 0), (1, 1, 1): (1, 1, 1),
                 (1, 0, 0): (0, 1, 0), (0, 1, 1): (0, 1, 1)}
    early = outcomes.copy()
    early[2] = gamma
    return {'settings': settings, 'past': past, 'early_outcomes': early,
            'final_outcomes': outcomes, 'future': list(final_map[z]),
            'repair': bool(repair),
            'persistent_records': [{'slot': slot, 'copies': [int(value)]*copies}
                                   for slot, value in transcript]}


def example():
    return {'scope': 'Known AF/BW process and straightforward future record copies',
            'fixed_point_counts_all_64_local_maps': fixed_point_counts(),
            'game_success': 1., 'causal_success_bound': .75,
            'records': game_with_records(),
            'temporal_transcripts': [temporal_swap_circuit(x.tolist()) for x in BITS],
            'early_commit_success': .75, 'final_success': 1., 'record_revision_fraction': .25}


if __name__ == '__main__':
    result = example()
    Path(__file__).with_name('noncausal_record_control_results.json').write_text(
        json.dumps(result, indent=2)+'\n', encoding='ascii')
    print(json.dumps(result, indent=2))
