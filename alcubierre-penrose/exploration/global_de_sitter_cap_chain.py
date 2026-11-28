"""Complete every expanding chart in de_sitter_cap_chain with its exact de Sitter past.

In embedding coordinates W=H(X0+X4)=exp(Ht), and Xi are physical
Cartesian coordinates relative to the exterior observer. At W=0 the
hyperboloid gives |Xi|=1/H. The bubble is supported in |x|<2, whereas
this entire sphere lies in 3.5 <= x <= 4.5. Thus the standard global
collar and the whole W<0 region attach smoothly, also off the axis.
Each copy gets its own collar. Only cap disks are glued between copies.

The signed axis is a great circle cut along the South pole. In the
unmodified exterior write a=theta-eta+pi/2, b=theta+eta-pi/2.
tan(a/2)=(Hr+1)/W, tan(b/2)=(Hr-1)/W, where r=x-4. Reparameterize
the old compact null labels separately. Use the same odd angular map
for a and b so that the two de Sitter infinities remain horizontal
and the South-pole cut vertical. Beyond the exterior sectors the
remaining freedom in P keeps the left infinity horizontal as well.
The cap gluing is inherited from the original
chart; matching numbered points are the same event.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from de_sitter_cap_chain import (
    OUT, chart, constants, difference, infinity, p_rate, polygon,
    radial_traveler, sectors, shift, xy,
)

pi = np.pi
angles = np.linspace(-pi, pi, 120001)
cp, cm = constants[1]
left_delay=constants[-1][0]-constants[-1][1]

def make_table(which):
    # Limiting values are assigned exactly at horizons and the cut.
    s = -.5*np.log(np.maximum(abs(np.tan(angles/2)), 1.e-100))
    if which == "p":
        strip = chart("strip",0,s-cp,0)
        static = chart("static",0,s-cp,0)
        pts = np.where((angles<0)[:,None],strip,static)
        values = pts[:,1]-pts[:,0]
        limits = [-1,-3,-5]
    else:
        static = chart("static",0,0,s-cm)
        right = chart("right",0,0,s-cm)
        pts = np.where((angles<0)[:,None],static,right)
        values = pts[:,1]+pts[:,0]
        limits = [-1,1,3]
    values[[0,len(angles)//2,-1]] = limits
    assert np.all(np.diff(values)*np.sign(limits[-1]-limits[0])>0)
    return values

ptable, qtable = make_table("p"), make_table("q")

def angular(u):
    turns=np.floor((u+pi)/(2*pi))
    half=(u-2*pi*turns)/2
    # Average the two normalizations set by the exterior primitives, so
    # the two families of rays both have room near the bubble.
    def scaled(constant):
        return np.arctan2(np.exp(2*constant)*np.sin(half),np.cos(half))
    return 4*turns+2*(scaled(cp)+scaled(cm+left_delay))/pi

def q_display(q):
    turns=np.floor((q+1)/4)
    b=np.interp(q-4*turns,qtable,angles)+2*pi*turns
    return 1+angular(b)

def display(pts):
    x,t = np.asarray(pts).T
    p,q = t-x,t+x
    n = np.floor((p+5)/4)
    a = np.interp(p-4*n,ptable[::-1],angles[::-1])-2*pi*n
    new_p=np.where(p<=-1,-3-angular(a),np.where(p<=1,p,2-q_display(2-p)))
    return xy(new_p,q_display(q))

def global_xy(eta,theta):
    return xy(-3-angular(theta-eta+pi/2),1+angular(theta+eta-pi/2))

def geodesic_past():
    # Continue the previous copy's computed geodesic analytically in the
    # exterior. Along a global timelike geodesic theta=C+asin(k sin eta).
    # Its position and slope in the overlap determine both constants.
    x=3.2
    p=quad(p_rate,0,1)[0]+quad(p_rate,1,x)[0]
    q=p+difference(x)
    a,b=2*np.arctan([-np.exp(-2*(p+cp)),-np.exp(-2*(q+cm))])
    eta,theta=(b-a+pi)/2,(a+b)/2
    ap=-2*np.sin(a)*p_rate(x)
    bp=-2*np.sin(b)*(p_rate(x)+2/(1-shift(x)**2))
    slope=(bp+ap)/(bp-ap)
    k=slope/np.hypot(np.cos(eta),slope*np.sin(eta))
    c=theta-np.arcsin(k*np.sin(eta))
    assert np.isclose(display(chart("strip",0,p,q)),global_xy(eta,theta)).all()
    eta=np.linspace(-pi/2,eta,1801)
    theta=c+np.arcsin(k*np.sin(eta))
    assert abs(k)<1 and theta[0]<-pi<theta[-1]
    cut=np.arcsin(np.sin(-pi-c)/k)
    before,after=eta[eta<cut],eta[eta>cut]
    pieces=[]
    for times,offset in [(np.r_[before,cut],2*pi),(np.r_[cut,after],0)]:
        pieces.append(global_xy(times,c+np.arcsin(k*np.sin(times))+offset))
    return pieces

def verify():
    # Independent check against embedding coordinates in three exterior
    # sectors, both sides of each static horizon, over several epochs.
    for x in [2.2,3.49,3.51,4,4.49,4.51,6]:
        r=2*(x-4)
        sector="strip" if x<3.5 else "right" if x>4.5 else "static"
        for t in [-2,-.3,.4,2]:
            w=np.exp(2*t)
            eta=np.arctan((w+(r*r-1)/w)/2)
            theta=np.arctan2(r,(w+(1-r*r)/w)/2)
            actual=display(chart(sector,0,t-.5*np.log(abs(r+1))-cp,
                                     t-.5*np.log(abs(r-1))-cm))
            assert np.allclose(actual,global_xy(eta,theta),atol=2e-7)
    for p,q in [(-5,1),(-3,-1),(-5,-1)]:
        assert np.allclose(display(xy(p,q)),xy(p,q))
    e=np.linspace(-pi/2,pi/2,401)
    for sign in [-1,1]:
        horizon=global_xy(e,sign*(e+pi/2))
        assert np.allclose(horizon[:,1],-3+abs(horizon[:,0]-2))
        assert np.allclose(global_xy(e,sign*pi)[:,0],2+2*sign)
    assert np.allclose(global_xy(-pi/2,2*e)[:,1],-3)

ink="#263743"
past="#225d88"
cap="#087f6d"
red="#a5323a"
old="#f2eee3"
added="#d5e9f6"

def line(ax,pts,**kw):
    return ax.plot(*np.asarray(pts).T,**kw)

def base(ax):
    ax.set(xlim=(-2.25,4.25),ylim=(-3.28,1.28),aspect="equal")
    ax.axis("off")
    for s in sectors:
        pts=display(polygon(s,0))
        ax.fill(*pts.T,fc=old,ec="#b8b4a9",lw=.7)
        if s in ("left","right"):
            line(ax,display(infinity(s,0)),color=ink,lw=2)
    for x in (0,4):
        ax.fill([x,x,2],[-3,-1,-3],fc=added,ec="none")
        line(ax,[(x,-3),(x,-1)],color=ink,lw=1,ls=":")
        line(ax,[(x,-1),(2,-3)],color=past,lw=1.6,ls="--")
    line(ax,[(0,-3),(4,-3)],color=past,lw=3)
    for p1,p2,q in [(-1,3,-1),(-3,1,1)]:
        line(ax,display(xy(np.array([p1,p2]),q)),color=cap,lw=2)

def render():
    verify()
    fig=plt.figure(figsize=(13.4,8.1),facecolor="white")
    fig.text(.046,.945,"Where each copy acquires its de Sitter past",size=23,color=ink,weight="bold")
    fig.text(.046,.905,"Axial conformal diagram  ·  Time increases upward  ·  Radial light rays run at 45°",size=12,color=ink)
    ax=fig.add_axes([.04,.465,.52,.405])
    base(ax)
    ax.text(-.98,1.11,"Future infinity",ha="center",fontsize=10,color=ink)
    ax.text(3,-.86,"Future infinity",ha="center",fontsize=10,color=ink)
    ax.text(1.99,-1.59,"Expanding\nchart",ha="center",va="center",color=ink,fontsize=11)
    for x in (.64,3.36):
        ax.text(x,-2.66,"de Sitter\npast",ha="center",va="center",color=past,fontsize=10)
    for x in (0,4):
        ax.text(x,-3.22,"S",ha="center",weight="bold",fontsize=11,color=ink)
    ax.text(2,-3.22,"N",ha="center",weight="bold",fontsize=11,color=ink)
    ax.scatter([0,2,4],[-3]*3,s=34,fc="white",ec=past,zorder=5)
    ax.annotate("Bubble center’s past",xy=(0,-1),xytext=(-2.13,-1.62),ha="left",fontsize=10,color=ink,
                arrowprops=dict(arrowstyle="-",color=ink,lw=.8))
    ax.scatter(0,-1,s=29,fc="white",ec=ink,zorder=6,marker="D")
    notes=fig.add_axes([.58,.47,.39,.39]); notes.axis("off")
    notes.text(0,.90,"One complete past boundary",fontsize=16,weight="bold",color=ink)
    for y,clr,ls,lw,title,description in [
        (.74,past,"-",3,"Global past infinity","Follow the blue line from S through N to S.\nThe two S marks are the same South pole."),
        (.45,past,"--",1.7,"Past horizon of the expanding chart","Across either diagonal the metric is already\nde Sitter. Both blue regions attach here."),
        (.16,cap,"-",2,"Bubble cap joins","These edges connect neighboring copies.\nEqual numbers below mark the same crossing.")]:
        notes.plot([0,.10],[y,y],color=clr,ls=ls,lw=lw)
        notes.text(.14,y,title,va="center",fontsize=12,weight="bold",color=ink)
        notes.text(.14,y-.062,description,va="top",fontsize=10.6,color=ink,linespacing=1.4)
    notes.set(xlim=(0,1),ylim=(-.08,1))
    fig.text(.046,.415,"Three consecutive copies of the repeating chain",size=16,weight="bold",color=ink)
    fig.text(.046,.38,"The red geodesic comes from the first copy’s past infinity and reaches the third copy’s future infinity.",size=11,color=ink)
    segments=radial_traveler()
    for i,path in enumerate(segments):
        ax=fig.add_axes([.033+.326*i,.087,.309,.261])
        base(ax)
        path=display(path-np.array([2*(i-1),0]))
        if i==0:
            pre1,pre2=geodesic_past()
            # Keep one solution in the overlap, splicing on increasing T.
            path=path[path[:,1]>pre2[-1,1]]
            line(ax,pre1,color=red,lw=2.05)
            path=np.vstack([pre2,path])
            ax.scatter(*pre1[0],fc="white",ec=red,s=29,zorder=6)
        assert np.min(np.diff(path[:,1])-abs(np.diff(path[:,0])))>-3e-7
        line(ax,path,color=red,lw=2.05)
        if i==2:
            ax.scatter(*path[-1],fc="white",ec=red,s=29,zorder=6)
        for point,num in ([(path[0],i)] if i else [])+([(path[-1],i+1)] if i<2 else []):
            if i==2:
                ax.scatter(*point,s=13,fc=red,zorder=7)
                ax.annotate("2",point,(-1.82,.19),ha="center",va="center",
                            color="white",fontsize=8,weight="bold",
                            bbox=dict(boxstyle="circle,pad=.21",fc=red,ec="none"),
                            arrowprops=dict(arrowstyle="-",color=red,lw=.85))
                continue
            ax.scatter(*point,s=138,fc=red,ec="white",lw=.9,zorder=6)
            ax.text(*point,str(num),ha="center",va="center",fontsize=8,weight="bold",color="white",zorder=7)
        ax.text(2,-3.17,r"$\mathscr{I}^-$",va="top",ha="center",color=past,size=12)
        ax.text(-1.8,1.15,["First copy","Second copy","Third copy"][i],va="bottom",color=ink,fontsize=11,weight="bold")
    fig.text(.046,.035,"Dotted sides in each blue region trace the same South-pole worldline. The red curve in the first copy passes through this cut.",color=ink,size=10)
    for ext in ("png","pdf"):
        fig.savefig(OUT/f"global-axial-chain.{ext}",dpi=170,facecolor="white")
    plt.close(fig)

if __name__=="__main__":
    render()
