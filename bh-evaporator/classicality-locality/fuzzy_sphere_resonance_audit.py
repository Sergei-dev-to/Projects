"""Exact frequency arithmetic, not a nonlinear transfer-rate calculation.

Physical unit-sphere frequencies are sqrt(ell*(ell+1)), ell=1,...,N-1.
Squarefree signatures avoid treating a small floating detuning as zero.
"""
import json
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import sqrt
from decimal import Decimal, localcontext


@lru_cache(None)
def radical(ell):
    """Return squarefree d and integer k with omega_ell=k*sqrt(d)."""
    if not isinstance(ell, int) or ell < 1:
        raise ValueError('Require a positive integer angular band.')
    remaining, d, k, prime = ell*(ell+1), 1, 1, 2
    while prime*prime <= remaining:
        power = 0
        while remaining % prime == 0:
            remaining //= prime
            power += 1
        k *= prime**(power//2)
        if power % 2:
            d *= prime
        prime += 1
    return d*remaining, k


def signature(bands):
    coefficients = defaultdict(int)
    for ell in bands:
        d, k = radical(ell)
        coefficients[d] += k
    return tuple(sorted(coefficients.items()))


def exact_relations(n=9, maximum_degree=7):
    """Enumerate nontrivial positive-sum relations of bounded total degree.

    This is deliberately for small cutoffs; the analytic argument in the
    result note, not this finite enumeration, establishes the all-N claim.
    """
    if n < 2 or maximum_degree < 2:
        raise ValueError('Require N>=2 and degree>=2.')
    seen, relations = defaultdict(list), set()
    for count in range(1, maximum_degree):
        for bands in combinations_with_replacement(range(1, n), count):
            key = signature(bands)
            for other in seen[key]:
                if len(other)+count <= maximum_degree:
                    relations.add((other, bands))
            seen[key].append(bands)
    return [dict(left=list(a), right=list(b), degree=len(a)+len(b))
            for a, b in sorted(relations, key=lambda pair: (sum(map(len, pair)), pair))]


def cubic_gap(n):
    frequencies = {ell: sqrt(ell*(ell+1)) for ell in range(1, n)}
    best = None
    for a, b in combinations_with_replacement(frequencies, 2):
        for c in frequencies:
            gap = abs(frequencies[a]+frequencies[b]-frequencies[c])
            if best is None or gap < best['gap']:
                best = dict(left=[a, b], right=[c], gap=gap)
    return best


def adjacent_quartic_gap(ell):
    """High-precision 2 omega_l - omega_(l-1) - omega_(l+1)."""
    if ell < 2:
        raise ValueError('Require ell>=2: the physical zero mode is absent.')
    with localcontext() as context:
        context.prec = 60
        f = lambda l: Decimal(l*(l+1)).sqrt()
        return float(2*f(ell)-f(ell-1)-f(ell+1))


def report():
    return dict(
        through_degree_six=exact_relations(16, 6),
        degree_seven_n9=exact_relations(9, 7),
        cubic_gap_n64=cubic_gap(64),
        quartic_near_resonances=[dict(ell=ell, gap=adjacent_quartic_gap(ell),
            scaled_gap=ell**3*adjacent_quartic_gap(ell)) for ell in (4, 8, 16, 32, 64, 128)],
        interpretation='Frequency resonance permission only. No native vertex, mixing rate, '
        'record selection, uniform large-N normal form or novelty claim.')


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
