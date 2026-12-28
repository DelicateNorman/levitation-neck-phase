# Do vapour flux and neck phase determine the levitation film?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Equal contributions. Research note for review, 28 December 2026.

## 1. Central problem and proposed matching data

Brandão and Schnitzer [1, Section V D] derive central equations for a sphere levitating on vapour above a liquid bath. At an accumulation of asymptotic regimes the central film should match an outward sequence of bubbles and thin annular necks. They identify a flux condition but leave one matching condition to be found. We propose a specific observable, the phase of the sequence on a doubly logarithmic scale. **Does it remove the ambiguity of the central profile?**

Use $r$ for the radial coordinate, $h>0$ for thickness, $F$ for scaled integrated vapour flux and $W$ for minus the reduced pressure. Our normalized equations are
$$
 \Delta_r h=h''+h'/r=W-r^2/2=:D,\qquad
 W'=\frac{F}{rh^3},\qquad F'=\frac{2r}{h}.
 \tag{1}
$$
Use regular radial data
$$
 h(0)=a>0,\quad h'(0)=0,\quad W(0)=b\in\mathbb R,\quad F(0)=0.
 \tag{2}
$$
In the notation of [1, preprint (5.24)–(5.26)], suppressing breves, set $d=(6E)^{1/16}$ and take
$$
 r_{\rm old}=dr,\quad t_{\rm old}=d^4h,\quad
 p_{\rm old}=-d^2 W,\quad 12r_{\rm old}q_{\rm old}=d^{14}F .
$$
Indeed $d^{16}=6E$ reduces the source to (1). The target flux $F_\infty$ in (5.26) is thus $12\chi\sqrt{2/3}/[(12\sqrt6)^5 d^{14}]$. The target can take any positive value as the rescaled evaporation number varies. This is a question about the reduced central equations, not the validity of lubrication theory at every radius of a physical experiment.

Exclude the flat data $(a,b)=(1,0)$, for which $h=1$, $F=r^2$. In every other case let $R_j$ be successive sufficiently late **downward** crossings $h(R_j)=1$, $h'(R_j)<0$. With $\log$ denoting the natural logarithm, define
$$
 F_\infty=\lim_{r\to\infty}F(r),\qquad
 \theta=\log_8\left(\lim_{j\to\infty}8^{-j}\log R_j\right)
 \pmod 1 .
 \tag{3}
$$
Relabeling the tail changes the real representative by an integer.

**Open question.** Is the map $(a,b)\mapsto(F_\infty,\theta)$ injective on the punctured data half-plane? No assertion that these data are the complete matching rule for the original outer solution is part of the question.

**Results for review.** All regular solutions of (1)–(2) are global with positive thickness. For every nonflat solution the quantities in (3) exist, with both unlogged limits finite and strictly positive. In fact
$$
 \frac{R_{j+1}}{R_j^8}\longrightarrow
 \left(\frac{8\kappa}{16^5 F_\infty}\right)^{1/2},\qquad
 \kappa=1.20984779177770027\ldots .
 \tag{4}
$$
Both data vary continuously. The circle component winds once as the initial data circle the flat point. This does not establish injectivity. The eighth power is suggested by the formal outer matching of [1, Appendix D]; the analysis below concerns actual solutions of the central equations, retaining the source throughout. We use ideas closely related to the planar drainage analysis of Cuesta and Velázquez [2].

## 2. Global continuation and a monotone quantity

Regular means that the fields are continuous at the origin, with the radial equations interpreted by integration. Local existence, uniqueness and continuous dependence follow by contraction. Given a continuous trial $h$ near its positive initial value, integrate first $F'$ from zero, then $W'$ (regular since $F=O(r^2)$), then set
$$
 h_{\rm new}=a+\int_0^r s\log(r/s)(W(s)-s^2/2)\,ds .
$$
On $a/2\le h\le 3a/2$ the dependence of $W$ on $h$ is Lipschitz with factor $O(r^2)$ and the last integral adds another $O(r^2)$. This also gives $h'=br/2+O(r^3)$. Ordinary continuation applies for positive radius and thickness.

Suppose a solution ends at finite $r_*>0$. If $h$ stays bounded below, successive integrations bound all variables, which is impossible. Thus $\liminf h=0$. Since $W\ge b$ gives $h'\ge br/2-r^3/8$, one has $h(r)\le C(r_*-r)$ by integrating to a sequence approaching zero. But $F$ is positive and increasing; hence $W'\ge c(r_*-r)^{-3}$ near the putative end. Integrating twice, using $(rh')'=r(W-r^2/2)$, gives $h'\to+\infty$, a contradiction.

A useful identity special to the evaporating problem is
$$
 \begin{aligned}
 \mathcal E &= r D h'+\tfrac F2(h^{-2}-1)+r^2(h-1),\\
 \mathcal E'&=r\big(D^2+V(h)\big),\\
 V(h)&=h^{-3}-h^{-1}+2h-2
       =(h-1)^2(2h^2+2h+1)/h^3 .
 \end{aligned}
 \tag{5}
$$
Differentiate the first term using $(rh')'=rD$; the terms in $h'$ cancel. Since $\mathcal E(0)=0$, uniqueness gives $\mathcal E(r)>0$ for all $r>0$ on a nonflat solution. Thus no crossing of $h=1$ can be tangential. Also, by Hölder,
$$
 F(r)^{4/3}=\tfrac83\int_0^r s^{4/3} W'(s)^{1/3}ds
 \le C r^2(W(r)-b)^{1/3}.
 \tag{6}
$$

## 3. Escape from the gravitational scale

We show that every nonflat solution satisfies
$$
 \limsup_{r\to\infty}W(r)/r^2=\infty.
 \tag{7}
$$
Suppose instead $W=O(r^2)$ at infinity. Then $D=O(r^2)$, $h=O(r^4)$, $h'=O(r^3)$ and $F=O(r^2)$ by (6). In fact
$$
 h(r)=o(r^4).
 \tag{8}
$$

To prove (8), along any $R\to\infty$ consider $g(s)=h(Rs)/R^4$ and $w(s)=W(Rs)/R^2$. On compact subsets of $0<s<\infty$ the former are precompact in $C^1$ by the radial equation; the latter are increasing and locally bounded. Pass to a common subsequence with limits $g_*,w_*$, using monotone selection for $w$ and local $L^1$ convergence. Then $g_*\ge0$, $g_*=O(s^4)$ and $g_*'=O(s^3)$, with bounds valid for all $s>0$. We have $\Delta_s g_*=w_*-s^2/2$ in distributions. On each component of $\{g_*>0\}$ the limit $w_*$ is constant: the equation for $W'$ gives $w'\to0$ uniformly on interior compact intervals there.

Such a component cannot exist. At its left endpoint both $g_*$ and $s g_*'$ start at zero, also for endpoint zero. On the component $(s g_*')'=s(c-s^2/2)$ for some constant $c$. The right-hand side changes sign at most once, from positive to negative. Thus if $g_*$ becomes positive, it must eventually return to zero with strictly negative derivative (the quartic term dominates at infinity). This contradicts nonnegativity and $C^1$ regularity. This proves (8) by subsequence compactness.

By (5), $\mathcal E(R)=O(R^6)$: only the inverse power needs comment. On $r\ge1$, $r h^{-3}=r^2W'/F\le r^2 W'/F(1)$, so its integral up to $R$ is $O(R^4)$. Choose arbitrarily large $R$ with
$$
 \mathcal E(4R)\le 4^7\mathcal E(R).
$$
Otherwise iteration from a fixed large radius contradicts this polynomial bound. Put $\lambda^2=\mathcal E(R)/R^2>0$. We retain this normalization even if $\lambda$ tends to zero.

Write $H(s)=h(Rs)$, $d_0(s)=D(Rs)$, $A(s)=F(Rs)/(Rs)^2$ on $1/2<s<4$. Primes on these functions denote $s$ derivatives. By (5),
$$
 \int_{1/2}^4(d_0^2+V(H))ds=O(\lambda^2).
$$
Consequently, with $L^2$ norms on this annulus,
$$
 \|H-1\|_2=o(R^2\lambda),\quad
 \|H^{-1}-1\|_2=O(\lambda),\quad
 \|A-1\|_\infty+\|A'\|_2=O(\lambda).
 \tag{9}
$$
Indeed $(H-1)^2\le C(1+H)V(H)$ and (8) controls the supremum of $H$. The square of $H^{-1}-1$ is bounded by $C V(H)$, and $A-1$ is the weighted average of $h^{-1}-1$ with density $2r/(Rs)^2$ up to $Rs$, so Cauchy and (5) apply all the way to the axis. Use $A'=2(H^{-1}-A)/s$. Since $A\ge c R^{-2}$, $m=A^{1/3}$ satisfies
$$
 \|m-1\|_\infty=O(\lambda),\qquad
 \|m'\|_2=O(R^{4/3}\lambda)=o(R^2\lambda).
$$
Also $\|H'\|_{L^2(1,3)}=o(R^2\lambda)$. To see this, multiply $\Delta_s H=R^2d_0$ by $(H-1)\eta^2$ with a smooth cutoff supported in the annulus and equal to one on $[1,3]$. Integration with measure $s\,ds$ and absorbing half the gradient term bounds its squared norm by
$$
 C\big(R^2\|d_0\|_2\|H-1\|_2+\|H-1\|_2^2\big)=o(R^4\lambda^2).
$$

Use the convex function $U(z,A)=z-1+A(z^{-2}-1)/2$. It is minimized at $z=m$ and $U(m,A)\le U(1,A)=0$. Thus
$$
 \frac{\mathcal E(Rs)}{R^2}
 =\frac{s\,d_0 H'}{R^2}+s^2 U(H,A)
 \le\frac{s\,d_0 H'}{R^2}-\frac{s(H-m)d_0'}{R^2},
$$
since $d_0'=R^2s(A/H^3-1)$. Integrate against a fixed nonnegative smooth test function of integral one supported in $(1,3)$. The left side is at least $\lambda^2$. By integration by parts in the second term on the right, (9) and the two derivative estimates bound the right integral above by $o(\lambda^2)$. This contradiction proves (7).

## 4. The large bubble

We give estimates uniform along sequences of starting sections. In an application to one solution a fixed positive lower bound on the incoming flux is available. We do not let this bound go to zero in the neck limit.

At a starting radius $\rho\ge1$ put $R=\sqrt{8W(\rho)}$. Consider the regime
$$
 \begin{gathered}
 R\to\infty,\qquad \rho/R\to0,\qquad
 h(\rho)\ge1,\quad h'(\rho)\ge0,\\
 h(\rho)+\rho h'(\rho)=o(R^4),\qquad
 c\le F(\rho)\le R^2
 \end{gathered}
 \tag{10}
$$
for fixed $c>0$. A nonflat solution has such sections. Take $u\to\infty$ along (7) and $\rho=2u$. On $[u,2u]$, $D\ge W(u)-2u^2\gg u^2$, while $u h'(u)\ge b u^2/2-u^4/8$. Integrating gives $h(2u)\gg u^4$ and $h'(2u)>0$. The upper bound on $h+\rho h'$ follows by integrating $D\le W(\rho)$ from zero. Equation (6) gives $F(\rho)=O(\rho^{3/2} R^{1/2})=o(R^2)$.

Assuming (10) together with the logarithmic bound (13) below, the next downward crossing $r_0$ of one satisfies
$$
 \frac{r_0}{R}\to1,\quad
 S=-h'(r_0)\sim R^3/16,\quad W(r_0)\sim R^2/8,\qquad
 F(r_0)-F(\rho)=O\left(\frac{\rho}{R}+\frac{\log R}{R^2}\right).
 \tag{11}
$$
Up to $R/2$, monotonicity of $W$ gives $D\ge R^2/8-r^2/2$, which is at least a fixed positive multiple of $R^2$ up to $R/3$ and then nonnegative. Hence $h$ increases and
$$
 h(r)\ge1+c_1R^2(r-\rho)^2\qquad(\rho\le r\le R/2)
$$
by radial integration, reducing $c_1$ on the last part. Integrating $2r/h$ gives the flux bound in (11) on this portion. Integrating $W'$ then bounds its increment by $O(R^2/(\rho R))=o(R^2)$.

For $r=Rs$ in any fixed compact subinterval of $0<s<1$, radial integration yields
$$
 h(Rs)/R^4\to g(s)=s^2(1-s^2)/32
 \tag{12}
$$
in $C^1$. Here are details for the initial logarithmic mode. In data coming directly from the axis, $\rho h'(\rho)\le C R^2\rho^2$ by the bound just used. For general sections (10) we additionally impose
$$
  \rho h'(\rho)\log(R/\rho)=o(R^4).
 \tag{13}
$$
This holds for the axis construction and is checked at the returning sections below. It makes $h(\rho)+\rho h'(\rho)\log(r/\rho)$ negligible on this scale. In the integral of $D$ use $W=R^2/8+o(R^2)$; extending the main term down to zero costs $o(R^4)$ since $\rho/R\to0$. The same computation after one integration gives the derivative. This proves (12) up to $1/2$. It continues up to any $1-\delta>1/2$ by a first-exit argument: while $h(Rs)/R^4$ exceeds half the minimum of $g$ on this compact interval, both additional increments of $F,W$ are $o(1)$ and radial integration keeps the profile uniformly close to $g$.

Since $g'(1)=-1/16$, finish near one by continuing as long as $h\ge1$ and $h'\le-R^3/32$ on $1-\delta\le s\le1+\delta$ for a small fixed $\delta$. In the integrals for $F,W$ change variable to height, using the slope bound: the respective increments are $O(R^{-2}\log R)$ and $O(R^{-2})$. Thus the derivative estimate persists by $C^1$ comparison with $g$, and crossing one before $1+\delta$ is forced by the negative sign of the continued quartic there. This proves (11) under (10), (13).

## 5. Passage through the neck

Let $f=F(r_0)$, $H=f/(r_0 S^3)$ and $\ell=H/S$. Thus $f\in[c,2R^2]$, $H\asymp f/R^{10}$. Use the independent variable $\xi=(r-r_0)/\ell$ and write
$$
 y=h/H,\quad v=h'/S,\quad z=WH/S^2,\quad G=F/f .
$$
With dots denoting $\xi$ derivatives the exact equations are
$$
 \begin{aligned}
 \dot y&=v,\qquad
 \dot v=z-\frac{H r^2}{2S^2}-\frac{\ell}{r}v,\qquad
 \dot z=\frac{r_0 G}{r y^3},\\
 \dot F&=\frac{2r}{S y},\qquad r=r_0+\ell\xi .
 \end{aligned}
 \tag{14}
$$
Initially $y=1/H,\ v=-1,\ z=O(H/R^4)$ and $G=1$. We show that the first upward return $r_+$ to $h=1$ has
$$
 \begin{gathered}
 r_+\sim R,\qquad
 W(r_+)=(\kappa+o(1))S^2/H,\qquad
 0<h'(r_+)=O(S/\sqrt H),\\
 0<F(r_+)-f=O(R^{-2}\log R).
 \end{gathered}
 \tag{15}
$$
The constant $\kappa$ is the final curvature of the normalized constant-flux orbit below.

**Incoming part.** Stop at height $y=M$ for a sufficiently large fixed $M$. While $-2\le v\le-1/2$ the elapsed $\xi$ is at most $2/H$, $r-r_0=O(1/S)$, and the flux increment is $O(R^{-2}\log(1/H))=O(R^{-2}\log R)$ by using $y$ as independent variable. This gives $G=1+o(1)$ and
$$
 0<z\le C(H/R^4+y^{-2}),\qquad
 |v+1|\le C(R^{-4}+y^{-1}).
 \tag{16}
$$
The first estimate integrates $y^{-3}$ and the second integrates the first, including both correction terms in $\dot v$. Thus a first exit from the velocity bounds is impossible before $M$. The estimates are uniform for all sufficiently large $M$ below the starting height.

On compact height intervals $M\le y<\infty$, (16) gives subsequential convergence by the equations in height and diagonal extraction. All limits satisfy
$$
 \frac{dv}{dy}=\frac{z}{v},\qquad
 \frac{dz}{dy}=\frac{1}{vy^3},\qquad
 v(\infty)=-1,\quad z(\infty)=0.
 \tag{17}
$$
There is only one such incoming branch near infinity. With $A=v^2$,
$$
 z(y)=\int_y^\infty \frac{dt}{t^3\sqrt{A(t)}},\qquad
 A(y)=1-2\int_y^\infty z(t)\,dt .
$$
On the closed sup-norm ball $|A-1|\le1/2$ over $[M,\infty)$ the composite right-hand side maps into the ball and contracts for large $M$ (both the defect from one and the Lipschitz constant are $O(1/M)$). This proves convergence, independent of subsequences. Height as a coordinate removes any issue with logarithmic shifts of the position of the neck.

**Core.** Starting at $M$ and translating $\xi$ to zero there, the limit equation is
$$
 Y'''=1/Y^3
 \tag{18}
$$
with $Y=M$, $Y'=v(M)$ and $Y''=z(M)$. The incoming part has slope tending to $-1$ and zero limiting curvature. This is the same normalized neck as in the planar drainage analysis of [2], up to scaling and translation.

The solution remains positive and turns once. Indeed $Y''$ is positive and increasing. A putative first zero would have $Y$ bounded above by a constant times distance to the zero because $Y'$ is bounded below. Equation (18) then forces $Y'$ to diverge positively before reaching zero, as in Section 2. Away from zero there is no finite-time blowup. Hence $Y'$ must become positive, and at least quadratic growth gives
$$
 Y''\to\kappa\in(0,\infty),\qquad
 Y=\tfrac12\kappa\xi^2+O(\xi)\quad (\xi\to+\infty).
$$
The definitions do not depend on the choice of $M$ within the incoming branch.

Continuous dependence in (14) gives convergence on every fixed compact interval after this translation, because $y$ stays bounded away from zero in the limit, $\ell/r$ and $Hr^2/S^2$ vanish, and $\dot F=O(R^{-2})$ there. In particular take any sufficiently large fixed $B$ on the outgoing side, at the transverse crossing $Y=B$. The scaled solution reaches the same outgoing height after a single simple minimum, by convergence of $v$ and $\dot v$ and strict convexity on the limiting compact interval. There $v\asymp \sqrt B$, and $z$ is close to the corresponding limiting curvature, bounded above and below independently of large $B$ once $R$ is sufficiently large depending on $B$.

**Outgoing part.** From this height to $1/H$ one has $v\asymp\sqrt y$, $r/r_0=1+o(1)$, and $z$ stays between two positive constants. To spell out the continuation, initially require $\kappa/4<z<2\kappa$, $r<2r_0$, $G<2$ and $0<v<C_0\sqrt y$ with a sufficiently large fixed $C_0$. The corrections in $\dot v$ are then $o(1)$ even at $y=1/H$. Integration of $d(v^2)/dy=2\dot v$ gives the claimed two-sided bounds with room in $C_0$. The time is $O(H^{-1/2})$, the radial increment $O(\sqrt H/S)$, and
$$
 \Delta F\le C R^{-2}\int_B^\infty y^{-3/2}dy,\qquad
 \Delta z\le C\int_B^\infty y^{-7/2}dy.
$$
These estimates close the continuation and ensure the upward crossing. For fixed sufficiently large $B$ the flux increment over the entire neck is as in (15). For the final curvature let $R\to\infty$ and then $B\to\infty$: the last integral tends to zero and the limiting curvature at outgoing height $B$ tends to $\kappa$. This proves (15).

## 6. Iteration and phase

At the outgoing section write $R_*=\sqrt{8W(r_+)}$. Equations (11) and (15) give
$$
 R_*=(1+o(1))\left(\frac{8\kappa}{16^5 f}\right)^{1/2}R^8,\qquad
 c_2 R^7\le R_*\le C_2 R^8 .
 \tag{19}
$$

With $\rho_*=r_+\asymp R$ we have $h(\rho_*)=1$, $h'(\rho_*)=O(R_*)$ by (15), and $c\le F(\rho_*)\le 3R^2$. In particular (10) and (13) are recovered with room to spare.

For clarity, the asymptotic estimates can be iterated without assuming that a sequence of necks already exists. At fixed $c$ use the narrower starting set
$$
 1\le\rho\le R^{1/2},\quad h(\rho)=1,\quad
 0\le h'(\rho)\le R^2,\quad c\le F(\rho)\le R^2 .
 \tag{20}
$$
Every sequence in (20) with $R\to\infty$ satisfies (10), (13), so all preceding convergence statements apply uniformly there by contradiction. For $R$ above a fixed threshold the next outgoing section belongs to (20) with $R_*\ge R^6$, by (19) and the bounds just given. From any nonflat data Section 3 and the first passage starting at $\rho=2u$ allow entry into this set at arbitrarily large scale. The inequalities other than the defining crossing can be made strict, taking $c$ smaller if necessary.

On each ensuing step (11) and (15) give a total increment of $F$ at most $C R^{-1/2}$, summable by the growth of the successive scales. Thus $0<F_\infty<\infty$. The passages cover the whole remaining half-line and produce exactly one downward crossing each. Between the two crossings of a neck the thickness is below one; between necks it exceeds one, by Sections 4–5. Substitution of $f\to F_\infty$ and (11) into (19) gives (4). The true minimum and the unit-height crossings in each neck have radii asymptotic to each other. For a fixed nonflat solution, distinguish the core from the whole interval between unit-height crossings: the scale $\ell\asymp R^{-13}$ is the **core** scale, while $H\asymp R^{-10}$.

Writing $s_j=\log R_j$ and $c_\infty=\tfrac12\log[8\kappa/(16^5 F_\infty)]$, (4) reads $s_{j+1}=8s_j+c_\infty+o(1)$. Summing the geometrically weighted differences yields
$$
 s_j=8^j A-c_\infty/7+o(1),\qquad A=\lim 8^{-j}s_j>0 .
 \tag{21}
$$
Indeed if $A=0$ the bounded remainder would contradict $s_j\to\infty$. It follows also that the number of downward crossings up to radius $r$ is $\log_8\log r+O(1)$. Replacing the crossing radii by the corresponding minimum radii gives the same phase.

These conclusions are locally uniform in nonflat data. A late transverse outgoing crossing strictly inside the inequalities in (20) persists in a neighborhood by continuous dependence. Subsequent flux tails are uniformly small there and hence the total flux is continuous. In particular $f$ is locally bounded above as well as below at all later crossings, making the increments $s_{j+1}-8s_j$ uniformly bounded. Each crossing varies continuously locally, and the weighted series for $A$ converges locally uniformly. Taking the logarithm modulo one eliminates the choice of where to start numbering.

**Winding.** On any positively oriented circle of initial data enclosing $(1,0)$ and lying in $a>0$, the phase has degree one. In fact for $r>0$ consider the vector
$$
 (h(r)-1,\ h'(r)/r).
$$
It never vanishes by (5), and extends at the axis to $(a-1,b/2)$. Its argument therefore winds once on the parameter circle at every radius. Lift the argument continuously to the rectangle consisting of a single parameter turn (ends not identified) times $[0,\infty)$. Its change between parameter endpoints at each radius is $2\pi$.

For increasing radius, every downward crossing is a clockwise passage through the downward ray, since the horizontal component has negative derivative there. These passages are infinite and transverse. Label the late ones by lifted argument $-\pi/2-2\pi j$. Every sufficiently large $j$ gives one such crossing for each parameter. Indeed the initial lifted angles are bounded and all crossings of this ray have the same orientation, so a level below all initial angles is reached exactly once. The local uniformity just proved is compatible with these labels since the integer of any continued transverse crossing is locally constant. At the parameter endpoint the crossing indexed by $j$ is the original one indexed by $j+1$. Thus $A$ is multiplied by eight on one turn, proving the degree statement. This ensures all phases occur, but not at a common prescribed flux.

## 7. Independent constant check and a validated enclosure

The proofs of escape and phase do not need a computed value of $\kappa$. We give a separate reproducible enclosure because the coefficient in (4) depends on the normalization. In [1, Eqs. (4.39)–(4.41) and Appendix B], $T^3 T'''=12\chi$ with incoming slope $-1$ and outgoing quadratic coefficient one. With $T(X)=12\chi Y(X/(12\chi))$ this means
$$
 \chi=\kappa/24.
$$
The free translation can remove the outgoing linear term, since (18) and quadratic growth give an integrable third derivative with two integrable moments on the right. The cited preprint uses the numerical approximation $0.051$. For these limiting equations our enclosure is
$$
 \begin{aligned}
 1.20984779177770027&<\kappa<1.20984779177770028,\\
 0.05041032465740417&<\chi<0.05041032465740419.
 \end{aligned}
 \tag{22}
$$

**Incoming tail.** Write $s=1/y$ and $A=\sum_{j=0}^\infty a_js^j$ for $v^2$ on (17), now in variable $s$. Then
$$
 (s^2 A_s)'=-2s/\sqrt A,\quad A(0)=1,\qquad
 z=-s^2 A_s/2 .
$$
With $A^{-1/2}=\sum b_j s^j$, $a_0=b_0=1$,
$$
 a_j=-\frac{2b_{j-1}}{j(j+1)},\qquad
 b_j=-\frac1{2j}\sum_{i=1}^j(2j-i)a_i b_{j-i}.
$$
The second formula follows from $2A(A^{-1/2})'+A'A^{-1/2}=0$. Thus $a_j\le0$ for positive indices and $b_j\ge0$.

At $s=1/4$ every partial sum of $1-A$ is at most $1/2$: if true through degree $j-1$, the corresponding partial sum of $A^{-1/2}$ is at most $\sqrt2$ by the positive binomial expansion in $1-A$. Hence the sum of $1-A$ through degree $j$ is at most $\sqrt2/4$ by the first recursion. This proves convergence and the differential identity inside the disk. Agreement with the incoming solution follows by (17) and uniqueness at infinity, then ordinary continuation. At $s=1/8$ bound the tails of $A$ and $sA_s$ beyond degree $n=170$ by $2^{-n}$ and $(n+1)2^{-n}$ respectively.

**Integration.** The script **neck.py** starts at $y=8$ and encloses the normalized state $y,v,z$ of (18) using Arb at 240 bits. On a step of length $\delta$ try a tube $I$ for the height containing the start plus symmetric error of half its upper bound. Use a symmetric time interval $T$ containing $[0,\delta]$. Enclose curvature and slope, respectively, in
$$
 Z=z_{\rm start}+T/(\inf I)^3,\qquad V=v_{\rm start}+T Z
$$
and check $I>0$ and $y_{\rm start}+TV$ strictly inside $I$. This first-exit check justifies the tube on the entire step. An initial implementation using a wide ball for the cubed denominator was inconclusive; only the lower endpoint is needed for this derivative bound.

Use Taylor degrees 0 to 21 at the starting state. For degree 22 use the coefficient computed over the tube as an enclosure of the pointwise remainder coefficient. The coefficients of the height are generated from $Y'''=(1/Y)^3$ by reciprocal series and convolution, then differentiated for slope and curvature through the required orders. After 512 steps of length $1/32$ and ten batches of 128 steps doubling that length successively, the residual is bounded using
$$
 z\le\kappa\le z+\int_0^\infty(y+vt)^{-3}\,dt
 =z+\frac{1}{2vy^2}
$$
at positive outgoing slope and curvature. The code checks (22), two excluded point values and rejection of a deliberately oversized step. This verifies only the constant for (18), not the asymptotic passage in (14) or the proposed injectivity.

## 8. Numerical and symbolic cross-checks

The algebra check in **identities.py** re-derives the dissipation in (5) by the chain rule and tests the rescalings of the flux, neck curvature, radius and source.

**audit.py** starts on the incoming branch using log height from a finite cutoff, slope $-1$ and rescaled curvature $y^2 z=1/2$ there. It integrates the two height equations down to four, then the third-order ODE forward directly. For incoming cutoffs $10^{12},10^{16}$ at relative tolerances $2\cdot10^{-11},8\cdot10^{-14}$, respectively, it gives $1.209847791769$ and $1.209847791778$ for the outgoing curvature after 2048 time units. This numerical comparison does not certify the initial truncation.

**passage.py** follows the full radial equations up to $h=1$ on the descending side. It then uses log height down to $y=8$, (14) through the turn, and log height again up to $h=1$. Here $S$ and $f$ are the actual computed entry slope magnitude and flux. In the table $P_+=W(r_+)H/S^2$, the rescaled outgoing curvature variable. The axis trials use $a=2$ and the stated $b$, initialized by the regular expansion at $10^{-6}$. The annular trials start at radius one with $h=2,h'=1,W=b,F=3$.

| $b$ | axis $f$ | axis $P_+$ | annular $f$ | annular $P_+$ |
|---:|---:|---:|---:|---:|
|8|4.40527|0.73445|8.08385|0.94577|
|32|1.81646|0.60063|5.22623|0.90109|
|128|0.62809|0.56613|3.85209|1.02789|
|512|0.20036|0.54866|3.32178|1.13286|

Changing the tolerance from $10^{-10}$ to $10^{-12}$ changed the monitored outputs by less than $4\cdot10^{-9}$ relatively. The first-neck tests from the axis deliberately vary the initial condition. They illustrate why small **absolute** flux production is not enough when the incoming flux also shrinks. In the last axis trial the neck adds about $0.2875$ to $0.2004$. These are not late crossings on a single solution. The fixed lower flux bound used in (10) holds in the annular test and eventually along each nonflat solution. Neither these tests nor finite-radius shooting distinguishes profiles with exactly equal infinite data.

## 9. Relation to the literature

1. R. Brandão and O. Schnitzer, [Leidenfrost levitation of a spherical particle above a liquid bath: Evolution of the vapour-film morphology with particle size](https://doi.org/10.1017/S095679252200002X), European J. Appl. Math. 33, 1117–1169. Equation references are to [arXiv:2105.06433v3](https://arxiv.org/abs/2105.06433v3), especially pp. 42–43, Section V D, (4.39)–(4.41) and Appendices B and D. Their formal matching gives the chain structure, constant-flux neck and an eighth-root recurrence when progressing inward. They discuss the need for a further matching condition. They do not formulate the injectivity question in (3).
2. C. M. Cuesta and J. J. L. Velázquez, [Analysis of Oscillations in a Drainage Equation](https://doi.org/10.1137/110842831), SIAM J. Math. Anal. 44 (2012), 1588–1616. See the [preprint](https://arxiv.org/abs/1107.5917), Theorem 6 and Appendix 2, Theorem 15, for large oscillations and the related limiting neck. Their planar equation $(\Phi'''+1)\Phi^3=1$ does not have the radial terms or accumulating source in (1). See also their [2014 study of thin-film accumulation](https://doi.org/10.1137/120898930).
3. S. J. S. Morris, [The Nusselt number of a hot sphere levitated by a volatile pool](https://doi.org/10.1017/jfm.2024.788), J. Fluid Mech. 998 (2024). Its small-sphere calculation neglects gravity except in the weight; here the spatially varying gravity term in (1) is essential.

The missing outer matching procedure and the selection of data by a particular levitation experiment are separate issues. The phase in (3) is a proposed asymptotic datum for the central model, not an imposed condition from [1].
