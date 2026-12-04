"""Compare rigid stacking with pointwise cap matching in traveler-adapted null charts."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.interpolate import PchipInterpolator

from translated_rider_clock import AF, B, ROOT, capcolor, clock_calibration, fig1, ink, red
from paper_cap_matching_comparison import transfer


def draw():
    _, _, a, _, path, duration, phase, _, z_at, b_at = clock_calibration()
    phase_at = PchipInterpolator(b_at(phase),phase)
    delta = 2*a
    fixed = a+np.array([-1,1])*np.sqrt(a*a-1)
    ray_angles = 2*np.arctan(fixed)
    assert np.allclose(transfer(ray_angles,delta),ray_angles)
    def local(theta):
        return np.arctan(6*(AF+theta/3))
    end_angle = 2*np.arctan(a)
    s = local(end_angle)
    height = 2*s
    # Spread the adjacent transits on the page with the SAME increasing
    # compactifier for both global null coordinates. Light cones are preserved.
    d = local(transfer(end_angle,delta,back=True))
    def global_label(theta,j):
        for _ in range(abs(j)):
            theta = transfer(theta,delta,back=j>0)
        q = local(theta)
        t = np.clip((np.abs(q)-s)/(d-s),0,1)
        step = t**3*(10-15*t+6*t*t)
        return q+np.sign(q)*(3*s-d)*step

    fig, axes = plt.subplots(1,2,figsize=(9.0,7.8))
    fig.subplots_adjust(left=.035,right=.965,top=.82,bottom=.18,wspace=.12)
    fig.text(.05,.945,"Three copies with the traveler vertical",size=20,weight="bold",color=ink)
    fig.text(.05,.897,"Follow one dashed light ray through a cap. Its two marks must coincide at each crossing.",
             size=11,color=ink)
    edge = np.linspace(-np.pi,np.pi,601)
    nxt = transfer(edge,delta)
    # Use the continuous lift at both compactification endpoints.
    assert np.allclose(nxt[[0,-1]],[0,2*np.pi])
    test = ray_angles[-1]
    bb = np.linspace(-B,B,701)
    for exact,ax in enumerate(axes):
        def coords(j,theta,b):
            rider_theta = 2*np.arctan(z_at(phase_at(b)))
            if exact:
                p = global_label(theta,j)
                q = global_label(rider_theta,j)
            else:
                p = local(theta)+j*height
                q = local(rider_theta)+j*height
            return np.array(np.broadcast_arrays(*fig1.xy(p,q)))
        for j in (-1,0,1):
            corners=coords(j,np.pi*np.array([-1,2,2,-1,-1]), B*np.array([-1,-1,1,1,-1]))
            ax.fill(*corners,fc="#f4f2ee",ec=ink,lw=1.05)
            band=coords(j,ray_angles[[0,1,1,0]],B*np.array([-1,-1,1,1]))
            ax.fill(*band,color="#d3e8ed",ec="none")
            center=coords(j,bb+B,bb)
            ax.plot(*center,color="#9679a1",lw=1,alpha=.7)
            ax.plot(*coords(j,test,bb),color="#305784",lw=1.6,ls=(0,(4,2)),zorder=6)
            theta=3*(path[:,1]-path[:,0]-AF)
            route=coords(j,theta,path.sum(axis=1))
            assert np.max(abs(route[0]))<1e-6 and np.all(np.diff(route[1])>0)
            ax.plot(*route,color=red,lw=2.3,zorder=7)
            for angle,b in ((edge,B),(nxt,-B)):
                ax.plot(*coords(j,angle,b),color=capcolor,lw=1.65,zorder=4)
            if j<1:
                front=coords(j,edge,B)
                rear=coords(j+1,nxt,-B)
                diff=rear-front
                assert np.allclose(diff.sum(axis=0),0,atol=1e-7)
                assert np.allclose(coords(j,end_angle,B),coords(j+1,transfer(end_angle,delta),-B))
                one=coords(j,test,B)
                two=coords(j+1,test,-B)
                if exact:
                    assert np.max(abs(diff))<1e-7
                else:
                    assert np.allclose(two-one,[-s,s])
                ax.scatter(*one,s=64,marker="o",facecolor="white",edgecolor="#305784",lw=1.6,zorder=9)
                ax.scatter(*two,s=17,marker="s",facecolor="#305784",edgecolor="none",zorder=10)
                ax.scatter(*route[:,-1],s=27,facecolor=red,edgecolor="white",lw=.5,zorder=10)
        ax.set_title(["Slide identical drawings together","Match every cap event"][exact],
                     color=ink,weight="bold",size=13,pad=9)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.margins(.06)
    fig.legend(handles=[Line2D([],[],color=red,lw=2.3,label="Falling traveler"),
                        Line2D([],[],color=capcolor,lw=1.8,label="Cap edge"),
                        Line2D([],[],color="#305784",marker="o",mfc="white",ls="none",label="Ray leaving a copy"),
                        Line2D([],[],color="#305784",marker="s",markersize=5,ls="none",label="Same ray entering the next")],
               loc="lower center",bbox_to_anchor=(.5,.103),ncol=2,frameon=False,fontsize=10)
    fig.text(.5,.058,"The ring and square separate under a rigid slide. In the joined spacetime the square sits inside the ring.",
             ha="center",color=ink,size=10)
    fig.savefig(ROOT/"output"/"translated_minkowski_chain"/"vertical-three-copy-join.png",dpi=185)
    plt.close(fig)
    print(f"Checked both full joins at {len(edge)} samples. Rigid-slide offset (-{s:.6f}, +{s:.6f}); transit {duration:.6f}.")


if __name__=="__main__":
    draw()
