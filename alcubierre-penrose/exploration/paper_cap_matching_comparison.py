"""Figure 1's W, launch and null coordinates, continued by the two joins of Appendix B.

In local Figure 1 null coordinates (aa,bb), let theta=3(aa-AF). On the
front join tan(theta/2) is the signed Appendix B.3 coordinate A in units
fixed by the center launch. By reflection the corresponding rear coordinate
is -cot(theta/2) in the same units. Translate by minus twice the traveler's
front value. Iterating the inverse lifted seam map develops a common null
label; the other label is just bb+j*pi. All panels thus preserve null slopes.
"""
from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"paper"/"supplement"/"scripts"))
import bubble_extension_comparison as fig1

pi=np.pi
B,AF=fig1.B,fig1.AF
ink="#253846"; capcolor="#08786d"; red=fig1.RED; blue=fig1.BLUE; copper="#ad651b"

def transfer(theta,delta,back=False):
    if back:
        n=np.floor(theta/(2*pi))
        h=theta/2-n*pi
        return 2*np.arctan2(delta*np.sin(h)-np.cos(h),np.sin(h))+2*pi*n
    n=np.floor((theta+pi)/(2*pi))
    h=theta/2-n*pi
    return pi+2*np.arctan2(np.sin(h)-delta*np.cos(h),np.cos(h))+2*pi*n

def chart(j,aa,bb,delta):
    theta=3*(np.asarray(aa)-AF)
    for _ in range(abs(j)):
        theta=transfer(theta,delta,back=j>0)
    return np.stack(np.broadcast_arrays(*fig1.xy(AF+theta/3,np.asarray(bb)+j*pi)),axis=-1)

def draw():
    cap,rider=fig1.verify_comparison()
    bb,boundaries=fig1.axial_flat_boundaries(cap,rider["scales"])
    a=rider["cross"][0]/rider["scales"][0]
    cross=np.array(fig1.front_xy(*rider["cross"],rider["scales"]))
    raw=rider["future"]
    half=np.vstack([raw[raw.sum(axis=1)<B-1e-12],cross])
    central=np.vstack([-half[:0:-1],half])
    aa=central[:,1]-central[:,0]; qq=central.sum(axis=1)
    fig,axes=plt.subplots(1,2,figsize=(12,6.8))
    fig.subplots_adjust(left=.035,right=.965,top=.80,bottom=.30,wspace=.08)
    fig.text(.05,.932,"Where the same traveler lands",fontsize=23,color=ink,weight="bold")
    fig.text(.05,.88,"Figure 1’s bubble and launch in both panels. Time increases upward and axial light rays run at 45°.",
             fontsize=12,color=ink)
    for index,(ax,delta) in enumerate(zip(axes,[0.,2*a])):
        def point(j,p,q): return chart(j,p,q,delta)
        def line(pts,**kw): ax.plot(*pts.T,**kw)
        for j in range(-1,2):
            edges=np.vstack([np.full_like(bb,-B),boundaries,np.full_like(bb,B)])
            for lo,hi,fc in zip(edges,edges[1:],[fig1.FLAT_FILL,fig1.WALL_FILL]*2+[fig1.FLAT_FILL]):
                pts=point(j,np.r_[lo,hi[::-1]],np.r_[bb,bb[::-1]])
                ax.fill(*pts.T,fc=fc,ec="none",zorder=0)
            corners=point(j,np.array([-B,-B,B,B,-B]),np.array([-B,B,B,-B,-B]))
            line(corners,color=ink,lw=.8)
            for h in (AF,-AF):
                line(point(j,h,np.array([-B,B])),ls=(0,(3,3)),color=blue,lw=.95)
            if j<1:
                edge=np.linspace(-B,-AF,401)
                next_edge=AF+transfer(3*(edge-AF),delta)/3
                assert np.allclose(point(j,edge,B),point(j+1,next_edge,-B))
                line(point(j,edge,B),color=capcolor,lw=2.1)
            if j==-1 or j==1:
                past=j==-1
                edge=np.array([AF,B]) if past else np.array([-B,-AF])
                line(point(j,edge,-B if past else B),color=capcolor,lw=1.5,ls=":")
            if index==1:
                route=point(j,aa,qq)
                dx,dt=np.diff(route,axis=0).T
                assert np.all(dt>=abs(dx)-1e-13)
                if j<1: assert np.allclose(route[-1],point(j+1,aa[0],qq[0]))
                line(route,color=red,lw=2.5,zorder=5)
        if index==0:
            end=np.array(fig1.xy(B+2*AF,3*B))
            future=np.vstack([raw,end])
            line(np.vstack([-future[:0:-1],future]),color=red,lw=2.5,zorder=5)
            for sign,txt in [(-1,r"$i^-$"),(1,r"$i^+$")]:
                ax.annotate(txt,sign*end,xytext=(0,8*sign),textcoords="offset points",
                            ha="center",va="bottom" if sign>0 else "top",size=11,color=ink)
        else:
            for j,k,msg,dy in [(-1,0,"from previous copy",-13),(1,-1,"into next copy",13)]:
                ax.annotate(msg,point(j,aa[k],qq[k]),xytext=(0,dy),textcoords="offset points",
                            ha="center",va="center",size=8.5,color=red)
        # Mark the SAME central outgoing seam in both panels.
        front=point(0,AF,B); rear=point(1,-AF,-B); event=point(0,aa[-1],B)
        assert np.allclose(rear,point(0,AF+2*np.arctan(delta)/3,B))
        assert np.allclose(event,cross)
        assert (delta==0 and np.allclose(front,rear)) or rear[1]>event[1]>front[1]
        def marks(target,front,rear,event):
            target.scatter(*rear,marker="s",s=66,ec=copper,fc="white",lw=1.6,zorder=7)
            target.scatter(*front,marker="o",s=27,ec=blue,fc="white",lw=1.6,zorder=8)
            target.scatter(*event,s=29,ec="white",fc=red,lw=.9,zorder=9)
        marks(ax,front,rear,event)
        ax.set_title(["Horizon-aligned · Figure 1","Translated · Appendix B.3"][index],loc="left",
                     size=14,weight="bold",color=ink,pad=18)
        ax.set_aspect("equal");ax.margins(x=.06,y=.13);ax.axis("off")
        # Use affine position, not the arctan page spacing, for the detail.
        detail=fig.add_axes([.067+index*.48,.142,.38,.125])
        detail.set(xlim=(-.60,2.60),ylim=(-.65,.65));detail.axis("off")
        detail.plot([-.47,2.47],[0,0],color=capcolor,lw=2)
        marks(detail,(0,0),(delta/a,0),(1,0))
        if index==0:
            detail.text(0,-.31,"Both horizons",ha="center",va="top",size=10,color=ink)
        else:
            detail.text(0,-.31,"Old front",ha="center",va="top",size=10,color=blue)
            detail.text(2,-.31,"Next rear",ha="center",va="top",size=10,color=copper)
        detail.text(1,.20,"Crossing",ha="center",size=10,color=red)
    fig.text(.26,.095,"The traveler emerges behind the next rear wall.",ha="center",size=11,color=ink)
    fig.text(.74,.095,"The traveler emerges inside and repeats the transit.",ha="center",size=11,color=ink)
    fig.legend(handles=[Line2D([],[],color=red,lw=2.5,label="Freely falling traveler"),
                        Line2D([],[],color=capcolor,lw=2,label="Joined caps"),
                        Line2D([],[],color=blue,ls="--",label="Axial horizons")],
               loc="lower center",bbox_to_anchor=(.5,.011),ncol=3,frameon=False,fontsize=10.5)
    out=ROOT/"output"/"translated_minkowski_chain";out.mkdir(parents=True,exist_ok=True)
    for ext in ["png","pdf"]:
        fig.savefig(out/f"paper-matching-comparison.{ext}",dpi=180)
    plt.close(fig)
    print(f"Figure 1 energy {rider['energy']:.9g}; normalized shift {-2*a:.9g}; matched all open joins and crossings.")

if __name__=="__main__":
    draw()
