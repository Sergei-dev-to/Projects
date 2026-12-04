"""One complete axial copy drawn around the translated-chain traveler."""
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
from scipy.interpolate import PchipInterpolator

from translated_rider_clock import AF, B, ROOT, capcolor, clock_calibration, fig1, ink, red


def draw():
    _, _, a, _, path, duration, phase, z_path, z_at, b_at = clock_calibration()
    b_to_phase = PchipInterpolator(b_at(phase), phase)
    fixed = a + np.array([-1., 1.])*np.sqrt(a*a-1)
    assert np.allclose(1/(2*a-fixed), fixed)
    assert fixed[0] < 1/a < a < fixed[1]

    def axial_a(z):
        return AF+2*np.arctan(z)/3

    def full(aa,bb):
        # Both null clock labels use the same compactifier on the radar
        # domain. Continue the first with a monotone function of the original
        # null coordinate across the two limiting rays to cover the whole copy.
        first = np.arctan(6*np.asarray(aa))
        second = np.arctan(6*axial_a(z_at(b_to_phase(bb))))
        return np.broadcast_arrays(*fig1.xy(first,second))

    x_check,t_check = full(path[:,1]-path[:,0],path.sum(axis=1))
    assert np.max(abs(x_check)) < 1e-7 and np.all(np.diff(t_check)>0)
    first, last = axial_a(fixed)
    def z_in_copy(u):
        n = np.floor(u).astype(int)
        z = z_at(u-n)
        for k in range(1, 1+int(np.max(n,initial=0))):
            z = np.where(n>=k, 2*a-1/z,z)
        for k in range(1, 1+int(np.max(-n,initial=0))):
            z = np.where(n<=-k,1/(2*a-z),z)
        return z

    bb = np.linspace(-B,B,601)
    # At x=0 the product of the two center-normalized Kruskal labels is one.
    # Invert for the center's other null label using a bounded trigonometric form.
    center_a = AF+(bb+B)/3
    u = np.linspace(-5,6,2201)
    center_v = b_to_phase(B-2*np.arctan(1/z_in_copy(u)))
    center_x,center_t = fig1.xy(u*duration,center_v*duration)
    assert np.all(np.diff(center_v)>0)
    assert np.allclose(center_v[len(u)//2],.5)
    assert np.isclose(center_x[len(u)//2],0.)

    fig,(whole,clock) = plt.subplots(1,2,figsize=(10.1,6.35))
    fig.subplots_adjust(left=.035,right=.97,bottom=.19,top=.80,wspace=.18)
    fig.text(.045,.94,"One bubble in the falling traveler’s coordinates",fontsize=20,
             color=ink,weight="bold")
    fig.text(.045,.882,"Axial section of the translated chain   ·   light travels at 45° in both views",
             color=ink,fontsize=11)
    blue="#cde8f0"
    grey="#f0efec"
    center_color="#744d85"
    def region(lo,hi):
        return full(np.array([lo,hi,hi,lo,lo]),np.array([-B,-B,B,B,-B]))
    whole.fill(*region(-B,B),fc=grey,ec=ink,lw=1.1)
    whole.fill(*region(first,last),fc=blue,ec="none")
    for aa in (first,last):
        whole.plot(*full(aa,bb),color="#548191",ls=(0,(3,3)),lw=1.1)
    whole.plot(*full(center_a,bb),color=center_color,lw=2)
    for aa,edge in (([-B,-AF],B),([AF,B],-B)):
        whole.plot(*full(aa,edge),color=capcolor,lw=2.25)
    whole.plot(x_check,t_check,color=red,lw=2.5)
    whole.scatter([0,0],t_check[[0,-1]],s=27,zorder=5,color=red)
    for sign,label in ((1,"Front exit"),(-1,"Rear entry")):
        whole.annotate(label,(0,t_check[-1] if sign==1 else t_check[0]),
                       xytext=(sign*9,sign*8),textcoords="offset points",color=red,
                       ha="left" if sign==1 else "right",fontsize=10)
    whole.set_title("Complete copy, compactified",color=ink,fontsize=13,pad=13)
    whole.axis("off")
    whole.margins(.10)

    X=np.array([-4.,4.])
    clock.fill_between(X,-X,duration-X,color=blue)
    clock.plot(X,-X,color=capcolor,lw=2.1)
    clock.plot(X,duration-X,color=capcolor,lw=2.1)
    clock.plot(center_x,center_t,color=center_color,lw=2.1)
    clock.plot([0,0],[0,duration],color=red,lw=2.5)
    clock.scatter([0,0,0],[0,duration/2,duration],s=[28,18,28],color=red,zorder=5)
    for t,label,offset in ((0,"Rear entry",(-9,-11)),(duration/2,"Center",(7,3)),
                           (duration,"Front exit",(7,7))):
        clock.annotate(label,(0,t),xytext=offset,ha="right" if offset[0]<0 else "left",
                       textcoords="offset points",color=red if t!=duration/2 else ink,fontsize=9)
    clock.set(xlim=(-2.55,2.55),ylim=(-1.38,duration+1.38),
              xlabel="Signed radar distance",ylabel="Radar time")
    clock.set_title("Measured by the traveler’s clock",color=ink,fontsize=13,pad=13)
    clock.spines[["top","right"]].set_visible(False)
    clock.tick_params(colors=ink,labelsize=9)
    for ax in (whole,clock):
        ax.set_aspect("equal")
    fig.legend(handles=[Line2D([],[],color=red,lw=2.4,label="Falling traveler"),
                        Line2D([],[],color=center_color,lw=2.1,label="Bubble center"),
                        Line2D([],[],color=capcolor,lw=2.1,label="Cap join"),
                        Patch(fc=blue,label="Two-way axial signals")],
               loc="lower center",bbox_to_anchor=(.5,.075),ncol=4,frameon=False)
    fig.text(.5,.039,"The dashed rays bound the clock’s coverage. The blue strip continues past both sides of the right panel.",
             ha="center",fontsize=10,color=ink)
    out=ROOT/"output"/"translated_minkowski_chain"/"single-bubble-radar.png"
    fig.savefig(out,dpi=180,facecolor="white")
    plt.close(fig)
    print(f"Fixed rays {fixed}; center encounter {duration/2:.8f}; front exit {duration:.8f}.")


if __name__=="__main__":
    draw()
