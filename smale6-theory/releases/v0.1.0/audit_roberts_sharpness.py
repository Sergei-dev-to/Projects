"""Independent check of the signed Roberts sharpness example.

The note claims positivity is sharp: Roberts' signed five-body continuum has a
DEGREE-ONE (line) squared-distance image, which Theorem 1 forbids for strictly
positive masses. Verified here from scratch:

  1. For every alpha > 0, the configuration is central for EVERY
     a^2+b^2=1 when M_c = -2^(-alpha-1).
  2. The 10 labelled squared distances are affine in u = a^2  -> projective image
     is a line (degree 1, odd).
  3. U_alpha = 4 + (2^(-alpha) + 2 M_c)(a^(-alpha)+b^(-alpha)), so the
     same mass makes U_alpha constant.  For alpha=1 this is Roberts' M_c=-1/4,
     and the vanishing coefficient is exactly the signed cancellation that the
     positive-radical lemmas forbid.
"""
import numpy as np
from itertools import combinations

def config(a, b, Mc):
    q = np.array([[a, 0.0], [-a, 0.0], [0.0, b], [0.0, -b], [0.0, 0.0]])
    m = np.array([1.0, 1.0, 1.0, 1.0, Mc])
    return q, m

def cc_residual(q, m, mu, alpha=1.0):
    """Return max_i |A_i + mu(q_i-com)| for the r^(-alpha) force."""
    com = (m[:, None] * q).sum(0) / m.sum()
    res = 0.0
    for i in range(len(m)):
        A = np.zeros(2)
        for j in range(len(m)):
            if i == j:
                continue
            d = q[j] - q[i]
            A += m[j] * d / np.linalg.norm(d) ** (alpha + 2)
        res = max(res, np.linalg.norm(A + mu * (q[i] - com)))
    return res

def labelled_s(q):
    return np.array([np.sum((q[i] - q[j]) ** 2) for i, j in combinations(range(len(q)), 2)])

def potential(q, m, alpha=1.0):
    return sum(m[i] * m[j] / np.linalg.norm(q[i] - q[j]) ** alpha
               for i, j in combinations(range(len(q)), 2))

if __name__ == "__main__":
    Mc = -0.25
    print("1. Is Roberts a central configuration along the whole circle a^2+b^2=1?")
    print("   (solving for lambda by least squares at each point, then residual)")
    worst = 0.0
    for th in np.linspace(0.15, np.pi / 2 - 0.15, 9):
        a, b = np.cos(th), np.sin(th)
        q, m = config(a, b, Mc)
        com = (m[:, None] * q).sum(0) / m.sum()
        # lambda from the first body:  A_1 + lam q_1 = 0
        A1 = np.zeros(2)
        for j in range(1, 5):
            d = q[j] - q[0]
            A1 += m[j] * d / np.linalg.norm(d) ** 3
        lam = -A1[0] / (q[0][0] - com[0])
        r = cc_residual(q, m, lam, alpha=1.0)
        worst = max(worst, r)
        print(f"   a={a:.4f} b={b:.4f}  lambda={lam:+.6f}  CC residual={r:.3e}")
    print(f"   -> worst residual over the family: {worst:.3e}  "
          f"({'CONTINUUM CONFIRMED' if worst < 1e-12 else 'NOT a continuum'})")

    print()
    print("2. Are the 10 labelled squared distances affine in u = a^2?")
    us = np.linspace(0.1, 0.9, 17)
    S = np.array([labelled_s(config(np.sqrt(u), np.sqrt(1 - u), Mc)[0]) for u in us])
    maxdev = 0.0
    for k in range(S.shape[1]):
        A = np.vstack([us, np.ones_like(us)]).T
        coef, *_ = np.linalg.lstsq(A, S[:, k], rcond=None)
        dev = np.max(np.abs(A @ coef - S[:, k]))
        maxdev = max(maxdev, dev)
        print(f"   s_{k:2d}(u) = {coef[0]:+.4f} u {coef[1]:+.4f}   max dev {dev:.2e}")
    print(f"   -> max deviation from affine: {maxdev:.3e}  "
          f"({'LINE (degree 1, ODD)' if maxdev < 1e-12 else 'not a line'})")

    print()
    print("3. U along the family, and the coefficient (1/2 + 2 M_c):")
    for Mc_test in [-0.25, 0.0, 0.5, 1.0]:
        vals = []
        for th in np.linspace(0.3, np.pi / 2 - 0.3, 7):
            a, b = np.cos(th), np.sin(th)
            q, m = config(a, b, Mc_test)
            vals.append(potential(q, m, alpha=1.0))
        vals = np.array(vals)
        # predicted: U = 4 + (1/2 + 2Mc)(1/a + 1/b)
        pred = []
        for th in np.linspace(0.3, np.pi / 2 - 0.3, 7):
            a, b = np.cos(th), np.sin(th)
            pred.append(4 + (0.5 + 2 * Mc_test) * (1 / a + 1 / b))
        pred = np.array(pred)
        print(f"   M_c={Mc_test:+.2f}: coeff(1/2+2Mc)={0.5+2*Mc_test:+.3f}  "
              f"U spread={vals.max()-vals.min():.3e}  "
              f"formula max err={np.max(np.abs(vals-pred)):.2e}")
    print("   -> U is constant exactly when the coefficient 1/2 + 2 M_c vanishes,")
    print("      i.e. M_c = -1/4.  With all masses positive every w_e > 0 and no")
    print("      such cancellation is available: that is Lemma 3.")

    print()
    print("4. Does the direct force calculation work for general alpha?")
    for alpha in [0.5, 1.0, 1.5, 2.0, 3.0]:
        Mc_alpha = -2.0 ** (-alpha - 1.0)
        residuals = []
        potentials = []
        for th in np.linspace(0.15, np.pi / 2 - 0.15, 17):
            a, b = np.cos(th), np.sin(th)
            q, m = config(a, b, Mc_alpha)
            residuals.append(cc_residual(q, m, mu=2.0, alpha=alpha))
            potentials.append(potential(q, m, alpha=alpha))
        residuals = np.asarray(residuals)
        potentials = np.asarray(potentials)
        print(
            f"   alpha={alpha:3.1f}  M_c={Mc_alpha:+.9f}  "
            f"max CC residual={residuals.max():.3e}  "
            f"U spread={np.ptp(potentials):.3e}"
        )
    print("   -> the family has A_i = -2 q_i and U_alpha = 4 for every tested alpha.")
