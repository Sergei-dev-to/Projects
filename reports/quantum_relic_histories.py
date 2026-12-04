"""Finite quantum self-gravitating ring, solved in the occupation basis.

Run e.g. python quantum_relic_histories.py --sites 8 --gravity 4 --probe
Units: ring radius R, energy E=ħ²/(2mR²), time ħ/E. Gravity g=Gm²/(R E).
"""
import argparse
from itertools import combinations_with_replacement
from math import comb, pi, sqrt

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh, expm_multiply


def ring(sites, gravity, particles=4, softening=.4):
    positions = list(combinations_with_replacement(range(sites), particles))
    occ = np.array([np.bincount(p, minlength=sites) for p in positions])
    index = {tuple(row): i for i, row in enumerate(occ)}
    angles = 2*pi*np.arange(sites)/sites
    chord2 = 2-2*np.cos(angles[:, None]-angles)
    potential = 1/np.sqrt(chord2+softening**2)
    hopping = (sites/(2*pi))**2
    diag = (2*hopping*particles -
            .5*gravity*(np.sum((occ @ potential)*occ, axis=1)-particles/softening))
    rows, cols, values = [], [], []
    for i, numbers in enumerate(occ):
        for a in np.flatnonzero(numbers):
            for b in ((a-1) % sites, (a+1) % sites):
                moved = numbers.copy()
                moved[a] -= 1
                moved[b] += 1
                rows.append(index[tuple(moved)])
                cols.append(i)
                values.append(-hopping*sqrt(numbers[a]*(1+numbers[b])))
    H = sparse.csr_matrix((values,(rows,cols)), shape=(len(occ),len(occ))) + sparse.diags(diag)
    # Build a basis invariant under rotations and reflection, for reproducible
    # energy-state selection even inside a degenerate full-spectrum eigenspace.
    visited = set()
    row_ids, col_ids, norms = [], [], []
    for i, numbers in enumerate(occ):
        if i in visited:
            continue
        orbit = {index[tuple(np.roll(s,j))] for s in (numbers,numbers[::-1]) for j in range(sites)}
        col_ids.extend([len(norms)]*len(orbit))
        row_ids.extend(sorted(orbit))
        norms.append(1/sqrt(len(orbit)))
        visited.update(orbit)
    basis = sparse.csr_matrix((np.array(norms)[col_ids],(row_ids,col_ids)),shape=(len(occ),len(norms)))
    symmetry_H = (basis.T @ H @ basis).tocsr()
    energies, vecs = eigsh(symmetry_H,k=2,which="SA",v0=np.random.default_rng(742).normal(size=len(norms)),tol=1e-12)
    states = basis @ vecs
    for e, psi in zip(energies,states.T):
        np.testing.assert_allclose(H @ psi,e*psi,atol=1e-9)
        np.testing.assert_allclose((psi**2) @ occ,particles/sites,atol=1e-10)
    return H, occ, states, angles


def with_probe(H, occ, angles, gravity, radius):
    sites = len(angles)
    hopping = (sites/(2*pi*radius))**2
    laplacian = 2*np.eye(sites)-np.roll(np.eye(sites),1,axis=1)-np.roll(np.eye(sites),-1,axis=1)
    kernel = 1/np.sqrt(1+radius**2-2*radius*np.cos(angles[:,None]-angles))
    interaction = (-gravity*(occ @ kernel)).ravel()
    return (sparse.kronsum(sparse.csr_matrix(hopping*laplacian), H, format="csr")
            + sparse.diags(interaction))


def norm2(vec):
    return np.vdot(vec,vec).real


def simulate(sites, gravity, state, probe, time, radius):
    H, occ, states, angles = ring(sites,gravity)
    psi = states[:,state]
    nd = len(psi)
    na = sites if probe else 1
    # Dense means at least three of four quanta in a fixed quarter of the ring.
    mask = np.repeat(occ[:,:sites//4].sum(axis=1)>=3,na)
    if probe:
        H = with_probe(H,occ,angles,gravity,radius)
        psi = np.kron(psi,np.exp(1j*angles)/sqrt(sites))
    def step(v):
        return expm_multiply((-0.5j*time)*H,v)
    initial_high = norm2(psi*mask)
    middle = step(np.column_stack((psi*mask,psi*~mask)))
    # Column order HH, HL, LH, LL up to the midpoint.
    middle_split = np.column_stack([middle[:,i]*m for i in (0,1) for m in (mask,~mask)])
    final = step(middle_split)
    high = final * mask[:,None]
    gram = high.conj().T @ high
    weights = gram.diagonal().real
    p_final = norm2(high.sum(axis=1))
    scale = np.sqrt(np.outer(weights,weights))
    overlap = abs(gram)/scale
    np.fill_diagonal(overlap,0)
    np.testing.assert_allclose(norm2(final.sum(axis=1)),1,atol=1e-9)
    np.testing.assert_allclose(p_final,gram.sum().real,atol=1e-10)
    if not probe:
        np.testing.assert_allclose(p_final,initial_high,atol=1e-9)
    print(f"S={sites} g={gravity:g} state={state} probe={probe} t={time:g}",
          f"P0={initial_high:.6g} Pfinal={p_final:.6g} HHH/P0={weights[0]/initial_high:.6g}",
          f"overlap(HHH,LHH)={overlap[0,2]:.6g} maxOverlap={overlap.max():.6g}",
          f"sumDiag={weights.sum():.6g} deltaAdd={(p_final-weights.sum())/p_final:.6g}")
    if gravity==0 and state==0:
        expected = sum(comb(4,n)*.25**n*.75**(4-n) for n in (3,4))
        np.testing.assert_allclose(initial_high,expected,atol=1e-9)
    if probe:
        def reduced(v):
            amplitudes = v.reshape(nd,na)
            return amplitudes.T @ amplitudes.conj()/norm2(v)
        h, l = final[:,:2].sum(axis=1),final[:,2:].sum(axis=1)
        trace_distance = .5*sum(abs(np.linalg.eigvalsh(reduced(h)-reduced(l))))
        trace_histories = .5*sum(abs(np.linalg.eigvalsh(reduced(high[:,0])-reduced(high[:,2]))))
        amplitudes = final.sum(axis=1).reshape(nd,na)
        prob_l = (abs(np.fft.fft(amplitudes,axis=1,norm="ortho"))**2).sum(axis=0)
        print(f"  probe P(change initial angular momentum)={1-prob_l[1]:.6g}",
              f"traceDistance(initial H,L)={trace_distance:.6g}",
              f"traceDistance(HHH,LHH)={trace_histories:.6g}")
        if gravity==0:
            assert trace_distance<1e-9 and abs(1-prob_l[1])<1e-9


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sites",type=int,default=8)
    parser.add_argument("--gravity",type=float,default=4)
    parser.add_argument("--state",type=int,choices=(0,1),default=1)
    parser.add_argument("--probe",action="store_true")
    parser.add_argument("--time",type=float,default=1.)
    parser.add_argument("--radius",type=float,default=2.)
    args=parser.parse_args()
    if args.sites%4 or args.sites<8 or args.radius<=1:
        parser.error("use a multiple of four sites (at least eight) and exterior probe radius > 1")
    simulate(args.sites,args.gravity,args.state,args.probe,args.time,args.radius)
