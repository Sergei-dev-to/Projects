"""Axial Penrose development of identical flat-exterior bubbles with translated cap joins.

Units: cap radius and surface gravity 1. In four dimensions use the metric
-dt²+(dx-v dt)²+dy²+dz² with v=-2+(v0(x)+2)b(y²+z²), where a smooth cutoff
b equals one near the joining disk and vanishes outside a larger cylinder.
This makes the exterior exactly Minkowski in moving coordinates.

Write w=t-F_+, q=t-F_-, F'_±=1/(v0±1), F_±(0)=0 in the core. In the front
collar set A=exp(w), B=(x-1)/A on its core side. In the rear collar use
A=-exp(-w), B=-(x+1)/A. Both metrics equal -2 dA dB+dy²+dz², with B
increasing to the future. Across horizons use the signed continuation of A.
Identify the outgoing and incoming frames by (A,B)->(A-2a,B).

With p=(g^(-j)(theta)-pi/2)/pi, the display takes P=p+0.65 tanh(4p) and
Q=j+(2/pi)atan(exp(q)). In the core theta=2 atan(exp(w)); continued in x
it ranges from -pi in the forward exterior to 2pi in the rear exterior.
Both outer endpoints occur at infinite |x|: the constant exterior v=-2
gives F_+-F_-=-2x/3+const there. Each copy is therefore a full rectangle
in null coordinates. At the front A=tan(theta/2); at the next rear
A=-cot(theta_next/2). The resulting lifted circle map g matches the entire
open cap. Only the overlapping segment of consecutive closed drawing edges
is glued; the ends at infinity are excluded. X=(Q-P)/2 and T=(Q+P)/2.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy.integrate import quad, solve_ivp
from scipy.special import expit

OUT=Path(__file__).resolve().parents[1]/"output"/"translated_minkowski_chain"
pi=np.pi
E=2.

def step(x):
    if x<=0: return 0.
    if x>=1: return 1.
    return expit(1/(1-x)-1/x)

def shift(x):
    r=abs(x)
    if r<=.65: return 0.
    if r>=1.8: return -2.
    cap=-np.sqrt(2*r-1)
    if r<.85: return cap*step((r-.65)/.2)
    return cap+(-2-cap)*step((r-1.2)/.6)

def speed(x):
    return np.sqrt(E**2-1+shift(x)**2)

def dw_dx(x):
    return 1/(speed(x)*(E+speed(x)))

d=quad(dw_dx,0,1,points=[.65,.85],epsabs=1e-13)[0]
a=np.exp(d)

def join(theta,inverse=False):
    # Continuous lifts; explicitly reduce before evaluating at the poles.
    arg=np.asarray(theta)
    if inverse:
        n=np.floor(arg/(2*pi))
        h=(arg-2*pi*n)/2
        return 2*np.arctan2(2*a*np.sin(h)-np.cos(h),np.sin(h))+2*pi*n
    n=np.floor((arg+pi)/(2*pi))
    h=(arg-2*pi*n)/2
    return pi+2*np.arctan2(np.sin(h)-2*a*np.cos(h),np.cos(h))+2*pi*n

def develop(j,theta,fraction):
    for _ in range(abs(j)):
        theta=join(theta,inverse=j>0)
    p=(theta-pi/2)/pi
    p=p+.65*np.tanh(4*p)
    q=j+fraction
    return np.stack(np.broadcast_arrays((q-p)/2,(q+p)/2),axis=-1)

def geodesic():
    # xi=atanh(x) regularizes the logarithmic divergence of q at both caps.
    def rates(xi,_):
        x=np.tanh(xi)
        jac=1-x*x
        dw=jac*dw_dx(x)
        dq=dw+((1+x) if x>=.85 else 2*jac/(1-shift(x)**2))
        return [dw,dq]
    xi=np.linspace(0,9,601)
    sol=solve_ivp(rates,(0,xi[-1]),[0,0],t_eval=xi,rtol=2e-12,atol=2e-13)
    assert sol.success
    w,q=[np.r_[-v[:0:-1],v] for v in sol.y]
    tail=quad(dw_dx,np.tanh(xi[-1]),1)[0]
    assert np.isclose(w[-1]+tail,d,atol=1e-11,rtol=0)
    theta=2*np.arctan(np.exp(np.r_[-d,w,d]))
    fraction=np.r_[0,2/pi*np.arctan(np.exp(q)),1]
    return theta,fraction

def verify(theta,fraction):
    sample=np.linspace(-12,12,1201)
    assert np.allclose(join(join(sample),True),sample)
    assert np.allclose(join(join(sample,True)),sample)
    # Both caps are exactly flat over open collars, and at each crossing
    # the flat-coordinate unit tangent is (a/(2E), E/a) on both sides.
    for s in [-.09,-.04,.07,.12]:
        assert np.isclose(shift(1+s)**2-1,2*s)
        assert np.isclose(shift(-1+s)**2-1,-2*s)
    assert np.isclose(np.tan(theta[-1]/2)-2*a,-1/np.tan(theta[0]/2))
    af_dot=np.exp(d)/(2*E)
    ar_dot=np.exp(-(-d))/(2*E)
    assert np.isclose(af_dot,ar_dot) and np.isclose(2*af_dot*E/a,1)
    for j in range(-3,4):
        boundary=np.linspace(-pi,pi,401)
        assert np.allclose(develop(j,boundary,1),develop(j+1,join(boundary),0))
        assert np.allclose(develop(j,theta[-1],1),develop(j+1,theta[0],0))
        dx,dt=np.diff(develop(j,theta,fraction),axis=0).T
        assert np.all(dt-abs(dx)>-1e-14)

ink="#203442"; teal="#087d74"; red="#aa263d"; horizon="#75858a"
violet="#5d4388"

def draw(theta,fraction):
    fig=plt.figure(figsize=(11,7.8))
    fig.text(.055,.94,"A freely falling traveler through five identical bubbles",
             color=ink,weight="bold",size=21)
    fig.text(.055,.895,"Minkowski exterior in every copy   ·   Time points up   ·   Axial light rays run at 45°",
             color=ink,size=12)
    ax=fig.add_axes([.03,.18,.65,.64])
    ax.set_aspect("equal"); ax.axis("off")
    def line(pts,**opts):
        ax.plot(*np.asarray(pts).T,**opts)
    colors=["#e3edf2","#f4e8c9"]
    # After a join the interior label z=exp(w) becomes 1/(2a-z).
    # Either positive fixed point gives a repeating forward light ray.
    z=a+np.sqrt(a*a-1)
    ray=2*np.arctan(z)
    assert np.isclose(join(ray),ray) and np.isclose(z,1/(2*a-z))
    for j in range(-2,3):
        pts=develop(j,np.array([-pi,-pi,2*pi,2*pi]),np.array([0,1,1,0]))
        ax.fill(*pts.T,fc=colors[j%2],ec=ink,lw=1.15)
    for j in range(-2,3):
        for h in (0.,pi):
            line(develop(j,h,np.array([0,1])),color=horizon,ls=(0,(3,3)),lw=1)
        if j<2:
            line(develop(j,np.array([-pi,pi]),1),color=teal,lw=2)
        if j==-2 or j==2:
            lower=(j==-2)
            line(develop(j,np.array([0,2*pi]) if lower else np.array([-pi,pi]),0 if lower else 1),
                 color=teal,lw=2,ls=(0,(2,2)))
        null_segment=develop(j,ray,np.array([0,1]))
        assert np.isclose(*np.diff(null_segment,axis=0)[0])
        line(null_segment,color=violet,lw=1.55,ls=(0,(5,3)))
        route=develop(j,theta,fraction)
        line(route,color=red,lw=2.8)
        mid=len(theta)//2
        lo,hi=mid-10,mid+10
        ax.annotate("",route[hi],route[lo],arrowprops=dict(arrowstyle="-|>",lw=1.6,color=red,mutation_scale=14))
        if j<2:
            ax.scatter(*route[-1],s=38,fc="white",ec=red,lw=1.7,zorder=6)
        guides=develop(j,np.array([-pi,0,pi/2,ray,pi,2*pi]),.5)
        gap=np.argmax(np.diff(guides[:,1]))
        at=(guides[gap]+guides[gap+1])/2
        ax.text(*at,str(j+3),ha="center",va="center",weight="bold",color=ink,size=13)
    for j,k,where in [(-2,0,(-10,-31)),(2,-1,(13,31))]:
        at=develop(j,theta[k],fraction[k])
        ax.annotate("from previous copy" if j<0 else "into next copy",at,xytext=where,
                    textcoords="offset points",ha="center",va="center",size=9,color=red,
                    arrowprops=dict(arrowstyle="-",color=red,lw=.85))
    ax.margins(.085)
    # A close reading of any one join, with positions in the common flat
    # affine coordinate. The window -a/2 ... 5a/2 belongs to both caps.
    panel=fig.add_axes([.685,.29,.29,.42]); panel.set(xlim=(-.5,2.52),ylim=(-1.2,1.2));panel.axis("off")
    panel.text(-.47,1.02,"Where each crossing lands",size=14,weight="bold",color=ink)
    panel.text(-.47,.68,"Positions along one teal join",size=11,color=ink)
    panel.plot([-.4,2.42],[.15,.15],color=teal,lw=2.6)
    for x in (0,2):
        panel.plot([x,x],[.03,.26],color=horizon,lw=1.8)
    panel.scatter(1,.15,s=65,fc="white",ec=red,lw=2,zorder=4)
    for x,txt in [(0,"Old front\nhorizon"),(1,"Traveler"),(2,"Next rear\nhorizon")]:
        panel.text(x,-.02,txt,ha="center",va="top",size=10,color=red if x==1 else ink)
    panel.text(-.47,-.65,"Between the two marks, the traveler\nleaves one interior and enters the next.",size=10.5,color=ink,linespacing=1.45)
    handles=[Line2D([],[],color=red,lw=2.8,label="Freely falling traveler"),
             Line2D([],[],color=violet,lw=1.55,ls="--",label="Repeating light ray"),
             Line2D([],[],color=teal,lw=2,label="Joined caps"),
             Line2D([],[],color=horizon,ls="--",label="Front and rear horizons")]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.084),frameon=False,ncol=4,fontsize=10.4)
    fig.text(.5,.054,"The copies repeat in both directions. The four open circles mark crossings within the displayed chain.",
             ha="center",size=10,color=ink)
    OUT.mkdir(parents=True,exist_ok=True)
    for ext in ("png","pdf"):
        fig.savefig(OUT/("repeating-traveler."+ext),dpi=175)
    plt.close(fig)

if __name__=="__main__":
    theta,fraction=geodesic()
    verify(theta,fraction)
    draw(theta,fraction)
    duration=2*quad(lambda x:1/speed(x),0,1,points=[.65,.85])[0]
    print(f"E={E}, a={a:.9f}, translation={-2*a:.9f}, proper time per copy={duration:.9f}")
