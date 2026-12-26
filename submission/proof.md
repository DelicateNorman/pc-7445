---
title: "Absorber localization with prescribed Kirkwood–Dirac negativity"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-7445: Partial result"
---

# Results and conventions

**Partial result.** In (a) we solve the two-path case and give higher-dimensional results for zero negativity with no dark ports at $t\ge1/9$, one bright port with feasible data, saturation of the KD ceiling, and a specific unattained supremum in four paths. Section 4 gives a formal real algebraic reduction. We do not claim an explicit tight solution with optimizers for unrestricted data in general dimension.

**Part (b): two different comparisons.** When both probe and readout can be chosen, the optimal two-path error is $t^N/2$ for every positive $N$. No KD negativity or dark ports are needed. When the probe is held fixed, dark data alone need not determine the exponent. At every fixed $0<t<1$, take the same balanced two-path probe and no empty-device dark ports. An explicit readout with negative real Kirkwood–Dirac (KD) entries has strictly better asymptotic error exponent than *every* readout without such entries on that probe. The exponents on these two sides have a limiting ratio of two for weak absorption when the apparatus can be set using the known transmittance. We also give a single fixed readout with a strict advantage for all sufficiently weak absorbers, with no vanishing outcome probability there. Its advantage is of higher order.

Write $s=\sqrt t$, $h=1-s$, $L=1-t$ and $q=N_{\rm tot}$. Let $U_{ma}=\langle m|a\rangle$, $z_{ma}=U_{ma}\psi_a$, $p_a=|\psi_a|^2$, and $B_{ma}=|z_{ma}|^2$. Rephase each output so $c_m=\sum_a z_{ma}\ge0$ is real. Then $k_{ma}=\operatorname{Re} K(a,m)=c_m\operatorname{Re}z_{ma}$. We use dark data consisting of the dark set $D=\{m:c_m=0\}$ and $B_{ma}$ on it. The actual dark click probabilities are $h^2 B_{ma}$. Summed weights can also be encoded in Section 4.

Under location $a$ the photon leaves amplitude $c_m-hz_{ma}$ in output $m$. Absorption has probability $Lp_a$. Thus, including all records, the optimal one-trial success probability $P$ for a design obeys
$$
 dP=L\max_a p_a+\sum_m\max_a(c_m^2-2h k_{ma}+h^2B_{ma}). \tag{1}
$$
This follows by choosing a most likely location for each record under the uniform prior. The dose is $L/d$ since $\sum_a p_a=1$.

# Complete two-path formula

If both ports are bright, feasible $q$ range from $0$ to $1/8$. Put
$$
 r=\frac{1-\sqrt{1-8q}}{2}.
$$
The exact maximum is
$$
 P_* = \frac{1+L(1-2r^2)}{2}. \tag{2}
$$
For $q>0$ an attaining probe and orthogonal readout are
$$
 \psi=(\sqrt{1-x},\sqrt{x})^T,\qquad
 U=\begin{pmatrix}\sqrt{1-y}&-\sqrt y\\ \sqrt y&\sqrt{1-y}\end{pmatrix},
 \qquad x=r^2,\quad y=(1-r)/2.
$$
At $q=0$ illuminate a single path and split its empty output between both ports in any positive proportions.

If there is one dark port, necessarily $q=0$. Its two $B$ entries must both equal some $w\in[0,1/4]$. These conditions suffice. The success is fixed at
$$
 P_* = \frac{1+L\sqrt{1-4w}}{2}. \tag{3}
$$
Take a probe with larger occupation $(1+\sqrt{1-4w})/2$ and measure in a basis containing it.

**Proof.** Relabel paths and outputs so $p=p_1\ge1/2$ and $u=|U_{11}|^2\ge1/2$. The two click probability differences (location 1 minus location 2) are $L(1-u-p)$ and $L(u-p)$. The interference term cancels because the product of path attenuations is $s$ under either hypothesis. The absorption difference is $L(2p-1)$. Consequently
$$
 2P-1=L(p+\max(p,u)-1). \tag{4}
$$
The real KD table is
$$
 \begin{pmatrix}
 pu+v &(1-p)(1-u)+v\\
 p(1-u)-v &(1-p)u-v
 \end{pmatrix},\qquad
 |v|\le\sqrt{p(1-p)u(1-u)}.
$$
For either sign of $v$ at most one entry is negative, since the geometric mean of the two entries before the common shift in either row equals the indicated bound. With $x=1-\max(p,u)$ and $y=1-\min(p,u)$,
$$
 q\le\sqrt{x(1-x)y(1-y)}-xy\le(\sqrt x-x)/2.
$$
For the last inequality take the scalar product of the unit vector $(2\sqrt{y(1-y)},1-2y)$ with $(\sqrt{x(1-x)},x)$, then subtract $x$ and divide by two. Hence $q\le1/8$ and $x\ge r^2$. Equation (4) gives (2), with equality for the displayed construction. Indeed $x\le y\le1/2$, the interference shift takes its negative extreme, and $2\sqrt{y(1-y)}=\sqrt{1-x}$. Both ports are bright. For $q>0$ equality forces $p=1-x$, $u=1-y$ and this negative extreme, specifying all maximizers up to phases and relabeling. At zero it forces $p=1$. With one dark port, the bright ray is the probe, so $u=p$ and $w=p(1-p)$, proving (3).

# Closed cases and checks in any dimension

**No negativity at moderate or weak absorption.** For $d\ge2$, $t\ge1/9$ and $q=0$, the optimum with no dark ports is $(1+L)/d$. In fact, for arbitrary dark structure and any $t$ a useful bound at $q=0$ is
$$
 dP\le 1+Lp+h^2(1-p^2),\qquad p=\max_a p_a. \tag{5}
$$
To see this, let $S$ be the set of clicks assigned to a heaviest path, numbered 1. Write $V=\sum_{m\in S}|U_{m1}|^2$. Cauchy–Schwarz applied to the off-diagonal row of the projection $U^*\mathbf1_S U$, of squared off-diagonal norm $V-V^2$ at index 1, gives
$$
 \sum_{m\in S} k_{m1}\ge
 \max(0,pV-\sqrt{p(1-p)V(1-V)}).
$$
The contribution on $S$ above the baseline $\sum_{m\in S}c_m^2$ is at most $h^2p(1-p)$. This is immediate if $V\le1-p$. Beyond that point its upper bound
$$
 h^2 pV-2h(pV-\sqrt{p(1-p)V(1-V)})
$$
is concave with right derivative $h^2p-h\le0$ at $1-p$ for $p<1$. For $p=1$ the expression is nonpositive. Elsewhere discard the nonpositive KD terms and use $\sum_{m,a\ne1}B_{ma}=1-p$ to prove (5). If $t\ge1/9$, then $L\ge2h^2$ and the right side increases strictly up to $p=1$. Every optimal no-dark design illuminates just one path and sends its empty output to every port. If dark ports with zero weights are prescribed, distribute instead over the specified bright ports.

**One bright port.** Now $q=0$ and for every feasible table the sole bright ray is the probe. Form $w_a=\sum_{m\in D}B_{ma}$. Enumerate
$$
 p_a=(1\pm\sqrt{1-4w_a})/2,\quad \sum_a p_a=1.
$$
Keep only feasible choices, using the test of Section 4 if needed. This follows from $w_a=p_a-p_a^2$. For each such choice all realizations give the same value
$$
 dP=L\max_a p_a+(1-h\min_a p_a)^2+h^2\sum_{m\in D}\max_a B_{ma}.
$$
Take the largest value.

**Saturation of the stated KD ceiling.** If $q=(\sqrt d-1)/2$, the probe and empty outputs must be flat and, in the phase gauge of Section 1 with nonnegative input amplitudes, $\sqrt d U$ must be a regular real Hadamard matrix with row sums $\sqrt d$. Conversely these conditions suffice. Indeed
$$
 1+2q=\sum_{ma}|k_{ma}|\le\sum_{ma}c_m|z_{ma}|\le\sqrt d.
$$
Equality for $d>1$ forces $|z_{ma}|=c_m/\sqrt d$ and hence $p_a=1/d$ by column sums. Row normalization gives $c_m=1/\sqrt d$, so all entries are real and each row has a negative sign. Substitution gives
$$
 dP=L/d+(1+h/\sqrt d)^2.
$$
For example $\sqrt d U$ can be a tensor power of the order-four all-ones matrix minus twice the identity (take the difference before tensoring). The trivial $d=1$ design always succeeds.

# Algebraic reduction and a sharp four-path example

The following is a generic elimination procedure, not an evaluated optimum for general parameters. Only a one-variable elimination step has been implemented. It uses polynomial arithmetic, comparisons and ordered real roots of univariate polynomials. There is no optimization over a continuous design space left in the output. Algebraic inputs need only real algebraic arithmetic. Arbitrary exact real parameters are understood with exact comparisons, or one can retain the sign branches symbolically. The size of this recipe precludes any general efficiency claim.

**Build the polynomials.** Use two real arrays $X,Y$ of shape $d\times d$ and set $Z=X+iY$, $B=X^2+Y^2$ entrywise, $p_a=\sum_m B_{ma}$ and $c_m=\sum_a X_{ma}$. Use the following tests, all polynomial of degree at most two in the arrays.

1. Require $\sum_a p_a=1$, and both real and imaginary parts of each off-diagonal entry of $Z^*Z$ zero.
2. Require $\sum_a Y_{ma}=0$ for each $m$, $c_m=0$ on $D$, $c_m>0$ off $D$. Match $B$ on $D$ to the given data. If only sums are specified, impose only the corresponding linear combinations of $B$. If the set itself is unspecified take the union over allowed sets.
3. Compute the signs of $c_m X_{ma}$. Require the sum of the negatives with sign reversed to equal $q$. Branch on a largest $p_a$ and a largest click probability in each row of (1), using weak comparisons. Require the right side of (1) to equal $d b$, with $0\le b\le1$.

Here $b$ is a scalar indeterminate. The arrays exactly encode the experiment. In the reverse direction take $\psi_a=\sqrt{p_a}$. For positive $p_a$ the columns $Z_{\cdot a}/\sqrt{p_a}$ are orthonormal by step 1. Complete them in the remaining slots by any orthonormal basis of their orthogonal complement. This gives $U$ even with empty paths. Conversely every physical design can be rephased into these coordinates, preserving all tests.

**Calculate the bound.** Eliminate the $2d^2$ array entries one by one using the sign rule below. The resulting list of univariate polynomials in $b$ comes with a Boolean sign test. Drop identically zero polynomials after substituting their zero signs. Sort the distinct real roots in $[0,1]$ together with 0 and 1. Test every point and every intervening open interval, using its midpoint. If nothing passes, the data are infeasible. Otherwise the bound is
$$
 P_*=\text{right endpoint of the rightmost passing point or interval}.
$$
It is attained exactly if that point passes. To identify the optimizers, substitute $b=P_*$ and undo the eliminations in reverse order. At each step use **all** passing root points and open intervals for the next entry, including exterior intervals. One sample per chosen interval suffices to build a witness. Complete columns as above and undo arbitrary input and output phase choices. If the endpoint fails, the same lifting applied along the final passing interval gives designs arbitrarily close to the bound. Keeping strict brightness in this step avoids inadvertently optimizing over extra dark ports.

**Sign rule and proof.** Here is an explicit finite elimination rule so the prescription can be used without a multivariate optimization oracle. Suppose the next variable is $x$ and the current test depends on the signs of polynomials $f_1,\ldots,f_j$ in $x$. The coefficients depend on the remaining variables. Branch on the signs needed to determine degrees, including identically zero cases. Form $F$ as the product of the nonconstant polynomials, or 1 if none. Include the two sign patterns at $\pm\infty$ obtained from degrees and leading signs. When $F$ is nonconstant, include all patterns at the distinct real roots of $G=FF'$. This suffices because every bounded interval between consecutive distinct roots of $F$ contains a root of $F'$ and signs are constant between roots. Accept if any included pattern passes.

To obtain the root patterns using only coefficient signs and arithmetic, let $n=\deg G$ and $M$ be multiplication by $x$ on the real polynomials modulo $G$, in the power basis from 0 through $n-1$. For each $e\in\{0,1,2\}^j$ form the symmetric matrix
$$
 H_e(i,l)=\operatorname{Tr}\left(M^{i+l}\prod_\nu f_\nu(M)^{e_\nu}\right),\quad 0\le i,l<n.
$$
Its signature (positive count minus negative count) is
$$
 \sum_{\sigma\in\{-1,0,1\}^j} n_\sigma\prod_\nu \sigma_\nu^{e_\nu},
$$
where $n_\sigma$ counts distinct real roots with that pattern and $0^0=1$. Indeed the trace equals the sum over complex roots with multiplicity by triangularizing $M$. Thus the form on a real test polynomial $v$ of degree below $n$ sums $v(z)^2\prod f_\nu(z)^{e_\nu}$ at distinct roots $z$ with positive multiplicity factors. These evaluations are independent up to conjugation by polynomial interpolation. Each nonzero real term contributes its sign, and each nonzero conjugate pair gives one positive and one negative direction. Repetitions add only positive weights and a possible kernel. This proves the formula. The transform giving all signatures is a tensor power of the invertible three-node Vandermonde matrix, so invert it to keep exactly patterns with $n_\sigma>0$.

Compute signatures by symmetric elimination. Pivot on any nonzero diagonal, count its sign, and take the Schur complement. If all diagonals vanish but an off-diagonal is nonzero, first replace one basis vector by the sum of the two involved. Stop on a zero matrix. All divisions are by quantities tested nonzero. A rational expression $u/v$ has the sign of $uv$ on such a branch. This constructs a finite Boolean combination of polynomial sign tests in one fewer variable. Repeat to reach the promised root list. This is an application of real algebraic elimination, with the reduction and root-selection rule supplied explicitly. The reduction is included to specify feasibility and strict endpoints, not as a claimed solution of the general optimization problem.

**An endpoint genuinely excluded by strict brightness.** Let $d=4$, $t=0$, $q=0$, with exactly two dark rows and their $B$ values
$$
 \frac{1}{4096}
 \begin{pmatrix}
 256&256&1&961\\
 0&0&62&62
 \end{pmatrix}.
$$
The sharp upper bound is $117/256$, and **no design attains it**.

Indeed, the square roots of row 1 sum to one. Equality in Cauchy–Schwarz between the absolute readout and input amplitudes forces
$$
 p=(16,16,1,31)/64,\qquad |U_{1a}|=\sqrt{p_a}.
$$
Take $\psi$ real nonnegative. Row 2 is supported on the last pair and orthogonal to the probe there. Since row 1 is orthogonal to row 2, it is proportional to the probe on that pair by a unit phase. For row 1 to be dark, the first two terms must add with the opposite phase and full magnitude. Thus up to phases the two dark rows are
$$
 (1/2,1/2,-\sqrt{p_3},-\sqrt{p_4}),\qquad
 (0,0,\sqrt{2p_4},-\sqrt{2p_3}).
$$
The remaining plane has orthonormal basis $\psi$ and $v=(1,-1,0,0)/\sqrt2$. For either bright row $c\psi+bv$, choose $c>0$, $w=c^2$, $|b|^2=1-w$. For $a=1,2$ one has
$$
 |c-z_a|^2=w+|z_a-p_a c|^2-p_a^2 w-2(1-p_a)k_a
 \le (1-1/16)w+(1-w)/8.
$$
Here $k_a\ge0$ since $q=0$. For $a=3,4$ the best click contribution is $(63/64)^2 w$. Both alternatives are strictly less than $(63/64)^2 w+(1-w)/8$ because $0<w<1$. The two $w$ values sum to one. Including both dark clicks and absorption now gives
$$
 4P < (63/64)^2+1/8+(961+62)/4096+31/64=117/64.
$$
For $0<\theta<\pi/2$, take the bright rows
$$
 \cos\theta\,\psi+i\sin\theta\,v,\qquad
 \sin\theta\,\psi-i\cos\theta\,v.
$$
They are orthonormal and satisfy $k_a=p_a w$ in each row. As $\theta\downarrow0$ the first row realizes the limiting bright contribution and the second tends to a third dark row contributing $1/8$. This proves sharpness and explains the endpoint test.

# Repetition at fixed prior-averaged dose

**Optimizing the probe as well.** For $d=2$, any positive integer $N$ and $0\le t<1$,
$$
 \min_{\psi,U} P_{\rm err}(N) = \tfrac12 t^N .
 \tag{5a}
$$
One gets the very same minimum if one requires both ports bright and $q=0$. The single-path choice and the exponent obstruction were pointed out in the [revision request](https://github.com/OpenRSI-Foundation/physics-commons/issues/9016#issuecomment-8103124496). Here is a direct finite-sample proof.

Let $A_i,B_i$ be the two single-trial record laws, including absorption, and put $M=\sum_i\min(A_i,B_i)=2(1-P)$. By (4),
$$
 M=1-L(p+\max(p,u)-1)\ge t+L(1-p).
$$
The overlap of the product laws satisfies
$$
 2P_{\rm err}(N)
 =\sum_{i_1,\ldots,i_N}\min\left(\prod_j A_{i_j},\prod_j B_{i_j}\right)
 \ \ge\ \sum_{i_1,\ldots,i_N}\prod_j\min(A_{i_j},B_{i_j})
 =M^N.
$$
This uses independence conditional on location, with the location held fixed. For $p=1$, send the photon through the first path and choose a readout whose first column has squared magnitudes $v,1-v$ with $0<v<1$. The record laws are $(L,tv,t(1-v))$ and $(0,v,1-v)$. Any absorption identifies location 1. In its absence choose location 2. The error is $t^N/2$, the mean dose is $NL/2$, and the only nonzero empty KD entries are $v$ and $1-v$. Conversely $p<1$ makes the displayed bound strictly greater than $t^N$ for twice the error. No split probe attains (5a).

Thus for $0<t<1$ the optimized exponent is $-\log t$; every fixed split probe has exponent at most $-\log(t+L(1-p))<-\log t$. At $t=0$ a single shot can be perfect. Negativity gives **no** advantage in either optimized two-path comparison. This does not say that every design with the same dark data has the same exponent. In fact (6) below shows the contrary.

With a prescribed dark port, Section 2 fixes $p$ up to interchange and forces $q=0$. The two laws in order absorption, bright, dark are
$$
 (Lp,(1-hp)^2,h^2 w),\qquad
 (L(1-p),(1-h(1-p))^2,h^2 w).
$$
They also fix the exponent: use the lemma below for $0<w<1/4$, zero for identical laws at $w=1/4$, and the single-path formula at $w=0$ (allow a zero splitting weight). No comparison here settles the optimized general-$d$ question.

**Holding the probe fixed instead.**

Take $d=2$ and $\psi=(1,1)^T/\sqrt2$. Both hypotheses absorb with probability $a=L/2$, with common survival probability $b=(1+t)/2$. The surviving normalized states are $(s,1)^T/\sqrt{1+t}$ and $(1,s)^T/\sqrt{1+t}$, of overlap $f=2s/(1+t)$. Let $E=\lim_{N\to\infty}-N^{-1}\log P_{\rm err}(N)$ for the optimal classical decision on all $N$ outcomes. We show
$$
 \begin{aligned}
 \max_{q=0} E &= -\log(a+bf)=-\log(a+s),\\
 \max_{\rm all} E &= -\log(a+bf^2)=-\log\left(a+\frac{2t}{1+t}\right).
 \end{aligned} \tag{6}
$$
Both optima are attained without empty-device dark ports. The maxima here hold **at the balanced probe**. Unbalanced probes can use absorption for information about location.

**Nonnegative case.** In the notation of Section 2 the condition $q=0$ gives $|v|\le(1-u)/2$. Every such experiment is classical postprocessing of the path readout. Keep absorptions and send a click in path 1 or 2 to output 1 with respective probabilities
$$
 u+\frac{4sv}{1+t},\qquad 1-u+\frac{4sv}{1+t}.
$$
These lie in $[0,1]$ and reproduce the required probabilities by expansion. Applying this same randomized rule on each trial cannot improve the optimal path-readout error, since a path observer can implement that rule too. The two path distributions are $(a,t/2,1/2)$ and $(a,1/2,t/2)$, giving the first exponent in (6) by symmetry and the exponent lemma below.

**All readouts.** Condition on the survival pattern, which has identical probability under the two hypotheses. Given $n$ survivors, the sum of geometric means of the two record laws is at least $f^n$ by the triangle inequality on the amplitudes. For any distributions $P,Q$ this sum $F$ obeys
$$
 \tfrac12\sum |P-Q|\le\sqrt{1-F^2},
$$
by Cauchy–Schwarz on the differences and sums of square roots. Hence the conditional Bayes error is at least $f^{2n}/4$. Averaging gives the lower bound $(a+bf^2)^N/4$ on error.

Choose
$$
 U_s=\frac1{\sqrt{1+s^2}}
 \begin{pmatrix}1&-s\\ s&1\end{pmatrix}.
$$
Its first output is impossible under location 1, so that a click there certifies location 2. Every other record favors location 1 or ties. The exact error is $(a+bf^2)^N/2$, proving optimality in exponent. Empty-device amplitudes are $(1-s,1+s)^T/\sqrt{2(1+s^2)}$, both positive. The sole negative KD entry has magnitude $s(1-s)/(2(1+s^2))$. For $0<t<1$ the inequality $0<f^2<f$ gives a strict gain on the balanced probe only. At $t=0$ the two exponents coincide, as they must for orthogonal survivors. As $t\uparrow1$, $1-a-s=h^2/2$ and $1-a-bf^2=L^2/[2(1+t)]$, giving the limiting exponent ratio two. Both designs use dose $NL/2$.

**One fixed readout throughout a weak-absorption interval.** Fix $0<r<1$ and use $U_r$ for *all* $r<s<1$. Both empty ports are bright and all record probabilities are positive. The two normalized survivor amplitude vectors are $(A,C)$ and $(B,D')$, proportional with a common positive normalization to
$$
 (s-r,1+rs),\qquad (1-rs,s+r).
$$
Thus $B>A>0$, $C>D'>0$, $B^2-A^2=C^2-D'^2=\Delta$, and $A^2+B^2<1$ (subtract the numerator sum from $(1+r^2)(1+s^2)$ to get $4rs$). Put $x=\log(B/A)$, $y=\log(C/D')$. Then $x>y>0$ since $B^2D'^2-A^2C^2=\Delta(1-A^2-B^2)>0$. For the two full record distributions let $H(z)=\sum_i P_i^z Q_i^{1-z}$. Then
$$
 H(1/2)=a+bf,\qquad
 H'(1/2)=b\Delta\left(\frac{y}{\sinh y}-\frac{x}{\sinh x}\right)>0.
$$
This follows by writing $\Delta=2AB\sinh x=2CD'\sinh y$. Hence the minimum of $H$ is strictly below the path value.

The gain has a sharp weak-absorption expansion. Put $k=(1+r)/(1-r)$. Directly from the amplitudes,
$$
 x=kh+O(h^2),\quad y=h/k+O(h^2),\quad
 \Delta=\frac{2k}{1+k^2}h+O(h^2).
$$
Using $v/\sinh v=1-v^2/6+O(v^4)$ gives $H'(1/2)=(k-k^{-1})h^3/3+O(h^4)$. Uniformly for $z\in[0,1]$,
$$
 H''(z)=4b\left[A^{2z}B^{2-2z} x^2+C^{2z}(D')^{2-2z} y^2\right]
       =4h^2+O(h^3),
$$
since the two amplitude products tend to $1/(1+k^2)$ and $k^2/(1+k^2)$ with $O(h)$ errors. Thus the minimum occurs at $z=1/2-(k-k^{-1})h/12+O(h^2)$ by the mean value theorem. Taylor expansion and $H(1/2)\to1$ give
$$
 E(U_r)-E_{\rm path}=\frac{(k-k^{-1})^2}{72}h^4+O(h^5).
$$
This distinguishes a fixed apparatus from a sequence of measurements that approaches an empty-device null as $t\uparrow1$.

**Exponent lemma.** For distinct strictly positive finite distributions, the equal-prior exponent is $-\log\min_{0\le z\le1}H(z)$. Indeed the minimizing $z$ is interior since $H(0)=H(1)=1$ and $H(1/2)<1$. Bounding a minimum by a weighted geometric mean gives error at most $H(z)^N/2$. Under the probability vector $R_i=P_i^zQ_i^{1-z}/H(z)$ the log-likelihood ratio has mean zero by stationarity and finite variance. With probability tending to one under $R^{\otimes N}$ its sum has absolute value at most $N^{2/3}$ by Chebyshev. There the smaller joint probability is at least $R^{\otimes N}H(z)^N\exp(-N^{2/3})$. This proves the exponent. For the path distributions at $t=0$ only all-absorption records overlap, directly giving the same formula in (6).

# Relation to the literature

The [problem statement](https://openrsi.foundation/openrsi-physics/commons/p/PC-007445/) follows the localization question in the discussion of [J. R. Hance, arXiv:2610.00740v2](https://arxiv.org/abs/2610.00740v2). The comparison here is location 1 versus location 2, with registered absorptions under either hypothesis. Hance's weak detection comparison uses absence versus presence. His Appendix F also discusses the need for care near dark outputs. Equation (6) does not contradict that binary detection analysis.

[Underwood, Hofmann and Hance, arXiv:2609.11416](https://arxiv.org/abs/2609.11416) study locating a blockage with certainty and discuss adaptive strategies. [Chaturvedi et al., arXiv:2607.26293](https://arxiv.org/abs/2607.26293) optimize interaction-free localization, with absorption excluded from the informative success term. Neither is the fixed-readout, all-record minimum-error problem with prescribed KD negativity and dark weights. We make no claim of a new general discrimination theorem or a new elimination algorithm.
