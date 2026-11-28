"""Three global axial copies hinged on their matched null caps.

Use the original compact null coordinates in all expanding regions. Cut the
complementary de Sitter triangle on the far (east) branch of W=0, so the
geodesic crosses the near branch and the South pole without a plotting cut.
The two banks of the far horizon in each copy are physically identified.
The display's third Euclidean coordinate separates paper sheets only.
"""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import patheffects
from de_sitter_cap_chain import (OUT, chart, constants, difference, infinity, p_rate,
                                 polygon, quad, radial_traveler, sectors, shift, xy)
from global_de_sitter_cap_chain import angles, cp, cm, ptable, qtable, verify

pi=np.pi

def from_angles(a,b):
    p=np.interp(a,angles,ptable)
    # At b=-pi both functions give Q=-1. The reflected labeling on the
    # new side makes Q+P=-6 on the entire past boundary b=a-2pi.
    q=np.where(b< -pi,-6-np.interp(b+2*pi,angles,ptable),
               np.interp(b,angles,qtable))
    return xy(p,q)

def first_leg():
    x=3.2
    p=quad(p_rate,0,1)[0]+quad(p_rate,1,x)[0]
    q=p+difference(x)
    a,b=2*np.arctan([-np.exp(-2*(p+cp)),-np.exp(-2*(q+cm))])
    eta,theta=(b-a+pi)/2,(a+b)/2
    dp=p_rate(x)
    da,db=-2*np.sin(a)*dp,-2*np.sin(b)*(dp+2/(1-shift(x)**2))
    slope=(db+da)/(db-da)
    k=slope/np.hypot(np.cos(eta),slope*np.sin(eta))
    c=theta-np.arcsin(k*np.sin(eta))
    eta=np.linspace(-pi/2,eta,4001)
    theta=c+np.arcsin(k*np.sin(eta))
    a,b=theta-eta+pi/2,theta+eta-pi/2
    assert abs(k)<1 and min(a)>-pi and max(a)<pi
    assert np.isclose(b[0],a[0]-2*pi) and b[0]<-pi<b[-1]
    leg=from_angles(a,b)
    assert np.allclose(leg[-1],chart("strip",0,p,q),atol=1e-7)
    return leg

def routes():
    paths=[v-[2*(i-1),0] for i,v in enumerate(radial_traveler())]
    early=first_leg()
    paths[0]=np.vstack([early,paths[0][paths[0][:,1]>early[-1,1]]])
    assert np.isclose(paths[0][0,1],-3) and np.isclose(paths[2][-1,1],1)
    for path in paths:
        dx,dt=np.diff(path,axis=0).T
        assert (dt-abs(dx)).min()>-3e-7
    return paths

def light_ray():
    """Forward null family p=t-F_+(x)=0 in strip, core and left.

    In the middle x=tanh(t); both joins reverse p, preserving zero.
    In copy 1 the global past satisfies b=a-2pi at fixed a. In copy 3,
    q=p+F_+-F_- tends to the left exterior's difference of constants.
    Each compactified segment has constant P, including through W=0.
    """
    a=-2*np.arctan(np.exp(-2*cp))
    start=from_angles(a,a-2*pi)
    end=chart("left",0,0,constants[-1][0]-constants[-1][1])
    pieces=[]
    for region in ("strip","core","left"):
        lower=chart(region,0,0,-42)
        upper=chart(region,0,0,42)
        pieces.append(np.array([lower,upper]))
    pieces[0]=np.vstack([start,pieces[0]])
    pieces[-1][-1]=end
    assert np.allclose(start,[-1,-3]) and np.allclose(end,[-1,1])
    t=np.linspace(-4,4,101)
    x=np.tanh(t)
    assert np.allclose(1-x*x,1+shift(x))
    assert np.allclose(t-np.arctanh(x),0)
    # In copy 3 the left branch has x<-1; an exactly de Sitter tail
    # starts at x=-2. Both the cap shift and 2x-8 are <-1 behind the rear.
    for region,path in zip(("strip","core","left"),pieces):
        dx,dt=np.diff(path,axis=0).T
        assert np.all(dt>0) and np.allclose(dx,dt)
        assert np.allclose(path[:,1]-path[:,0],sectors[region][0])
    return pieces

# Each sheet is isometric as a piece of Euclidean drawing paper. Its
# P direction is the binding of the book; its Q direction can rotate.
hinge=np.array([-.5,.5,0.])
fold=np.deg2rad([-42,0,42])
across=np.stack([.5*np.cos(fold),.5*np.cos(fold),np.sin(fold)/np.sqrt(2)],axis=1)
offset=np.vstack([np.zeros(3),np.cumsum(2*across,axis=0)[:-1]])

def embed(i,pts):
    x,t=np.asarray(pts).T
    return (t-x-2*i)[...,None]*hinge+(t+x+1)[...,None]*across[i]+offset[i]

def check_joins(paths):
    for i in (0,1):
        # Check both open parts of each cap as functions of their actual
        # horizon parameter p, including the opposite sign in the new copy.
        p=np.linspace(-14,14,301)
        for s,d in [("strip","core"),("core","left")]:
            left=embed(i,chart(s,0,p,42))
            right=embed(i+1,chart(d,0,-p,-42))
            assert np.max(abs(left-right))<2e-13
        assert np.allclose(embed(i,paths[i][-1]),embed(i+1,paths[i+1][0]),atol=2e-13)
    for v in across:
        assert np.isclose(v@hinge,0) and np.isclose(v@v,hinge@hinge)
    # Two banks of the east cut have a=-pi and +pi, with b shifted by
    # 2pi. Both take the full finite global conformal-time interval.
    eta=np.linspace(-pi/2,pi/2,401)
    near=from_angles(-2*eta,-pi)
    cut=from_angles(-pi,2*eta-2*pi)
    far=from_angles(pi,2*eta)
    assert np.allclose(near.sum(axis=1),-1)
    assert np.allclose(cut[:,1]-cut[:,0],-1)
    assert np.allclose(far[:,1]-far[:,0],-5)

colors=["#dbe9f2","#f7e4b5","#d8e8d8"]
outlines=["#386a8c","#92691c","#4f7650"]
ink="#203746"; red="#9d1d37"; teal="#087e79"; violet="#5436a0"

def geometry(paths,rays):
    objects=[]
    def put(i,kind,arr,**fields):
        arr=np.asarray(arr)
        objects.append(dict(i=i,kind=kind,local=arr.round(8).tolist(),
                            xyz=embed(i,arr).round(9).tolist(),**fields))
    for i in range(3):
        for s in sectors:
            put(i,"face",polygon(s,0))
            if s in ("left","right"):
                put(i,"future",infinity(s,0))
        put(i,"face",[[-2,-3],[2,-3],[0,-1]])
        put(i,"past",[[-2,-3],[2,-3]])
        put(i,"near",[[2,-3],[0,-1]])
        for a,b in [([-2,-3],[0,-1]),([2,-3],[4,-1])]:
            put(i,"cut",[a,b])
        if i<2:
            put(i,"join",xy(np.array([-3,1]),1))
        if i==2:
            # The rear plane x=-1 at finite t, distinct from the cap join.
            put(i,"rear",xy(1,np.array([-1,1])))
        put(i,"path",paths[i])
        put(i,"light",rays[i])
    return objects

def project(points,yaw,pitch):
    az,el=np.deg2rad([yaw,pitch])
    x,y,z=np.asarray(points).T
    u=np.cos(az)*x+np.sin(az)*z
    d=-np.sin(az)*x+np.cos(az)*z
    return np.column_stack([u,np.cos(el)*y+np.sin(el)*d])

def draw(objects,paths,rays):
    yaw,pitch=-12,10
    def proj(pts): return project(pts,yaw,pitch)
    fig,ax=plt.subplots(figsize=(12,7))
    fig.subplots_adjust(left=.05,right=.96,bottom=.145,top=.86)
    fig.text(.06,.932,"A traveler and a light ray through three de Sitter bubbles",fontsize=21,weight="bold",color=ink)
    fig.text(.06,.89,"Both pass the center of copy 2 at the same event. Each crosses the two teal joins.",fontsize=12,color=ink)
    ax.set_aspect("equal"); ax.axis("off")
    styles={"past":(2.2,"-"),"future":(1.7,"-"),"near":(.8,(0,(4,3))),"cut":(.95,":"),"join":(2.5,"-"),"path":(3.0,"-")}
    styles.update(light=(2.6,(0,(4,2))),rear=(1.8,(0,(6,2,1,2))))
    for kind in ("face","near","cut","past","future","join","rear","path","light"):
        for obj in objects:
            if obj["kind"]!=kind: continue
            i=obj["i"]; pts=proj(obj["xyz"])
            if kind=="face":
                ax.fill(*pts.T,fc=colors[i],ec=outlines[i],alpha=.62,lw=.6)
            else:
                width,ls=styles[kind]
                col={"light":violet,"rear":ink,"path":red,"join":teal}.get(kind,outlines[i])
                line,=ax.plot(*pts.T,color=col,lw=width,ls=ls,solid_capstyle="round")
                if kind in ("path","light"):
                    line.set_path_effects([patheffects.withStroke(linewidth=5,foreground="white"),patheffects.Normal()])
    def mark(i,pt,text,delta,align="center",endpoint=False):
        at=proj(embed(i,np.atleast_2d(pt)))[0]
        ax.scatter(*at,s=45 if endpoint else 36,fc="white" if endpoint else red,ec=red,lw=1.7,zorder=6)
        ax.annotate(text,at,xytext=delta,textcoords="offset points",ha=align,va="center",
                    fontsize=11,color=ink,weight="bold",zorder=8,
                    arrowprops=dict(arrowstyle="-",lw=.85,color=ink,shrinkA=3,shrinkB=5),
                    bbox=dict(facecolor="white",alpha=.93,edgecolor="none",pad=2))
    mark(0,paths[0][0],"Copy 1 · past infinity",(-7,-28),"right",True)
    mark(0,paths[0][-1],"Front 1 / rear 2",(-40,26))
    crossing=proj(embed(1,paths[1][-1:]))[0]
    ax.scatter(*crossing,s=36,fc=red,ec=red,zorder=6)
    seam=proj(embed(1,np.atleast_2d(xy(-2.45,1))))[0]
    ax.annotate("Front 2 / rear 3",seam,xytext=(25,10),textcoords="offset points",
                ha="left",va="center",fontsize=11,color=ink,weight="bold",
                arrowprops=dict(arrowstyle="-",lw=.85,color=ink))
    mark(2,paths[2][-1],"Copy 3 · future infinity",(5,30),"left",True)
    for i,ray in enumerate(rays):
        if i==0:
            ax.scatter(*proj(embed(i,ray[:1]))[0],marker="D",s=39,fc="white",ec=violet,lw=1.6,zorder=7)
        at=proj(embed(i,ray[-1:]))[0]
        ax.scatter(*at,marker="D",s=32,fc="white" if i==2 else violet,ec=violet,lw=1.4,zorder=7)
    for i,pt in enumerate([[-.52,.23],[-.35,.19],[.18,.23]]):
        at=proj(embed(i,np.array([pt])))[0]
        ax.text(*at,str(i+1),color=outlines[i],fontsize=16,weight="bold",ha="center",va="center")
    handles=[plt.Line2D([],[],color=red,lw=3,label="Freely falling traveler"),
             plt.Line2D([],[],color=violet,lw=2.6,ls="--",label="Forward light ray"),
             plt.Line2D([],[],color=teal,lw=2.5,label="Front-to-rear cap join"),
             plt.Line2D([],[],color=ink,lw=1.8,ls="-.",label="Rear horizon of copy 3")]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.06),frameon=False,ncol=4,fontsize=10.5)
    fig.text(.5,.034,"After the second join the ray stays behind the third bubble’s rear horizon, all the way to future infinity.",ha="center",size=11,color=ink)
    ax.margins(x=.13,y=.10)
    for ext in ("png","pdf"):
        fig.savefig(OUT/f"joined-global-trip.{ext}",dpi=175)
    plt.close(fig)

def viewer(objects):
    template=Path(__file__).with_name("joined_de_sitter_trip.html").read_text(encoding="utf-8")
    data=[{k:o[k] for k in ("kind","i","local")} for o in objects]
    (OUT/"joined-global-trip.html").write_text(
        template.replace("/*GEOMETRY*/ []",json.dumps(data,separators=(",",":"))),encoding="utf-8")

if __name__=="__main__":
    verify()
    paths=routes()
    check_joins(paths)
    rays=light_ray()
    check_joins(rays)
    objects=geometry(paths,rays)
    draw(objects,paths,rays)
    viewer(objects)
