# Wormhole paper scripts

Run these utilities from the project root so their existing relative output
paths continue to place generated figures beside the TeX manuscripts:

```powershell
python scripts/make_thinshell_fixed_monopole_flux.py
```

The scripts share a few local modules in this directory. Invoking a script by
path, as above, keeps those imports working without installing a package.

`make_thinshell_fixed_monopole_flux.py` generates the active paper's figure.
The other drawing and simulation scripts support research and earlier drafts.

`make_arxiv_pack.py` rebuilds the canonical paper and validates the minimal
arXiv source package. `make_arxiv_pack.sh` is a Unix-shell wrapper for it.

