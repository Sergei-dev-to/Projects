"""Rotate the square diagram on the page and compare rigid and matched joins."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from square_three_copy_join import B, ROOT, capcolor, fig1, ink, red, square_calibration


def draw():
    path,_,copies,phase_at,z_at,develop,compact,k,edge,next_edge,ray = square_calibration()
    angle = np.arctan((1-k*k)/(1+k*k))
    c,s = np.cos(angle),np.sin(angle)
    rotate = np.array([[c,-s],[s,c]])
    def square(theta,b,j):
        u = k*compact(develop(theta,j))
        v = compact(develop(2*np.arctan(z_at(phase_at(b))),j))/k
        return rotate @ np.array(np.broadcast_arrays(*fig1.xy(u,v)))

    theta = 3*(path[:,1]-path[:,0]+np.pi/6)
    bb = path.sum(axis=1)
    route = square(theta,bb,0)
    rise = route[1,-1]-route[1,0]
    fig,axes = plt.subplots(1,2,figsize=(7.8,6.8))
    fig.subplots_adjust(top=.81,bottom=.17,left=.08,right=.92,wspace=.18)
    fig.text(.055,.94,"Square copies, vertical traveler",size=20,weight="bold",color=ink)
    fig.text(.055,.885,"The page is rotated. The green cap and the dashed ray give the two light directions.",
             color=ink,fontsize=10.4)
    for ax,exact,title in zip(axes,(False,True),("Identical pictures stacked","Cap events matched")):
        def pos(theta,b,j):
            p = square(theta,b,j if exact else 0)
            if not exact:
                p[1] += j*rise
            return p
        for j in copies:
            corners=pos(np.pi*np.array([-1,2,2,-1,-1]),B*np.array([-1,-1,1,1,-1]),j)
            sides=np.diff(corners,axis=1)
            assert np.allclose(np.linalg.norm(sides,axis=0),np.linalg.norm(sides[:,0]))
            assert abs(sides[:,0] @ sides[:,1])<1e-10
            ax.fill(*corners,color=["#f5f1e8","#e0edf1","#f5f1e8"][j+1],ec=ink,lw=1.1)
            ax.plot(*pos(ray,np.array([-B,B]),j),color="#355976",ls=(0,(3,2)),lw=1.6,zorder=4)
            for angles,b in ((edge,B),(next_edge,-B)):
                ax.plot(*pos(angles,b,j),color=capcolor,lw=2,zorder=3)
            pts=pos(theta,bb,j)
            assert np.max(abs(pts[0])) < 2e-7 and np.all(np.diff(pts[1])>0)
            ax.plot(*pts,color=red,lw=2.4,zorder=5)
            if j<1:
                before=pos(ray,B,j)
                after=pos(ray,-B,j+1)
                assert np.allclose(before,after)==exact
                assert np.allclose(pos(edge,B,j),pos(next_edge,-B,j+1))==exact
                assert np.allclose(pts[:,-1],pos(theta[0],bb[0],j+1))
                ax.scatter(*before,s=65,fc="white",ec="#355976",lw=1.5,zorder=6)
                ax.scatter(*after,s=17,marker="s",color="#355976",zorder=7)
                ax.scatter(*pts[:,-1],s=23,fc=red,ec="white",lw=.5,zorder=7)
        ax.axis("off")
        ax.set_aspect("equal")
        ax.margins(.075)
        ax.set_title(title,size=12.5,color=ink,weight="bold",pad=12)
    fig.legend(handles=[Line2D([],[],color=red,lw=2.5,label="Traveler"),
                        Line2D([],[],color=capcolor,lw=2,label="Cap join"),
                        Line2D([],[],color="#355976",marker="o",mfc="white",ls="none",label="Ray leaves"),
                        Line2D([],[],color="#355976",marker="s",ms=5,ls="none",label="Same ray enters")],
               loc="lower center",bbox_to_anchor=(.5,.08),ncol=4,frameon=False,fontsize=9)
    fig.text(.5,.045,"A ring with a square inside marks one shared event on the join.",ha="center",size=10,color=ink)
    fig.savefig(ROOT/"output"/"translated_minkowski_chain"/"rotated-square-cap-comparison.png",dpi=185)
    plt.close(fig)
    print(f"Rotation {np.rad2deg(angle):.3f} degrees; both full seams checked.")


if __name__=="__main__":
    draw()
