"""Large-rank instantaneous point-probe/source symbol with finite source radius.

Derived from the established BMN fluctuation masses. This is not the full
frequency-dependent determinant or an operator-level receiver bound.
"""

import mpmath as mp
import numpy as np

from bmn_leading_orbit_shape import leading_shape


def instantaneous_spectral_sum(rank, radius, velocity, precision=60):
    """Weighted principal square-root sum for one rank-n source and one point.

    Lorentzian velocity is inserted as i*v in the Euclidean mass operator.
    Use high precision: large boson/fermion terms cancel almost completely.
    """
    if rank < 1 or radius < 0 or velocity < 0:
        raise ValueError('positive rank and nonnegative radius/speed required')
    with mp.workdps(precision):
        n, r, v = mp.mpf(rank), mp.mpf(radius), mp.mpf(velocity)
        d = r*r+n*n/36
        boson = ((n+2)*mp.sqrt(d+n/18+mp.mpf(1)/36)
                 +(n-2)*mp.sqrt(d-n/18+mp.mpf(1)/36)
                 -n*mp.sqrt(d-mp.mpf(1)/36)+5*n*mp.sqrt(d))
        split = mp.sqrt(mp.mpf(1)/5184-4*v*v)
        boson += n*(mp.sqrt(d-mp.mpf(1)/72+split)+mp.sqrt(d-mp.mpf(1)/72-split))
        fermion = 0
        for sign in (-1, 1):
            center = d+sign*n/36+mp.mpf(1)/144
            fermion -= 2*(n+sign)*(mp.sqrt(center+1j*v)+mp.sqrt(center-1j*v))
        return +(boson+fermion)


def finite_source_instantaneous_symbol(rank, radius, velocity):
    """Leading large-n mass sum at fixed r/n,v/n, retaining a=n/6 exactly."""
    if rank <= 0 or radius < 0 or velocity < 0:
        raise ValueError('positive rank and nonnegative radius/speed required')
    a2 = (rank/6)**2
    r2, v2 = radius*radius, velocity*velocity
    return (-rank*(36*v2-r2)*(20*v2-r2-4*a2/9)
            /(768*(r2+a2)**3.5))


def finite_source_orbit_symbol(rank, carrier_radius, counter_radius):
    """Closed orbital average; symmetric in the two circular orbit amplitudes.

    The classical source radius a=n/6 is nonzero. The expression does not
    have the L=K singularity of the point-source gravitational approximation.
    Finite-rank/derivative corrections are not included by this observation.
    """
    if rank <= 0 or carrier_radius < 0 or counter_radius < 0:
        raise ValueError('positive rank and nonnegative orbit amplitudes required')
    a = rank/6
    u, v = (carrier_radius/a)**2, (counter_radius/a)**2
    if u == 0 or v == 0:
        return 0.
    discriminant = np.sqrt((u-v)**2+2*(u+v)+1)
    effective = (u+v+1+discriminant)/2
    x = u*v/effective**2
    if x >= 1:
        raise ArithmeticError('insufficient floating precision for the extreme-action shape')
    return -35*rank/(384*a**3)*u*u*v*v/effective**5.5*leading_shape(x)


def finite_source_action_derivatives(k, l, rank, reduced_mass=1., multiplicity=1):
    """Scalar H, gradient, Hessian in relative actions K,L; no operator matching.

    Physical squared orbit amplitudes are 6*K/reduced_mass and 6*L/reduced_mass.
    Multiplicity counts identical source blocks, each of the specified rank.
    """
    if k < 0 or l < 0 or rank <= 0 or reduced_mass <= 0 or multiplicity < 0:
        raise ValueError('nonnegative actions/multiplicity, positive rank/reduced mass required')
    a = rank/6
    scale = 6/(reduced_mass*a*a)
    u, w = scale*k, scale*l
    coefficient = -35*rank*multiplicity/(384*a**3)
    if u == 0 or w == 0:
        hessian = np.zeros((2, 2))
        if u:
            hessian[1, 1] = 2*coefficient*u*u/(u+1)**5.5*scale**2
        elif w:
            hessian[0, 0] = 2*coefficient*w*w/(w+1)**5.5*scale**2
        return 0., np.zeros(2), hessian
    d = np.sqrt((u-w)**2+2*(u+w)+1)
    s = (u+w+1+d)/2
    z = u*w/s**2
    if z >= 1:
        raise ArithmeticError('insufficient floating precision for the extreme-action shape')
    f, first, second = [leading_shape(z, order) for order in (0, 1, 2)]
    ds = np.array([1+(u-w+1)/d, 1+(w-u+1)/d])/2
    dds = np.array([[2*w, -(u+w+1)], [-(u+w+1), 2*u]])/d**3
    dproduct = np.array([w, u])
    dz = dproduct/s**2-2*z*ds/s
    ddz = (np.array([[0., 1.], [1., 0.]])/s**2
           -2*(np.outer(dproduct, ds)+np.outer(ds, dproduct))/s**3
           +6*z*np.outer(ds, ds)/s**2-2*z*dds/s)
    dlogp = 2/np.array([u, w])-5.5*ds/s
    ddlogp = -np.diag(2/np.array([u, w])**2)-5.5*(dds/s-np.outer(ds, ds)/s**2)
    prefactor = coefficient*u*u*w*w/s**5.5
    gradient = prefactor*(dlogp*f+first*dz)*scale
    hessian = prefactor*((np.outer(dlogp, dlogp)+ddlogp)*f
                         +(np.outer(dlogp, dz)+np.outer(dz, dlogp)+ddz)*first
                         +np.outer(dz, dz)*second)*scale**2
    return float(prefactor*f), gradient, hessian


def finite_source_action_growth_bound(k, l, rank, reduced_mass=1., multiplicity=1):
    """Global polynomial bound on |H(K,L)|, including equal and zero actions.

    The instantaneous orbital denominator is at least a^7. This is a
    deliberately loose tail bound, not a local Hessian or receiver bound.
    """
    if (np.any(np.asarray(k) < 0) or np.any(np.asarray(l) < 0)
            or rank <= 0 or reduced_mass <= 0 or multiplicity < 0):
        raise ValueError('nonnegative actions/multiplicity, positive rank/reduced mass required')
    a = rank/6
    total = 6*(np.asarray(k)+np.asarray(l))/reduced_mass
    return multiplicity*rank/(432*a**7)*(2.25*total**2+.5*a*a*total)
