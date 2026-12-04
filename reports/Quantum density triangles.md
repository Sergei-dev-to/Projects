# Initial coherence loss of quantized cold density modes

## Model and state

Use subhorizon scales in a periodic comoving box. Assume cold bosons described by a single irrotational flow, small density fluctuations, large occupation, and negligible gradient energy from quantum pressure on all retained scales. Work at tree level in the quantized density–phase effective theory. Its application to a particular heavy relic requires justification from its production state. Let \(\delta\) be number-density contrast, \(\bar n\) mean comoving number density, \(\Pi=\bar n S\) its canonical momentum, and \(S\) the single-particle velocity potential in action units. Use orthonormal real Fourier functions \(f_i\) and write \(\delta=\sum_i q_i f_i,\ \Pi=\sum_i p_i f_i\), with \([q_i,p_j]=i\hbar\delta_{ij}\). Exclude the uniform mode. The spectral cutoff defines the effective theory.

The flow kinetic energy is \(\int (1+\delta)(\nabla\Pi)^2/(2ma^2\bar n)\,d^3x\). The Newtonian potential energy is quadratic in \(\delta\), proportional to \(-\sum_i q_i^2/k_i^2\). These follow by writing the nonrelativistic boson Hamiltonian in density and phase variables. Use symmetric ordering in the cubic term. The distinct-mode vertices used here have commuting factors. The omitted gradient energy is \(\hbar^2\bar n\int (\nabla\delta)^2/(1+\delta)\,d^3x/(8ma^2)\). [Chavanis on the expanding bosonic fluid](https://arxiv.org/abs/1103.2698)

Prepare independent Gaussian wavefunctions \(\psi_i(q)\propto\exp[-q^2/(4s_i^2)+ib_iq^2/(2\hbar)]\). For the matter-era growing solution, \(s_i^2=P(k_i)\) in the chosen normalization, and \(b_i=ma^2\bar n H/k_i^2\) follows from \(\dot q_i=k_i^2p_i/(ma^2\bar n)\) and \(\dot q_i=H q_i\). The Gaussian state and its purity are physical assumptions. For the numerical example use the regime \(|b_i|s_i^2\gg\hbar/2\), with the CDM power-spectrum shape given in the accompanying calculation. The common normalization and matter-era growth cancel from the relative curvatures.

## Quantum trace

For three distinct modes making a triangle, the interaction contains \(\sum_{\mathrm{cyc}} A_i q_i p_j p_l\), where \(A_i=\int f_i\nabla f_j\cdot\nabla f_l\,d^3x/(ma^2\bar n)\). Define \(z_i=b_i+i\hbar/(2s_i^2)\), so \(p_i\psi_i=z_i q_i\psi_i\). Acting on the product state gives the first-order entangling term

\[
\frac{\Delta\Psi}{\Psi_0}=-\frac{i\,\Delta t}{\hbar}\,\Lambda q_1q_2q_3,\qquad
\Lambda=\sum_{\rm cyc}A_i z_jz_l.
\]

The quadratic Hamiltonian acts on each real mode independently. For a fixed \(q_i\), normalize the conditional state of the other two modes and take the modulus of its overlap with the conditional state for \(q'_i\). The squared norm of the difference between their first-order orthogonal tangents is \((\Delta t/\hbar)^2|\Lambda|^2(q_i-q'_i)^2s_j^2s_l^2\). Hence at a one-rms separation the leading contribution to \(-\ln\mathcal V_i\) is

\[
\frac{\Delta t^2}{2\hbar^2}|\Lambda|^2s_1^2s_2^2s_3^2.
\]

Every member of that triangle gets the same contribution. For independent Gaussian partner modes the distinct centered partner products are orthogonal, so their contributions add. In the strongly squeezed limit the leading wavefunction change is a phase. The numerical calculation retains \(z_jz_l\simeq b_j b_l\) and evaluates that phase contribution. It drops the residual width-dependent terms, including on collinear triangles where the leading phase cancels. It gives no finite-time approximation beyond the initial curvature.

## Mode sum

For closed vectors \(\mathbf k+\mathbf p+\mathbf r=0\), integration by parts gives \(\int f_k\nabla f_p\cdot\nabla f_r=-\mathbf p\cdot\mathbf r\int f_k f_p f_r\) for the corresponding triad. Substituting \(b_p\propto1/p^2\) gives the symmetric vertex

\[
\sum_{\rm cyc}\frac{-\mathbf p\cdot\mathbf r}{p^2r^2}
=\frac{2|\mathbf k\times\mathbf p|^2}{k^2p^2r^2}.
\]

The code sums \(P(k)P(p)P(r)\) times the square of this vertex over all signed lattice partners for an axis-aligned cosine. Common real-mode normalization and permutation factors cancel in the ratios. Both partners must lie in the retained sphere. The three runs vary the fundamental and maximum wavenumbers. The sensitivity to the fundamental limits any conclusion about the longest wavelength. The calculation also presupposes the density–velocity relation of an already growing perturbation. With the same initial state, removing perturbing gravity at initialization leaves this instantaneous kinetic contribution intact.
