# Axial coordinates for Figure 1

To draw adjacent copies on the same diagram, first choose null coordinates that stay regular across their common cap. We compactify these coordinates and translate each copy so that its front join coincides with the rear join of the next.

Let \(v_0(x)=v_{\rm cap}(x,0,0)\). On \(x>-1\), choose
\(H(0)=1\), \(H'/H=-1/(1+v_0)\), and
\(G(x)=\exp(\int_0^x ds/(v_0(s)-1))\).
The residue of \(H'/H\) at \(x=1\) is one, so \(H\) extends across
a simple zero, with \(H'(1)<0\). In the front joining chart put
\[
 p=H(1+UV)/U,\qquad q=U\,G(1+UV).
\]
These are exponentiated axial null coordinates. On the original side
they are \(p=e^tH(x)\), \(q=e^{-t}G(x)\). At the join \(q=0\),
\(p=H'(1)V\), including the regular point \(p=q=0\). The product
\(pq=F(x)=H(x)G(x)\) has
\((\log |F|)'=2/(v_0^2-1)\) off its zero. The axial metric is
\((1-v_0^2)\,dp\,dq/(pq)\). In the flat exterior just beyond the
front join in these coordinates, it is
\(-3\,d\log p\,d\log(-q)\) for \(p>0\), \(q<0\).

Set \(B_0=\pi/2\), \(A_F=-B_0/3\). Use
\[
 \mathcal A=A_F+\tfrac23\arctan p,\qquad
 \mathcal B=B_0-2\arctan q.
\]
The code divides its unnormalized null coordinates by their values
at \(t=x=0\) before applying these formulas. Reflect in the center to
use the rear chart. Between the two axial horizons, evenness of \(v_0\)
gives \(H(-x)=H(x)^{-1}\) and \(G(-x)=G(x)^{-1}\), so the normalized
coordinates invert under \((t,x)\mapsto(-t,-x)\).

For copy \(j\), translate \((\mathcal A,\mathcal B)\) by
\((2jA_F,2jB_0)\). The top edge of copy \(j\) coincides with the
bottom edge of copy \(j+1\) on the join. Its open interval in the
first coordinate is \((2jA_F-B_0,\,2jA_F-A_F)\). At the outer ends
of this interval, \(|p|\) diverges, so neither endpoint belongs to
the join. After translating, plot horizontal and vertical coordinates
\((\mathcal B-\mathcal A)/2\) and \((\mathcal B+\mathcal A)/2\),
respectively.

In the extension adjoining the central front, the flat future null
edges are \(\mathcal A=\pi/6\) and \(\mathcal B=3\pi/2\), in the plotted
coordinates after translation. Their corner is \(i^+_{\rm add}\);
the first edge shares the limit \((\pi/6,\pi/2)\) with the rear
axial horizon. The past locations follow by reflection. The plotted
traveler tends to the timelike corner of each flat exterior.

