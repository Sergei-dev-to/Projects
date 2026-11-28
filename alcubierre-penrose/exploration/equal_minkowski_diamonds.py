"""Two exact displays of the same five traveler-aligned cap gluings.

Left: a single monotone reparametrization of the developed outgoing null
coordinate gives the five full copies equal widths. Right: a copy-periodic
map aligns all features, including the traveler, by interpolating the
affine translation inside each copy. This second chart is not conformal.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Wedge
from scipy.special import expit
from translated_minkowski_chain import (
    OUT, E, a, develop, geodesic, horizon, ink, join, pi, red, speed, teal, verify, violet,
)

copies=range(-2,3)
theta,f=geodesic()
ray=2*np.arctan(a+np.sqrt(a*a-1))

def step(t):
    t=np.clip(t,1e-10,1-1e-10)
    return expit(1/(1-t)-1/t)

def null_label(j,angle):
    x,t=develop(j,angle,0).T
    return t-x

def boundary_knots():
    # Include the adjacent copies' outer edges to fix both horizon
    # positions even in the first and last displayed diamonds.
    anchors=[]
    for j in range(-3,4):
        for angle,side in [(-pi,-.5),(2*pi,.5)]:
            anchors.append((null_label(j,angle),side-.07*j))
    # Inside the common interval we can space the sampled crossings for
    # legibility. Both fixed rays bracket all six of these events.
    for j in range(-2,4):
        anchors.append((null_label(j,theta[0]),.07*(j-.5)))
    for z,value in [(1/np.tan(ray/2),-.24),(np.tan(ray/2),.24)]:
        anchors.append((null_label(0,2*np.arctan(z)),value))
    x,y=np.array(sorted(anchors)).T
    assert np.all(np.diff(x)>0) and np.all(np.diff(y)>0)
    return x,y

knots,values=boundary_knots()
base_slope=.15*np.min(np.diff(values)/np.diff(knots))

def reparam(p):
    i=np.clip(np.searchsorted(knots,p,side="right")-1,0,len(knots)-2)
    span=knots[i+1]-knots[i]
    z=np.clip((p-knots[i])/span,0,1)
    # Smooth monotone ramp: linear in the interior and flat at either
    # end. The baseline guarantees a strictly positive derivative there.
    ramp=np.where(z<.5,z*step(z/.15),1-(1-z)*step((1-z)/.15))
    return values[i]+base_slope*(p-knots[i])+(values[i+1]-values[i]-base_slope*span)*ramp

def xy(p,q):
    return np.stack(np.broadcast_arrays((q-p)/2,(q+p)/2),axis=-1)

def conformal(j,angle,frac):
    return xy(reparam(null_label(j,angle)),j+frac)

def repeated(j,angle,frac):
    # tan(angle/2) acquires exactly -2a on the outgoing cap. In the
    # unglued exterior angle>pi taper this translation to zero at 2pi.
    lift=np.floor((angle+pi)/(2*pi))
    half=(angle-2*pi*lift)/2
    taper=1-step((angle-pi)/pi)
    blend=frac**2*(3-2*frac)
    arg=np.sin(half)-2*a*blend*taper*np.cos(half)
    adjusted=2*np.arctan2(arg,np.cos(half))+2*pi*lift
    return xy((adjusted/pi-.5-j)/3,j+frac)

def local_directions(angle,frac):
    """Jacobians on the core side. Increasing either null label alone is future null."""
    z=np.tan(angle/2)
    b=frac**2*(3-2*frac)
    den=3*pi*(1+(z-2*a*b)**2)
    p_angle=(1+z*z)/den
    p_frac=-4*a*6*frac*(1-frac)/den
    return xy(p_angle,0),xy(p_frac,1)

def center_cone():
    left,right=local_directions(pi/2,.5)
    # At x=t=0: dtheta/dw=1, df/dq=1/pi and dw/dq=(E-xdot)/(E+xdot).
    traveler=right+pi*(E-speed(0))/(E+speed(0))*left
    return np.array([np.degrees(np.arctan2(v[1],v[0])) for v in (right,traveler,left)])

def check():
    verify(theta,f)
    sample=np.linspace(-pi,pi,901)
    assert np.all(np.diff(theta)>0) and np.all(np.diff(f)>0)
    left,right=local_directions(theta,f)
    assert np.all(left[:,1]>0) and np.all(right[:,1]>0)
    # Numerical path derivatives should lie strictly between the two
    # independently computed null tangents. Omit only the near-horizon
    # samples where differencing almost identical points loses precision.
    track=repeated(0,theta,f)
    tangent=np.gradient(track,axis=0)
    good=(f>.001)&(f<.999)
    def det(v,w): return v[:,0]*w[:,1]-v[:,1]*w[:,0]
    assert np.all(det(right,tangent)[good]>0) and np.all(det(tangent,left)[good]>0)
    assert np.allclose(center_cone(),[9.23159,11.03076,135],atol=1e-4)
    for chart in (conformal,repeated):
        first=None
        for j in copies:
            corners=chart(j,np.array([-pi,-pi,2*pi,2*pi]),np.array([0,1,1,0]))
            sides=corners-np.roll(corners,1,axis=0)
            assert np.allclose(np.linalg.norm(sides,axis=1),1/np.sqrt(2))
            assert np.allclose(np.sum(np.roll(sides,1,axis=0)*sides,axis=1),0)
            if j<2:
                assert np.allclose(chart(j,sample,1),chart(j+1,join(sample),0),atol=1e-11)
            path=chart(j,theta,f)
            if chart is repeated:
                if first is None: first=path-path[0]
                assert np.allclose(path-path[0],first)
            else:
                dx,dt=np.diff(path,axis=0).T
                assert np.min(dt-np.abs(dx))>-1e-13
                test=chart(j,ray,np.linspace(0,1,60))
                assert np.allclose(np.diff(test[:,0]),np.diff(test[:,1]))

def panel(ax,chart):
    ax.set_aspect("equal"); ax.axis("off")
    u=np.linspace(0,1,241)
    def line(points,**kwargs): ax.plot(*points.T,**kwargs)
    for j in copies:
        corners=chart(j,np.array([-pi,-pi,2*pi,2*pi]),np.array([0,1,1,0]))
        ax.fill(*corners.T,facecolor=["#dfebf2","#f6e9cf"][j%2],edgecolor=ink,lw=1.05)
    for j in copies:
        for h in (0.,pi):
            line(chart(j,h,u),color=horizon,lw=.85,ls=(0,(2.5,3)))
        if j<2:
            line(chart(j,np.array([-pi,pi]),1),color=teal,lw=2)
        line(chart(j,ray,u),color=violet,lw=1.7,ls=(0,(4,2)))
        path=chart(j,theta,f)
        line(path,color=red,lw=2.4)
        if j<2:
            ax.scatter(*path[-1],s=27,facecolor="white",edgecolor=red,lw=1.5,zorder=5)
        # Label just outside each right-hand null boundary.
        pos=chart(j,-pi,.5)
        ax.annotate(str(j+3),pos,xytext=(6,-5),textcoords="offset points",
                    color=ink,size=10,ha="left",va="center",weight="bold")
    ax.margins(.065)
    if chart is repeated:
        at=chart(0,pi/2,.5)
        ax.scatter(*at,s=68,facecolor="none",edgecolor=ink,lw=1.2,zorder=7)
        ax.annotate("A",at,xytext=(-6,14),textcoords="offset points",ha="right",
                    weight="bold",color=ink,size=10,
                    arrowprops=dict(arrowstyle="-",lw=.8,color=ink,shrinkB=5))

def detail(fig):
    forward,traveler,backward=center_cone()
    ax=fig.add_axes([.12,.11,.32,.20])
    ax.set(xlim=(-.86,1.22),ylim=(-.18,.98),aspect="equal")
    ax.axis("off")
    ax.add_patch(Wedge((0,0),1,forward,backward,fc="#e3edf2",ec="none"))
    for angle,col,length in [(backward,violet,1),(forward,violet,1),(traveler,red,.88)]:
        tip=length*np.array([np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))])
        ax.annotate("",tip,(0,0),arrowprops=dict(arrowstyle="-|>",lw=1.7,color=col,
                                                shrinkA=0,shrinkB=0,mutation_scale=11))
    ax.text(-.05,.49,"Future light cone",ha="center",size=10,color=ink)
    ax.text(-.035,-.14,"A",ha="right",weight="bold",size=10,color=ink)
    fig.text(.49,.255,"The light cone at A",size=13,weight="bold",color=ink)
    fig.text(.49,.17,f"Measured from the horizontal, forward light rises {forward:.1f}°.\n"
             f"The traveler rises {traveler:.1f}°, inside the shaded cone.",
             size=11,color=ink,linespacing=1.55)

def draw():
    fig=plt.figure(figsize=(11,8))
    fig.text(.045,.94,"The same journey through five equal diamonds",size=21,weight="bold",color=ink)
    fig.text(.045,.89,"Each diamond contains one bubble and its Minkowski exterior. Time increases upward.",size=12,color=ink)
    for i,(chart,title,caption) in enumerate([
        (conformal,"One Penrose diagram","Light rays run at 45° everywhere. The traveler’s\nposition on the drawn edge changes from join to join."),
        (repeated,"The same coordinates in every copy","The local light cone tilts across each diamond.\nAt A the traveler passes the center of bubble 3.")]):
        left=.043+i*.50
        fig.text(left,.827,title,weight="bold",size=14,color=ink)
        ax=fig.add_axes([left,.416,.425,.39])
        panel(ax,chart)
        fig.text(left,.335,caption,size=10.8,color=ink,linespacing=1.4)
    detail(fig)
    handles=[Line2D([],[],color=red,lw=2.5,label="Traveler"),
             Line2D([],[],color=violet,ls="--",lw=1.8,label="Light ray"),
             Line2D([],[],color=teal,lw=2,label="Shared cap"),
             Line2D([],[],color=horizon,ls=":",lw=1.2,label="Front and rear horizons")]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.035),ncol=4,
               frameon=False,fontsize=11)
    OUT.mkdir(parents=True,exist_ok=True)
    for ext in ("png","pdf"):
        fig.savefig(OUT/("equal-diamonds."+ext),dpi=175)
    plt.close(fig)

if __name__=="__main__":
    check()
    draw()
