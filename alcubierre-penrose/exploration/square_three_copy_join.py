"""Three complete axial copies with square outlines, and their traveler-rest view."""
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from scipy.interpolate import PchipInterpolator

from translated_rider_clock import B, ROOT, capcolor, clock_calibration, fig1, ink, red
from paper_cap_matching_comparison import transfer


def square_calibration():
    _, _, a, _, path, duration, phase, _, z_at, b_at = clock_calibration()
    copies = (-1,0,1)
    phase_at = PchipInterpolator(b_at(phase),phase)

    def develop(theta,j):
        if j == 0:
            return theta
        return transfer(theta,2*a,back=j>0)

    # One common outgoing null label. Choose the spacing of six endpoints
    # to give each full copy width 2, and of the four crossings to give each
    # transit width .44. All ten events have the same order before and after.
    pi = np.pi
    entry, exit_ = 2*np.arctan([1/a,a])
    knots = [develop(-pi,j) for j in reversed(copies)]
    knots += [develop(entry,-1)] + [develop(exit_,j) for j in copies]
    knots += [develop(2*pi,j) for j in reversed(copies)]
    labels = [-1.25,-1.,-.75,-.66,-.22,.22,.66,.75,1.,1.25]
    assert np.all(np.diff(knots)>0)
    compact = PchipInterpolator(knots,labels)
    boost = np.sqrt(.44/2)
    edge = np.linspace(-pi,pi,901)
    next_edge = transfer(edge,2*a)
    ray = 2*np.arctan(a+np.sqrt(a*a-1))
    assert np.isclose(transfer(ray,2*a),ray)
    return path,duration,copies,phase_at,z_at,develop,compact,boost,edge,next_edge,ray


def draw():
    path,duration,copies,phase_at,z_at,develop,compact,boost,edge,next_edge,ray = square_calibration()
    pi = np.pi
    fig,axes = plt.subplots(1,2,figsize=(9.2,6.8))
    fig.subplots_adjust(left=.045,right=.955,top=.82,bottom=.20,wspace=.12)
    fig.text(.045,.94,"Can the traveler stand still in a square diamond?",color=ink,
             weight="bold",size=19)
    fig.text(.045,.885,"Three complete copies of the translated chain. Both drawings keep light rays at 45°.",
             color=ink,size=11)
    for ax,k,title in zip(axes,[boost,1.],["Square diamonds","Traveler at rest"]):
        def coords(theta,b,j):
            u = k*compact(develop(theta,j))
            rider_theta = 2*np.arctan(z_at(phase_at(b)))
            v = compact(develop(rider_theta,j))/k
            return np.array(np.broadcast_arrays(*fig1.xy(u,v)))

        for j in copies:
            corners = coords(pi*np.array([-1,2,2,-1,-1]),B*np.array([-1,-1,1,1,-1]),j)
            lengths = np.linalg.norm(np.diff(corners,axis=1),axis=0)
            if k==boost:
                assert np.allclose(lengths,2*k/np.sqrt(2))
            ax.fill(*corners,fc=["#f3f1ea","#e2edf2","#f3f1ea"][j+1],
                    ec=ink,lw=1.25)
            for angles,b in ((edge,B),(next_edge,-B)):
                ax.plot(*coords(angles,b,j),color=capcolor,lw=2,zorder=3)
            ax.plot(*coords(ray,np.array([-B,B]),j),ls=(0,(4,2)),color="#41698a",lw=1.45,zorder=5)
            theta = 3*(path[:,1]-path[:,0]+pi/6)
            route = coords(theta,path.sum(axis=1),j)
            dx,dt = np.diff(route,axis=1)
            assert np.all(dt>abs(dx))
            if k==1:
                assert np.max(abs(route[0])) < 2e-7
            if j<1:
                assert np.allclose(coords(edge,B,j),coords(next_edge,-B,j+1),atol=1e-8)
            ax.plot(*route,color=red,lw=2.5,zorder=6)
            ax.scatter(*route[:,[0,-1]],s=22,color=red,edgecolors="white",linewidths=.6,zorder=7)
            if j==0:
                for point,txt,offset in ((route[:,0],"Rear entry",(-10,-9)),
                                         (route[:,-1],"Front exit",(9,9))):
                    ax.annotate(txt,point,xytext=offset,textcoords="offset points",
                                color=red,ha="right" if offset[0]<0 else "left",
                                fontsize=9,zorder=8,bbox=dict(fc="white",ec="none",alpha=.84,pad=1))
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_title(title,color=ink,fontsize=13,weight="bold",pad=9)
        ax.margins(.10)
    fig.legend(handles=[Line2D([],[],color=red,lw=2.5,label="Falling traveler"),
                        Line2D([],[],color=capcolor,lw=2,label="Cap join"),
                        Line2D([],[],color="#41698a",ls="--",label="One light ray through all three copies")],
               loc="lower center",bbox_to_anchor=(.5,.098),ncol=3,frameon=False,fontsize=10)
    fig.text(.5,.060,"The marked entry and exit belong to the middle copy. Each transit takes 2.358 units of proper time.",
             ha="center",fontsize=10,color=ink)
    out=ROOT/"output"/"translated_minkowski_chain"/"square-three-copy-join.png"
    fig.savefig(out,dpi=180)
    plt.close(fig)
    print(f"Verified three congruent squares, both full joins, timelike traveler. Transit {duration:.9f}.")


if __name__=="__main__":
    draw()
