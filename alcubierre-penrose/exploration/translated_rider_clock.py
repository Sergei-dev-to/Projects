"""Axial null coordinates calibrated by the traveler's clock, Appendix B.3.

In each copy z=tan(theta/2). The seam sends z to 1/(2*a-z).
Each right-moving ray in the interval between the two fixed rays meets the
traveler once in the repeated chain. Label both null families by the proper
time of that meeting, in units of one transit. This gives radar coordinates.
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator

from paper_cap_matching_comparison import AF, B, ROOT, capcolor, fig1, ink, red


def clock_calibration():
    cap, rider = fig1.verify_comparison()
    energy = rider["energy"]
    a = rider["cross"][0] / rider["scales"][0]
    cross = np.array(fig1.front_xy(*rider["cross"], rider["scales"]))
    future = rider["future"]
    half = np.vstack([future[future.sum(axis=1) < B-1e-12], cross])
    path = np.vstack([-half[:0:-1], half])
    aa = path[:, 1]-path[:, 0]
    bb = path.sum(axis=1)
    z_path = np.tan(1.5*(aa-AF))
    assert np.all(np.diff(bb)>0) and np.all(np.diff(z_path)>0)
    assert np.allclose(z_path[[0,-1]], [1/a,a])

    # Independent clock and regular outgoing null label along the geodesic.
    x = np.linspace(-1,1,4001)
    speed = np.sqrt(energy**2-1+fig1.W(x*x-1)**2)
    tau = cumulative_simpson(1/speed, x=x, initial=0.)
    duration = tau[-1]
    log_z = cumulative_simpson(cap.kappa/(speed*(energy+speed)), x=x, initial=0.)
    z = np.exp(log_z-log_z[len(x)//2])
    assert np.allclose(z[[0,-1]], [1/a,a], atol=1e-9, rtol=0)
    assert abs(duration-2*rider["duration"]) < 1e-8
    phase = tau/duration
    z_at = PchipInterpolator(phase,z)
    b_at_z = PchipInterpolator(z_path,bb)
    bb_local = b_at_z(z)
    bb_local[[0,-1]] = [-B,B]
    b_at = PchipInterpolator(phase,bb_local)
    return cap, rider, a, cross, path, duration, phase, z, z_at, b_at


def draw():
    cap, rider, a, cross, path, duration, phase, z, z_at, b_at = clock_calibration()
    bb_local = b_at(phase)

    def local_point(u,v):
        # u and v are the clock readings on the two null rays in copy 0.
        n = np.floor(u).astype(int)
        label = z_at(u-n)
        for step in range(1, int(np.max(n,initial=0))+1):
            label = np.where(n>=step, 2*a-1/label, label)
        for step in range(1, int(np.max(-n,initial=0))+1):
            label = np.where(n<=-step, 1/(2*a-label), label)
        return np.array(fig1.xy(AF+2*np.arctan(label)/3,b_at(v)))

    v = np.linspace(0,1,501)
    assert np.max(np.abs(local_point(phase,phase)[1]-
                         (AF+2*np.arctan(z)/3+bb_local)/2)) < 1e-9
    width = .58
    def edge_z(u,v):
        plane = local_point(u,v)
        return np.tan(1.5*(plane[1]-plane[0]-AF))
    u = np.linspace(-2*width,2*width,301)
    assert np.allclose(1/(2*a-edge_z(u+1,1)),edge_z(u,0),atol=1e-9)
    # Limits from both sides have the same derivative under the null seam map.
    assert np.isclose(z_at.derivative()(0),z_at.derivative()(1)/a**2,rtol=1e-6)

    fig, (left,right) = plt.subplots(1,2,figsize=(9,6.15),
        gridspec_kw={"width_ratios":[1.16,1]})
    fig.subplots_adjust(left=.035,right=.965,bottom=.105,top=.83,wspace=.02)
    fig.text(.045,.94,"The same fall through each bubble",color=ink,fontsize=20,weight="bold")
    fig.text(.045,.888,"Translated cap matching   •   axial light rays run at 45° in both views",
             color=ink,fontsize=11)
    for ax,title in zip((left,right),("One complete copy","Three transits, joined")):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title,fontsize=13,loc="center",color=ink,pad=4)
    soft="#d8eaf0"
    left.plot(*fig1.rectangle(-B,B,-B,B)[[0,1,2,3,0]].T,color=ink,lw=1.25)
    left.fill(*np.hstack((local_point(v-2*width,v),local_point(v+2*width,v)[:,::-1])),
              fc=soft,ec="none")
    for pos in (AF,-AF):
        left.plot(*fig1.xy(pos,[-B,B]),ls=(0,(3,4)),lw=.9,color="#69859a")
    for side in (-1,1):
        left.plot(*(side*np.array(fig1.xy(np.array([-B,-AF]), B))),color=capcolor,lw=2)
    left.plot(*path.T,color=red,lw=2.35)
    left.scatter(*np.column_stack((-cross,cross)),s=26,c=red,zorder=5)
    for sign,txt in [(1,"front exit"),(-1,"rear entry")]:
        left.annotate(txt,sign*cross,xytext=(sign*12,sign*10),textcoords="offset points",
                      ha="left" if sign>0 else "right",fontsize=10,color=red)
    left.set(xlim=(-1.85,1.85),ylim=(-1.68,1.68))

    # V=j and V=j+1 are the two null edges in each copy. The vertical
    # sides of the displayed window correspond to X fixed by page choice.
    X = np.array([-width,width])
    for j in range(3):
        right.fill_between(X,j-X,j+1-X,color=soft)
        right.text(-width-.08,j+.5+width,f"Copy {j+1}",va="center",ha="right",size=10,color=ink)
        cx,ct=0,j+.5
        for slope in (-1,1):
            right.plot(X*.49,ct+slope*X*.49,color="#526d83",lw=1.2,ls=(0,(3,2)))
    for j in range(4):
        right.plot(X,j-X,color=capcolor,lw=1.75)
    right.plot([0,0],[0,3],color=red,lw=2.6)
    right.scatter([0]*4,np.arange(4),s=30,c=red,ec="white",lw=.6,zorder=5)
    for j in range(4):
        right.annotate(f"{j*duration:.2f}",(0,j),xytext=(8,6),textcoords="offset points",
                       color=red,size=9)
    right.annotate("",(0,2.84),(0,2.63),arrowprops=dict(arrowstyle="-|>",color=red,lw=1.8))
    right.set(xlim=(-1.43,1.02),ylim=(-.65,3.65))
    fig.text(.05,.062,"Blue shading marks the same window in each copy. Green lines are the cap joins.",
             fontsize=10,color=ink)
    fig.text(.05,.027,"Red numbers give elapsed proper time. The dashed rays at each midpoint show the local light cone.",
             fontsize=10,color=ink)
    out=ROOT/"output"/"translated_minkowski_chain"/"translated-rider-clock.png"
    fig.savefig(out,dpi=185,facecolor="white")
    plt.close(fig)
    print(f"Clock interval {duration:.10f}; seam events and tangent checked.")


if __name__=="__main__":
    draw()
