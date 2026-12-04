"""Conditional short-mode density distributions in a finite CDM box.

Run with Python, NumPy, SciPy and Matplotlib. Outputs beside this file.
All wavenumbers are comoving Mpc^-1. Positive and negative Fourier modes
together count the correct number of real density degrees of freedom.
"""
import csv
from math import pi, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq


OUT = Path(__file__).resolve().parent
H = 0.674
OM = 0.315
AS = 2.10e-9
NS = 0.965
C = 299792.458  # km/s


def power_at_unit_growth(k):
    """Eisenstein-Hu zero-baryon fit, primordial normalization, matter-era D=a."""
    q = k*(2.7255/2.7)**2/(OM*H**2)
    logterm = np.log(2*np.e + 1.8*q)
    transfer = logterm/(logterm+(14.2+731/(1+62.5*q))*q*q)
    density_from_curvature = 0.4*k**2*transfer/(OM*(100*H/C)**2)
    return 2*pi**2/k**3*AS*(k/.05)**(NS-1)*density_from_curvature**2


def kernel(cosine, ratio):
    adv = 0.5*cosine*(ratio+1/ratio)
    return 5/7+adv+2/7*cosine**2, 1+adv


class Box:
    def __init__(self, long_k, lower, upper, stride=1):
        # lower, upper and stride are radii or separations in Fourier lattice units.
        self.k, self.upper = long_k, upper
        self.stride = stride
        grid = long_k/stride
        self.volume = (2*pi/grid)**3
        self.sigma_a = sqrt(2*power_at_unit_growth(long_k)/self.volume)
        # Transverse modes with equal squared length share one tridiagonal block.
        xy = np.arange(-upper, upper+1)**2
        transverse, mult = np.unique((xy[:, None]+xy).ravel(), return_counts=True)
        subset = transverse <= upper**2
        transverse, self.mult = transverse[subset], mult[subset]
        self.edges = []
        self.count = 0
        self.gram = np.zeros((2,2))
        for z in range(-upper, upper+1):
            k2 = transverse+z*z
            p2 = transverse+(z-stride)**2
            in_shell = (lower**2 <= k2) & (k2 <= upper**2)
            self.count += self.mult[in_shell].sum()
            use = in_shell & (lower**2 <= p2) & (p2 <= upper**2)
            f = np.zeros(len(transverse))
            al = np.zeros(len(transverse))
            if np.any(use):
                k, p = np.sqrt(k2[use]), np.sqrt(p2[use])
                ratio = np.sqrt(power_at_unit_growth(p*grid)/power_at_unit_growth(k*grid))
                fp, ap = kernel((z-stride)/p, p/stride)
                fk, ak = kernel(-z/k, k/stride)
                f[use] = fp*ratio+fk/ratio
                al[use] = ap*ratio+ak/ratio
                both = np.stack((f[use], al[use]))
                self.gram += (both*self.mult[use]) @ both.T
            self.edges.append((f,al))

    def coefficients(self, z, initial_z):
        if z > initial_z:
            raise ValueError("target epoch precedes initialization")
        x = (1+z)/(1+initial_z)
        return np.array([1-1.4*x+0.4*x**3.5, 0.4*(x-x**3.5)])

    def depth(self, z, initial_z):
        weights = self.coefficients(z, initial_z)
        return (self.sigma_a/(1+z))**2*(weights@self.gram@weights)/8

    def coasting_depth(self, z, initial_z):
        """Same initial velocities and background, with perturbation forces removed."""
        u = sqrt((1+z)/(1+initial_z))
        growth = 3-2*u
        weights = np.array([7*(1-u)**2, (1-u)*(3*u-1)])/growth**2
        separation = self.sigma_a*growth/(1+initial_z)
        return separation**2*(weights@self.gram@weights)/8

    def gaussian_depth(self, z, initial_z):
        # Exact Gaussian overlap for C+ and C- within the linear covariance model.
        # Whitened covariances have identical determinants (off-diagonal sign flip).
        weights = self.coefficients(z, initial_z)
        half_amplitude = self.sigma_a/(2*(1+z))
        pivots = np.ones((self.stride,len(self.mult)))
        logdet = 0.
        largest_row = 0.
        prev = np.zeros_like(pivots)
        for row, (f, al) in enumerate(self.edges):
            chain = row % self.stride
            edge = half_amplitude*(weights[0]*f+weights[1]*al)
            largest_row = max(largest_row, np.max(abs(edge)+abs(prev[chain])))
            ratio = edge**2/pivots[chain]
            if np.max(ratio) >= 1:
                raise ValueError("linear conditional covariance lost positivity")
            logdet += self.mult @ np.log1p(-ratio)
            pivots[chain] = 1-ratio
            prev[chain] = edge
        return -logdet/2, largest_row

    def crossing(self, initial_z):
        return brentq(lambda z: self.depth(z,initial_z)-1, 5, initial_z)


def validate(stride):
    # Compare the finite-box trace and efficient determinant to a direct dense
    # construction in a small box, retaining one independent real-field basis.
    k, lower, upper = 1.0, 2, 3
    box = Box(k, lower, upper, stride)
    z, zi = 25, 150
    coords = [(x,y,l) for x in range(-upper,upper+1) for y in range(-upper,upper+1)
              for l in range(-upper,upper+1) if lower**2 <= x*x+y*y+l*l <= upper**2]
    index = {pt:i for i,pt in enumerate(coords)}
    response = np.zeros((len(coords),len(coords)))
    weights = box.coefficients(z,zi)
    for i,(x,y,l) in enumerate(coords):
        j=index.get((x,y,l-stride))
        if j is None:
            continue
        q=np.linalg.norm(coords[i]); p=np.linalg.norm(coords[j])
        r=sqrt(power_at_unit_growth(p*k/stride)/power_at_unit_growth(q*k/stride))
        response[i,j]=response[j,i]=weights @ (
            np.array(kernel((l-stride)/p,p/stride))*r+np.array(kernel(-l/q,q/stride))/r)
    half=box.sigma_a/(2*(1+z))
    eye=np.eye(len(coords))
    dense=-sum(np.linalg.slogdet(eye+sign*half*response)[1] for sign in [-1,1])/4
    np.testing.assert_allclose(box.gaussian_depth(z,zi)[0],dense,rtol=1e-10)
    np.testing.assert_allclose(half**2*np.sum(response**2)/4,box.depth(z,zi))
    assert box.count==len(coords) and box.depth(zi,zi)<1e-25


def main():
    validate(1)
    validate(2)
    zi=150
    rows=[]
    fig,ax=plt.subplots(figsize=(6.7,3.9),layout="constrained")
    for top,color in [(20,"#6b5582"),(30,"#b55a32"),(50,"#075e73")]:
        box=Box(1.,10,top)
        print("kmax, real modes, z(depth=1):",top,box.count,round(box.crossing(zi),2))
        for z in [150,125,100,75,50,30]:
            depth=box.depth(z,zi)
            exact, row_bound=box.gaussian_depth(z,zi)
            rms=sqrt(top**3*power_at_unit_growth(top)/(2*pi*pi))/(1+z)
            rows.append(dict(initial_z=zi,z=z,long_k=1.,short_kmin=10,short_kmax=top,
                             real_modes=box.count,sigma_long=box.sigma_a/(1+z),
                             short_rms_per_log_k=rms,leading_depth=depth,
                             gaussian_depth=exact,coasting_depth=box.coasting_depth(z,zi),
                             maximum_covariance_row_sum=row_bound))
        redshifts=np.linspace(149,30,220)
        ax.semilogy(redshifts,[box.depth(z,zi) for z in redshifts],color=color,
                    label=f"Shortest wave {2*pi/top:.2f} Mpc")
        if top==30:
            ax.semilogy(redshifts,[box.coasting_depth(z,zi) for z in redshifts],
                        color=color,linestyle=":",label="0.21 Mpc, coasting control")
            print("starting-epoch sensitivity",[(i,round(box.crossing(i),2)) for i in [100,150,200]])
    ax.axhline(1,color="0.3",linestyle="--",linewidth=1)
    ax.set(xlim=(150,30),ylim=(1e-3,1e3),xlabel="Redshift (time advances to the right)",
           ylabel="Density-record exponent D")
    ax.legend(frameon=False)
    ax.grid(alpha=.2)
    fig.savefig(OUT/"early_dark_modes.png",dpi=175)
    for stride in [1,2,4]:
        box=Box(0.5*stride,20,60,stride)
        print("fixed-volume long k, depth at z=100, crossing:",
              box.k,round(box.gaussian_depth(100,zi)[0],4),round(box.crossing(zi),2))
    with (OUT/"early_dark_modes.csv").open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("dense determinant, Fisher normalization and zero initial response checks passed")


if __name__=="__main__":
    main()
