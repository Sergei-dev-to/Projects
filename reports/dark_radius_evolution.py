"""Three identical spinless bosons with pairwise Newtonian attraction, total L=0.

Run: python dark_radius_evolution.py
Outputs beside the script. Requires numpy, scipy, matplotlib.
"""
import csv
import os
from math import comb
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import sparse
from scipy.linalg import svd
from scipy.sparse.linalg import eigsh, splu
from scipy.special import eval_jacobi, eval_legendre, gammaln, roots_jacobi, roots_legendre


OUT = Path(__file__).resolve().parent
HBAR = 0.45  # Units G=m=1; nominal initial one-particle rms radius = 1.
CENTER = np.sqrt(3.0)
WIDTH = 0.24
END = 4.0  # initial dynamical times


def angular_points(order, coulomb):
    # X = (x^2-y^2)/R^2, Y=2 x.y/R^2 in mass-normalized Jacobi coordinates.
    # Angular measure is proportional to sqrt(1-X^2) dX du, u=xhat.yhat.
    # r12=R sqrt(1+X), hence the Coulomb quadrature has exponent zero at X=-1.
    x, wx = roots_jacobi(order, 0.5, 0.0 if coulomb else 0.5)
    u, wu = roots_legendre(order)
    X, U = np.meshgrid(x, u, indexing="ij")
    return X.ravel(), (np.sqrt(1-X*X)*U).ravel(), np.outer(wx, wu).ravel()


def harmonics(j, x, y):
    sine = np.sqrt(np.maximum(0.0, 1.0-x*x))
    u = np.divide(y, sine, out=np.zeros_like(y), where=sine > 1e-14)
    return np.column_stack([
        sine**l * eval_jacobi(j-l, l+0.5, l+0.5, x) * eval_legendre(l, u)
        for l in range(0, j+1, 2)])


def symmetrize(j, x, y):
    # Even l already enforces exchange of the first two bosons.
    s = np.sqrt(3)/2
    return (harmonics(j, x, y) + harmonics(j, -x/2+s*y, -s*x-y/2)
            + harmonics(j, -x/2-s*y, s*x-y/2))/3


def angular_operator(kmax):
    order = kmax + 12
    x, y, w = angular_points(order, False)
    xc, yc, wc = angular_points(order, True)
    basis, test, degrees = [], [], []
    for j in range(kmax//2+1):
        scale = np.sqrt(w @ (harmonics(j, x, y)**2))
        sym = symmetrize(j, x, y)/scale
        _, values, vh = svd(np.sqrt(w)[:, None]*sym, full_matrices=False)
        keep = values > 1e-8
        if not np.any(keep):
            continue
        transform = vh[keep].T / values[keep]
        test.append(sym @ transform)
        basis.append((symmetrize(j, xc, yc)/scale) @ transform)
        degrees.extend([2*j]*np.count_nonzero(keep))
    test = np.column_stack(test)
    np.testing.assert_allclose(test.T @ (w[:, None]*test), np.eye(len(degrees)), atol=1e-9)
    basis = np.column_stack(basis)
    strength = 3 * basis.T @ (wc[:, None]*basis)
    np.testing.assert_allclose(strength[0,0], 16/(np.pi*np.sqrt(2)), rtol=1e-9)
    return np.array(degrees), (strength+strength.T)/2


def hamiltonian(r, dr, k, strength):
    n = len(r)
    radial = (HBAR**2/(2*dr**2))*sparse.diags(
        [-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)], [-1, 0, 1])
    centrifugal = sparse.kron(sparse.diags(1/r**2),
                              sparse.diags(HBAR**2*((k+2)**2-0.25)/2))
    return (sparse.kron(radial, sparse.eye(len(k))) + centrifugal
            - sparse.kron(sparse.diags(1/r), sparse.csr_matrix(strength))).tocsc()


def diagnostics(psi, r):
    # psi is scaled by sqrt(dr); the hyperradial R^5 measure is already absorbed.
    marginal = np.sum(abs(psi)**2, axis=1)
    norm = marginal.sum()
    angular = psi.conj().T @ psi / norm
    prob = np.maximum(np.linalg.eigvalsh(angular), 0)
    i, j = np.searchsorted(np.cumsum(marginal)/norm, [0.25, 0.75])
    visibility = abs(np.vdot(psi[j], psi[i]))/np.sqrt(marginal[i]*marginal[j])
    return dict(norm=norm, purity=prob@prob, visibility=visibility, q25=r[i], q75=r[j],
                radius=np.sqrt((marginal @ r**2)/(3*norm)),
                wall=marginal[r>0.85*(r[-1]+r[0])].sum()/norm)


def run(tag, kmax, dr, steps, kind="full", box=12.):
    k, strength = angular_operator(kmax)
    if kind == "free":
        strength *= 0
    if kind == "central":
        strength = np.eye(len(k))*strength[0,0]
    r = np.arange(1, round(box/dr))*dr
    H = hamiltonian(r, dr, k, strength)
    u = np.exp(-(r-CENTER)**2/(4*WIDTH**2))*(-np.expm1(-(r/0.24)**2))**1.25
    u /= np.linalg.norm(u)
    initial_radius = np.sqrt((u**2 @ r**2)/3)
    tdyn = np.sqrt(initial_radius**3/3)
    psi = np.zeros((len(r), len(k)), dtype=complex)
    psi[:,0] = u
    lo, hi = np.searchsorted(np.cumsum(u**2), [0.25, 0.75])
    if kind == "stationary":
        # Shift below the (negative) lowest eigenvalue and use shift-invert.
        eig, vectors = eigsh(H, k=1, sigma=-40.0, which="LM", tol=2e-12,
                             v0=psi.real.ravel())
        psi = vectors[:,0].reshape(psi.shape).astype(complex)
        print("stationary eigenvalue and residual", eig[0],
              np.linalg.norm(H @ psi.ravel()-eig[0]*psi.ravel()), flush=True)
    dt = tdyn/steps
    lhs = sparse.eye(H.shape[0], format="csc") + (0.5j*dt/HBAR)*H
    solve = splu(lhs, permc_spec="NATURAL")
    # Crank-Nicolson step: (I+i dt H/2h) psi_new = (I-i dt H/2h) psi_old.
    report_every = steps//20
    assert steps % 20 == 0
    initial_energy = np.vdot(psi, (H@psi.ravel()).reshape(psi.shape)).real
    rows = []
    for step in range(int(END*steps)+1):
        if step % report_every == 0:
            row = diagnostics(psi, r)
            row["fixed_visibility"] = abs(np.vdot(psi[hi], psi[lo])) / (
                np.linalg.norm(psi[hi])*np.linalg.norm(psi[lo]))
            row["fixed_lo"], row["fixed_hi"] = r[lo], r[hi]
            row.update(tag=tag, time=step/steps, energy=initial_energy,
                       top_weight=float(np.sum(abs(psi[:, k==k.max()])**2)),
                       channels=len(k))
            rows.append(row)
        if step < int(END*steps):
            old = psi.ravel()
            psi = (2*solve.solve(old)-old).reshape(psi.shape)
    energy_error = abs(np.vdot(psi.ravel(), H@psi.ravel()).real - initial_energy)
    print(tag, "channels", len(k), "E", round(initial_energy,6), "dE", energy_error,
          [(a, round(float(rows[20*a]["purity"]),6), round(float(rows[20*a]["radius"]),5))
           for a in range(5)], flush=True)
    return rows


def short_time_coefficients():
    """Coefficient of (t/t_dyn)^2 in 1-purity for the uniform initial shape."""
    r = np.linspace(1e-4, 12, 50000)
    u = np.exp(-(r-CENTER)**2/(4*WIDTH**2))*(-np.expm1(-(r/0.24)**2))**1.25
    prob = u**2/(u@u)
    base_rvar = prob @ (1/r**2) - (prob @ (1/r))**2
    cloud_radius = np.sqrt(prob @ (r**2) / 3)
    for n in (2, 3, 4, 8, 16):
        dim = 3*(n-1)
        pairs = comb(n, 2)
        mean = pairs*np.sqrt(2/np.pi)*np.exp(gammaln(dim/2)-gammaln((dim-1)/2))
        # Identical, one-particle-sharing and disjoint pairs in W^2, respectively.
        second = (dim-2)*(pairs/2+2*comb(n, 3)+6*comb(n, 4)/np.pi)
        var_w = max(second-mean**2, 0.)
        tdyn2 = cloud_radius**3/n
        coefficient = 2*tdyn2/HBAR**2*(3/n)*base_rvar*var_w
        print(f"N={n}: short-time purity-loss coefficient {coefficient:.7g}")


def main():
    short_time_coefficients()
    specs = [
        ("free",0,.016,240,"free"), ("central",0,.016,240,"central"),
        ("stationary",16,.02,160,"stationary"),
        ("K12",12,.02,160,"full"), ("K20",20,.02,160,"full"),
        ("K28",28,.02,160,"full"), ("refined",28,.0125,320,"full"),
        ("K40",40,.016,240,"full",14.), ("K48",48,.016,240,"full",14.),
    ]
    results = {s[0]: run(*s) for s in specs}
    rows = [row for batch in results.values() for row in batch]
    with (OUT/"dark_radius_evolution.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 3.9), constrained_layout=True)
    for tag, label, color in [
        ("K48","Pairwise gravity","#075e73"), ("central","Angle-averaged gravity","#bd6326"),
        ("free","Free evolution","#666666")]:
        data = results[tag]
        time = [a["time"] for a in data]
        style = "--" if tag=="free" else "-"
        for ax, key in zip(axes[:2], ["radius","purity"]):
            ax.plot(time, [a[key] for a in data], style, label=label, color=color, lw=2.1)
    data = results["K48"]
    for key, label, color in [
        ("fixed_visibility","Initial quartile radii","#75498c"),
        ("visibility","Current quartile radii","#075e73")]:
        axes[2].plot([a["time"] for a in data], [a[key] for a in data],
                     label=label, color=color, lw=2.1)
    axes[2].legend(frameon=False)
    axes[0].set_ylabel("Cloud rms radius (length units)")
    axes[1].set_ylabel("Purity of radius after tracing over shape")
    axes[2].set_ylabel("Normalized radial coherence")
    axes[2].set_ylim(0, 1.04)
    for ax in axes:
        ax.set_xlabel("Time / initial dynamical time")
        ax.grid(alpha=.18)
    axes[0].legend(frameon=False)
    fig.savefig(OUT/"dark_radius_evolution.png", dpi=180)


if __name__ == "__main__":
    main()
