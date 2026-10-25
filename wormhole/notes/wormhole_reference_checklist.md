# Wormhole Paper Reference Checklist

This is a seed checklist, not a finished bibliography.

## High-priority concepts to search for
- charge without charge
- wormhole electric flux
- asymptotic charge in wormholes
- Gauss law on nontrivial topology
- harmonic forms in wormhole geometries
- cohomology and electromagnetic charge
- field lines through wormhole throat
- traversable wormhole charged particle transport
- monopole versus multipole wormhole signatures

## Authors / names likely worth checking
- John Wheeler
- Misner and Wheeler
- Matt Visser
- Sergey Krasnikov
- Dai and Stojkovic
- Sushkov
- Morris and Thorne
- authors discussing observational wormhole electromagnetism or lensing signatures

## Questions for literature scan
1. Who states or implies that moving charge through a wormhole mouth can create an asymptotic monopole at an end?
2. Are there papers that clearly distinguish topological flux sectors from local charge transport?
3. Is there an existing theorem or explicit electrostatic calculation that already proves the intended rigidity statement?
4. Which papers are worth engaging directly, with quotations?
5. Are there known Green functions or image-charge constructions for simple wormhole electrostatics?

## What to collect for each candidate paper
- full citation
- exact claim relevant to monopole rigidity
- whether the claim is explicit, implicit, or merely suggestive
- whether it is wrong, ambiguous, or consistent with the target thesis
- whether it is worth citing in the main text or only in notes

## Likely literature roles
- Historical background:
  - Misner-Wheeler / Wheeler “charge without charge”
  - classical wormhole texts or reviews
- Technical background:
  - electrostatics on wormhole backgrounds
  - Gauss law / topology / cohomology treatments
- Targets for correction or clarification:
  - papers suggesting monopole creation by ordinary transport
  - phenomenology papers using that intuition

## First-pass source map

### Historical / background
- Charles W. Misner, `Wormhole Initial Conditions` (1960)
  - role: early wormhole topology background
  - status: added to `references.bib`
- Michael S. Morris and Kip S. Thorne, `Wormholes in Spacetime and Their Use for Interstellar Travel` (1988)
  - role: standard traversable-wormhole background
  - status: added to `references.bib`
- Matt Visser, `Lorentzian Wormholes: From Einstein to Hawking` (1995)
  - role: standard review/book background
  - status: added to `references.bib`

### Electrostatics / charge prior art
- Nail R. Khusnutdinov and Ilya V. Bakhmatov, `Self-force of a point charge in the space-time of a symmetric wormhole` (2007)
  - role: electrostatics/self-force prior art
  - status: added to `references.bib`
  - question: do they already separate monopole sector from source motion?
- Sergei Krasnikov, `Electrostatic interaction of a pointlike charge with a wormhole` (2008)
  - role: likely closest technical prior art
  - status: added to `references.bib`
  - question: does Krasnikov already state the fixed-sector/no-varying-monopole point in nearly final form?
- Eduardo Guendelman et al., `Hiding Charge in a Wormhole` (2011)
  - role: filed early for its charge/flux-sector language
  - status: **REMOVED from `references.bib` 2026-08-11; do not re-add**
  - why: the effect is not Maxwell and not topological.  Their gauge sector is
    a non-linear Lagrangian containing a square root of the Maxwell term,
    chosen because it gives QCD-like *confinement*; the second "universe" is
    compactified (tube-like, Levi-Civita--Bertotti--Robinson type) rather than
    a second asymptotically flat end; and the source is a charged lightlike
    brane.  So the charge's flux goes down the tube because the theory confines
    it, not because of wormhole topology.  Citing it next to Misner--Wheeler
    would invite exactly the conflation the paper spends a paragraph avoiding.
  - local copy: `reference-material/_hiding_charge_1108_3735/`

### Main target chain
- De-Chang Dai and Dejan Stojkovic, `Observing a wormhole` (2019)
  - role: main target paper
  - status: added to `references.bib`
  - task: extract exact electromagnetic and gravitational monopole claims
- Sergei Krasnikov, `Comment on "Observing a wormhole"` (2020)
  - role: existing rebuttal/comment
  - status: added to `references.bib`
  - task: determine exactly what Krasnikov already refutes and what remains open
- De-Chang Dai and Dejan Stojkovic, `Reply to "Comment on 'Observing a wormhole'"` (2020)
  - role: clarifies how DS defend the claim after pushback
  - status: added to `references.bib`
  - task: quote the strongest surviving version of their observational interpretation

### Observational follow-up using the DS idea
- John H. Simonetti et al., `Sensitive searches for wormholes` (2021)
  - role: follow-up observational proposal
  - status: added to `references.bib`
  - task: check whether the proposal explicitly relies on a varying monopole channel
- Shou-shan Bao, Shaoqi Hou, and Hong Zhang, `Searching for wormholes with gravitational wave scattering` (2023)
  - role: later search-method paper citing DS-style signatures among candidate channels
  - status: added to `references.bib`
- John G. Cramer et al., `Natural wormholes as gravitational lenses` (1995)
  - role: older observational wormhole phenomenology background
  - status: added to `references.bib`

### Gravity-side boundary / bookkeeping sources to verify
- Matt Visser, `Lorentzian Wormholes: From Einstein to Hawking` (1995)
  - role: likely primary source for the standard mouth-mass bookkeeping lore
  - task: determine whether the statement concerns mouth-local mass bookkeeping, end ADM mass, or both
- Valery P. Frolov and Igor D. Novikov, `Physical effects in wormholes and time machines` (1990)
  - role: likely earlier primary source on wormhole interaction with matter and gravity
  - task: check whether the mass-change statement is restricted to actual transit through the throat

## Parked bibliography (2026-08-12)

`references.bib` now holds only what the paper cites: 16 entries, down from 53.
The 37 uncited entries were moved verbatim to `notes/uncited_literature.bib` —
four completed sweeps (wormhole classics; quasilocal energy; self-force and
curved-space electrostatics; observational wormhole searches). Nothing was
deleted, so no sweep has to be redone; to use one, move the entry back.

Verified: rebuild after the move is byte-identical in rendered text to the
build before it (7 pages, 16 references, no undefined citations). The parked
entries were dead weight in the file, not silent contributors.

The Guendelman et al. entry above is *not* in the parked file. It was rejected
on the merits and stays rejected.
