"""Axial conformal diagram of one chosen two-ended capped chain.

Units c=1. Each copy uses the expanding flat slicing of a de Sitter exterior
(H=2); it is not the entire global de Sitter manifold. Its bubble-frame
radial axis has ds²=-dt²+(dx-u dt)². In the cylinder about the axis use the
shift (u,0,0) for |x|<=1.2; outside the transition use (2x-8,2y,2z).
A smooth four-dimensional realization multiplies the difference between
(-x²,0,0) and the exterior shift by (1-blend(|x|)) times a transverse
cutoff equal to one over the joining disk. This prescribes geometry only.

Null labels p=t-F+, q=t-F-, with F±'=1/(u±1), run from -∞ to +∞
in each horizon-bounded block. Compactify p and q separately, and set
X=(Q-P)/2, T=(Q+P)/2 for their oriented, translated compact labels.
The same odd compactifier, an average of tanh over a symmetric interval,
has exponential end rate 2 in both directions. Where q-p is constant at
infinity we recenter the null labels so the boundary plots horizontally.
The recenterings taper smoothly to zero in the tails, preserving the
original horizon matching even at arbitrarily large finite Killing time.
The shifts by 2 across simple roots line up the shared finite-t null
edges; all four roots have |u'|=2. Primitive constants are continued
across roots using log absolute values. At spatial ends q-p has a finite
limit; its image gives the plotted spacelike conformal infinity.

At the front put U=exp(-2t), x=1+UV; across U=0 use t=log(-U)/2,
x=-1-UV in the next copy. The collar -x² is reflection symmetric,
including the transverse metric. This is the same smooth local matching
as the paper's; it does not reflect the cosmological exterior. As U→0,
p_next=-p_old. The front Q=1 matches the rear Q=-1 after translating
(P,Q) by (-2,2) per copy. For display, translate the three complete axial
charts apart after matching. Only the labeled cap joins identify their
adjacent faces. Page coordinates in the gaps have no spacetime meaning.
"""
from pathlib import Path
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import expit
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parents[1] / "output" / "de_sitter_cap_chain"
OUT.mkdir(parents=True, exist_ok=True)
A, B = 1.2, 2.

def shift(x):
    x = np.asarray(x, dtype=float)
    s = np.clip((np.abs(x)-A)/(B-A), 1e-12, 1-1e-12)
    weight = expit(1/(1-s)-1/s)
    return -x*x*(1-weight) + (2*x-8)*weight

def disk_primitives(x):
    return .5*np.log(np.abs((1+x)/(1-x))), -np.arctan(x)

def exterior_constants(side):
    start, end = side*A, side*B
    result = []
    for sign, seed in zip((1,-1),disk_primitives(start)):
        value = seed + quad(lambda x: 1/(shift(x)+sign), start, end)[0]
        result.append(value-.5*np.log(abs(2*end-8+sign)))
    return result

constants = {side: exterior_constants(side) for side in (-1,1)}

def difference(x):
    if abs(x)<=A:
        plus, minus = disk_primitives(x)
        return plus-minus
    side = np.sign(x)
    cp, cm = constants[side]
    if abs(x)>=B:
        return cp-cm+.5*np.log(abs((2*x-7)/(2*x-9)))
    plus, minus = disk_primitives(side*A)
    return plus-minus+quad(lambda r: 2/(1-shift(r)**2),side*A,x)[0]

def compact(s):
    s=np.asarray(s)
    width=1.4
    return (np.logaddexp(s+width,-s-width)-np.logaddexp(s-width,-s+width))/(2*width)

def recenter(s,offset):
    # Smooth, strictly increasing change of a single null coordinate.
    # The smoothstep below has |weight'| <= 2/16; |offset| < 4.
    s=np.asarray(s)
    z=np.clip((abs(s)-8)/16,1e-12,1-1e-12)
    weight=expit(1/z-1/(1-z))
    return s+offset*weight

def xy(p,q):
    return np.stack(np.broadcast_arrays((q-p)/2,(q+p)/2),axis=-1)

# Sector order is spatial, from negative to positive x.
sectors = {
    "left": (2,0,-1,1), "core": (0,0,1,1), "strip": (-2,0,-1,1),
    "static": (-4,0,1,1), "right": (-4,2,1,-1)}

def chart(sector, j, p, q):
    a,b,sp,sq = sectors[sector]
    left_limit=constants[-1][0]-constants[-1][1]
    right_limit=constants[1][0]-constants[1][1]
    offset=right_limit-left_limit if sector in ("static","right") else 0.
    return xy(a-2*j+sp*compact(recenter(p,offset)),
              b+2*j+sq*compact(recenter(q,-left_limit)))

def infinity(sector,j):
    cp,cm=constants[-1 if sector=="left" else 1]
    p=np.linspace(-20,20,600)
    return chart(sector,j,p,p+cp-cm)

def polygon(sector,j):
    a,b,*_ = sectors[sector]
    a-=2*j
    b+=2*j
    if sector in ("left","right"):
        # Both boundaries run between the two opposite spacelike corners.
        return np.vstack([infinity(sector,j),xy(a-1,b-1)])
    return xy(a+np.array([-1,1,1,-1]),b+np.array([-1,-1,1,1]))

def draw_segment(ax,pair1,pair2,**kw):
    pts=xy(np.array([pair1[0],pair2[0]]),np.array([pair1[1],pair2[1]]))
    ax.plot(*pts.T,**kw)

def p_rate(x):
    speed=np.sqrt(1+shift(x)**2)  # P_center=1, E=√2
    return 1/(speed*(np.sqrt(2)+speed))

def radial_traveler():
    # p changes smoothly across each individual radial domain. Its sign
    # flips at a matched join, as does the signed Killing energy.
    d=quad(p_rate,0,1)[0]
    specs=[(-1,"strip",3.4999,1+1e-12,1,d),
           (0,"core",-1+1e-12,1-1e-12,0,0),
           (1,"left",-1-1e-12,-120,-1,-d)]
    segments=[]
    for j,sector,start,end,anchor,p_anchor in specs:
        x=np.linspace(start,end,950) if j!=1 else -1-np.geomspace(1e-12,119,1200)
        sample=np.abs(x) if j==0 else x
        far=sample[np.argmax(abs(sample-anchor))]
        sol=solve_ivp(lambda r,p: [p_rate(r)],(anchor,far),[p_anchor],
                      method="DOP853",rtol=1e-12,atol=1e-13,dense_output=True)
        assert sol.success
        p=sol.sol(sample)[0]
        if j==0:
            p*=np.sign(x)
        q=p+np.array([difference(z) for z in x])
        segments.append(chart(sector,j,p,q))
    entry=xy(compact(-d),-1)
    exit_=xy(compact(d),1)
    p_end=-d+quad(p_rate,-1,-np.inf)[0]
    cp,cm=constants[-1]
    end=chart("left",1,p_end,p_end+cp-cm)
    return [np.vstack([segments[0],entry]),
            np.vstack([entry,segments[1],exit_]),
            np.vstack([exit_,segments[2],end])]

def background_center_locus():
    """The same fixed exterior radius R=4, evaluated in unmodified de Sitter.

    H R = sin(chi)/cos(eta). On the expanding branch with HR=8, both
    ends approach eta=+pi/2. In planar time X0+X4=e^(Ht)/H; equivalently
    e^(Ht)=(sin(eta)+cos(chi))/cos(eta). Increasing t runs south to north.
    """
    chi=np.linspace(np.pi,0,601)
    eta=np.arccos(np.sin(chi)/8)
    assert np.allclose(eta[[0,-1]],np.pi/2)
    assert np.all(np.abs(np.diff(eta)/np.diff(chi))<1)
    interior=eta[1:-1]
    epochs=(np.sin(interior)+np.cos(chi[1:-1]))/np.cos(interior)
    assert np.all(epochs>0) and np.all(np.diff(epochs)>0)
    return chi/np.pi,.5+eta/np.pi

def main():
    roots=(-1,1,3.5,4.5)
    assert np.allclose(shift(roots),[-1,-1,-1,1])
    for r in roots:
        assert np.isclose(abs((shift(r+1e-5)-shift(r-1e-5))/2e-5),2)
    assert np.all(shift(np.linspace(A,B,100)) < -1)
    assert np.all(shift(np.linspace(-B,-A,100)) < -1)
    for eps in (.1,.01,1e-5):
        assert np.isclose(shift(1+eps),shift(-1-eps))
    for sector,j in [("left",0),("right",0),("left",1)]:
        boundary=infinity(sector,j)
        assert np.ptp(boundary[:,1]) < 1e-6  # well below one pixel
        delta=np.diff(boundary,axis=0)
        use=abs(delta[:,0])>1e-8
        assert np.max(abs(delta[use,1]/delta[use,0]))<=1+1e-7
    for off in (-4.,4.):
        assert np.all(np.diff(recenter(np.linspace(-30,30,12001),off))>0)
    for p in (-3.,0.,3.):
        for src,dst in (("core","left"),("strip","core")):
            assert np.allclose(chart(src,0,p,40),chart(dst,1,-p,-40),atol=1e-12)
    for s in sectors:
        t0=chart(s,0,0.,0.)
        for p,q,slope in ((0.,1.,1.),(1.,0.,-1.)):
            dx,dt=chart(s,0,p,q)-t0
            assert np.isclose(dt,slope*dx)
    segments=radial_traveler()
    fig=plt.figure(figsize=(14.0,8.9),facecolor="white")
    ink,cap,horizon,cosmo,red="#263740","#047d6b","#48749b","#7b5897","#aa303b"
    center_color="#40645c"
    for i,(name,path) in enumerate(zip(("Previous","Middle","Next"),segments)):
        # The same scale on both axes and in all copies; only page offsets vary.
        ax=fig.add_axes([.033+i*.235,.195+i*.116,.481,.438],frameon=False)
        ax.set(xlim=(-2.57,4.37),ylim=(-3.55,1.83),aspect="equal")
        ax.axis("off")
        j=i-1
        path=path-np.array([2*j,0])
        for s in sectors:
            ax.fill(*polygon(s,0).T,facecolor=("#e0eeeb" if i==1 else "#f6eee0"),
                    edgecolor="#b5bdba",linewidth=.85,zorder=1)
            if s in ("left","right"):
                ax.plot(*infinity(s,0).T,color=ink,lw=2.5,zorder=4)
        for a in (-1,1):
            draw_segment(ax,(a,-1),(a,1),color=horizon,ls="--",lw=1.4,zorder=3)
        for p1,p2 in [((-3,-1),(-3,1)),((-5,1),(-3,1))]:
            draw_segment(ax,p1,p2,color=cosmo,ls="-.",lw=1.75,zorder=4)
        for a,b,q in [(-1,3,-1),(-3,1,1)]:
            draw_segment(ax,(a,q),(b,q),color=cap,lw=2.3,zorder=5)
        def label(x,y,s,**kw):
            kw.setdefault("ha","center")
            kw.setdefault("va","center")
            kw.setdefault("fontsize",9.4)
            ax.text(x,y,s,color=ink,zorder=9,**kw)
        label(-.90,1.65,name+" copy",fontsize=14,weight="bold")
        label(-1,1.20,"Future infinity behind bubble")
        label(3.10,-.70,"Future infinity\nahead of bubble",linespacing=1.05)
        # t is proper time on both x=0 (flat core) and x=4 (static observer).
        # Chart constants cancel at infinity, but matter for the interior.
        t=np.linspace(-25,25,901)
        center=chart("core",0,t,t)
        cp,cm=constants[1]
        observer=chart("static",0,t-cp,t-cm)  # |2x-7|=|2x-9|=1 at x=4
        for curve,lower,upper in [(center,(0,-1),(0,1)),(observer,(2,-3),(2,-1))]:
            assert np.allclose(curve[[0,-1]],[lower,upper],atol=1e-12)
            delta=np.diff(curve,axis=0)
            assert np.min(delta[:,1]-abs(delta[:,0]))>-1e-10
        ax.plot(*center.T,color=center_color,ls=(0,(3,2,1,2)),lw=1.35,zorder=5)
        ax.plot(*observer.T,color=ink,ls=(0,(1,2)),lw=1.5,zorder=5)
        ax.scatter(*center[0],marker="D",s=36,facecolors="white",edgecolors=center_color,lw=1.45,zorder=8)
        ax.scatter(*observer[0],marker="v",s=44,facecolors="white",edgecolors=ink,lw=1.3,zorder=8)
        ax.annotate("Center rider’s past",xy=(0,-1),xytext=(-.48,-1.46),
                    ha="right",va="center",fontsize=9.2,color=ink,
                    arrowprops=dict(arrowstyle="-",color="#777e7c",lw=.85,shrinkB=5))
        label(2,-3.28,"Observer O’s past",fontsize=9.2)
        label(2.18,-2.06,"O",ha="left",weight="bold")
        # Breaks at infinite parameter are limits, not additional crossings.
        delta=np.diff(path,axis=0)
        assert np.min(delta[:,1]-abs(delta[:,0]))>-2e-7
        ax.plot(*path.T,color=red,lw=2.5,zorder=7)
        k=np.searchsorted(path[:,1],(path[0,1]+path[-1,1])/2)
        lo=np.searchsorted(path[:,1],path[k,1]-.06)
        hi=min(len(path)-1,np.searchsorted(path[:,1],path[k,1]+.08))
        ax.annotate("",path[hi],path[lo],arrowprops=dict(arrowstyle="-|>",color=red,mutation_scale=13),zorder=8)
        if i==0:
            ax.scatter(*path[0],s=26,facecolor=red,edgecolor="white",lw=.7,zorder=8)
        if i==2:
            ax.scatter(*path[-1],s=43,facecolor="white",edgecolor=red,lw=1.7,zorder=8)
        matches=[(path[0],i)] if i>0 else []
        if i<2:
            matches.append((path[-1],i+1))
        for pt,number in matches:
            ax.scatter(*pt,s=145,c=red,edgecolor="white",lw=1.15,zorder=8)
            ax.text(*pt,str(number),ha="center",va="center",color="white",fontsize=8.5,weight="bold",zorder=9)
        if i==1:
            label(1.54,-1.69,"C₁",rotation=45,fontsize=9)
            label(2.47,-1.69,"C₂",rotation=-45,fontsize=9)
    fig.text(.045,.956,"Where is past infinity in the bubble chain?",fontsize=21,color=ink,weight="bold")
    # Pure global de Sitter inset: expanding patch χ<η+π/2 in angular
    # coordinates. Its closure on global past infinity meets only North.
    ref=fig.add_axes([.080,.672,.167,.219])
    ref.set(xlim=(0,1),ylim=(0,1),aspect="equal")
    ref.axis("off")
    ref.fill([0,0,1],[0,1,1],color="#e0eeeb")
    ref.plot([0,1,1,0,0],[0,0,1,1,0],color="#7e8e8b",lw=1.1,clip_on=False)
    ref.plot([0,1],[0,1],lw=1,ls="--",color="#74928a")
    ref.plot([0,0],[0,1],color=ink,lw=1.7,ls=":")
    ref.plot([0,1],[0,0],color=ink,lw=2.4,clip_on=False)
    ref.scatter(0,0,marker="v",s=50,facecolors="white",edgecolors=ink,zorder=5,clip_on=False)
    ref.text(-.045,.47,"North\n(O)",ha="right",va="center",fontsize=9,color=ink)
    ref.text(1.05,.47,"South",ha="left",va="center",fontsize=9,color=ink)
    ref.text(.5,-.045,"Global past infinity",ha="center",va="top",fontsize=10,color=ink)
    ref.text(.5,1.035,"Global future infinity",ha="center",va="bottom",fontsize=10,color=ink)
    ref.text(.30,.72,"Expanding\npatch",ha="center",va="center",fontsize=9,color=ink)
    amber="#9c590b"
    xs,ys=background_center_locus()
    ref.plot(xs,ys,color=amber,lw=1.8,clip_on=False)
    ref.annotate("",(xs[340],ys[340]),(xs[260],ys[260]),
                 arrowprops=dict(arrowstyle="-|>",color=amber,mutation_scale=10,lw=1.6))
    ref.scatter(1,1,marker="x",s=51,color=amber,lw=1.7,zorder=6,clip_on=False)
    ref.annotate("Bubble removed",xy=(1,1),xytext=(1.34,1.01),ha="left",va="center",
                 fontsize=11,weight="bold",color=amber,annotation_clip=False,
                 arrowprops=dict(arrowstyle="-",color=amber,lw=.9,shrinkB=6))
    ref.text(1.34,.91,"The same center positions trace a spacelike curve.\n"
             "As planar time tends to −∞, it approaches ×.",ha="left",va="top",fontsize=10,color=ink)
    ref.text(1.34,.62,"Only the observer’s triangle touches global past\n"
             "infinity in the expanding patch.",ha="left",va="top",fontsize=10,color=ink)
    handles=[Line2D([],[],color=c,lw=2,ls=ls,label=s) for c,ls,s in
             [(red,"-","Freely falling traveler"),(center_color,(0,(3,2,1,2)),"Center rider"),
              (ink,":","Exterior observer O"),(cap,"-","Cap join"),(horizon,"--","Bubble horizon"),
              (cosmo,"-.","Cosmological horizon")]]
    for handle,marker in zip(handles[1:3],("D","v")):
        handle.set_marker(marker)
        handle.set_markerfacecolor("white")
        handle.set_markersize(5.5)
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.118),ncol=6,
               columnspacing=1.35,frameon=False,fontsize=9.5)
    fig.text(.046,.090,"1   Previous front → middle rear",weight="bold",color=red,fontsize=11)
    fig.text(.505,.090,"2   Middle front → next rear",weight="bold",color=red,fontsize=11)
    fig.text(.046,.046,"Matching numbers mark one event across two copies. Time runs upward in each chart; radial light rays run at 45°.",
             color=ink,fontsize=10.3)
    for suffix in ("png","pdf"):
        fig.savefig(OUT/f"axial-chain.{suffix}",dpi=170,facecolor="white")
    print("Verified pure de Sitter reference locus, observer endpoints, timelike worldlines, cap matches and null slopes.")

if __name__=="__main__":
    main()
