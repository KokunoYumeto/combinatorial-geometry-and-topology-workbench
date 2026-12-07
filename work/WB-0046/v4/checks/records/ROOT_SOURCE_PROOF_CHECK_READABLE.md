# Root complete source-proof pass — readable editorial restatement

Edited for readability by **/root/paper88_fresh_finite_cap (GPT-6 Astra Pro, ChatGPT Work)** from **ROOT_SOURCE_PROOF_CHECK.md**, whose original SHA256 is **aebd1703f3e1b54d66eb8a924ab14cbe0f85be8c4f1dc539a3e4d903f32b7fc9**.

Editorial preparation time: **2026-12-07 09:47:36 UTC**. This restatement repairs spacing and mathematical typography. It preserves the root's recorded readings, exact maps, caveats, scope, and proof conclusions. Statements about accepted proofs and remaining gates retain the status recorded in the original report; this editorial work does not assert new root readings or update those historical statuses. The original report remains unchanged.

## Root provenance

Model: GPT-6 Astra Pro (OpenAI), ChatGPT Work; exact effort selector unexposed.

The root read every original source line in contiguous displayed blocks **1–380, 381–641, 642–981, 982–1224, and 1225–1423** during the current audit, before checkpoint 13. The original source SHA256 is **1040da32f18a808ecf5101d212f8b530d6530137513028b92e68dfba03859f8f**.

Newline-based coordinates, rather than formfeed-sensitive splitting into lines, bind those ranges. The earlier summary did not substitute for this actual source reading. The report below records the analytical checks already made; no primary citation is certified merely from its bibliography entry.

## Global finite-data proof

The projective charts on the core extend across each flat cylinder by a power with exponent $\pm i\ell/(2\pi)$. Their deck action is the same hyperbolic dilation, so the connection extends with coefficient
\[
A=\frac{1+(\ell/(2\pi))^2}{2}
\]
at a positive end. The logarithmic cusp chart gives $A=1/2$. The Schwarzian chain rule gives
\[
P=\mathcal S(h)+A(h'/h)^2
\]
for the derivative-one germ. The difference of projective connections is a global section of $K^2(2D)$, of degree $2\kappa$.

Equal $N$-jets lose exactly two orders: the Schwarzian and squared logarithmic derivative differ by $O(z^{N-2})$. At equal $A$, this forces a twisted zero of order $N$, and hence equality at $N=2\kappa+1$. At unequal $A$, rescale by
\[
Q=\frac{P_2-P_1}{A_2-A_1}.
\]
Locally,
\[
q=(h'/h)^2+O(z^{N-2}).
\]
The expression
\[
R=\left(q^2P_1-\frac12qq''+\frac58(q')^2
-(A_1-\tfrac12)q^3\right)(dz)^6
\]
is globally in $K^6(6D)$. Its comparison with the exact logarithmic local model is $O(z^{N-6})$, hence it has twisted zero order $N$. Degree $6\kappa$ forces $R=0$ at $N=6\kappa+1$.

For a nonzero quadratic differential, the forced coefficient of $P$ at a zero or pole of order $m$ is
\[
-\frac{m(m+4)}8.
\]
At an unmarked zero, this contradicts regularity. At a mark with $m\geq-1$, it contradicts $A_i\geq1/2$, including the simple-pole value $3/8$ and the cusp value $1/2$. Identical vanishing would require precisely double poles at all marks and no other zeros; the divisor degree then implies $\kappa=0$. This proves the contradiction without assuming nonzero lengths at the other ends.

The finite linear equations use a reference cuspidal connection and a basis of $H^0(X,K^2(2D))$, with an additional unknown $A$. Known jet coefficients through degree $N-3$ give all required linear equations. Compare any complex solution with the actual canonical one: the same quadratic/sextic argument proves uniqueness, including uniqueness outside the real canonical family. Every remaining double-pole coefficient is then determined linearly and yields
\[
\ell_i=2\pi\sqrt{2A_i-1}.
\]

Equality of Schwarzians gives Möbius-related local developments and conjugate holonomy. Equal lengths and Mondello's uniqueness give the marked core/cap equality on the fixed $X$. The completed automorphism isotopic to the identity is the identity: three fixed points suffice on $\mathbb P^1$; a fixed point kills a torus translation with trivial homology action; and a disk automorphism centralizing two noncommuting surface deck transformations is the identity in genus at least two.

## Consequences and coefficient computations

The unstable two-point example is explicitly a projective fixture; it does not assert the existence of an unstable hyperbolic core. Unit-disk coordinates on the same full cap differ by rotation, which the derivative normalization cancels. Changing another positive end to a cusp therefore changes every retained positive full cap.

For a torus, the lifted $P$ is lattice-periodic. A round cap would force
\[
P=\frac{A}{(z-z_0)^2}
\]
on an open set and hence globally on $\mathbb C$, contradicting any nonzero period. This proves the stated Bergman-ball assertion through the actual flat coordinate.

On $\mathbb P^1\setminus\{0,1,\infty\}$,
\[
P=\frac{A_0}{z^2}+\frac{A_1}{(z-1)^2}
+\frac{A_\infty-A_0-A_1}{z(z-1)}.
\]
The difference of any two candidates with those double-pole coefficients has at most three simple poles and lies in a line bundle of negative degree, so this is the actual unique connection. Expanding
\[
w=\mu z(1+bz+cz^2+\cdots)
\]
gives simple-pole coefficient $2A_0b$ and constant term
\[
(4A_0+6)c-(A_0+6)b^2.
\]
The stated formulas for $b,c$ and the inverse germ follow coefficient by coefficient, with nonzero denominators. The actual length triples $(2\pi,2\pi,2\pi)$ and $(2\pi,4\pi,2\pi)$ give $b=1/2$ and $b=5/4$.

Concentric restriction scales a uniformizer by $1/\rho$ and cannot change its derivative-one germ, proving that counterexample with an exact map. The original finite-jet program checks these identities from Frobenius-generated inputs, with wrong-coefficient and low-order controls; the complete divisor proof supplies the general assertion.

## One-cut normalization, branch, and range

Koebe's quarter theorem applied to the normalized embedded cap omitting $1$ gives radius at most $4$ and tensor modulus at most $16$, because $dz$ sends the unit-cap tangent to $r$ times the marked tangent. Cotangent transport has the reciprocal factor. The exact canonical radius is strictly smaller than $4$ by its subsequently proved range.

The connection with one cap and two cusps has coefficients
\[
\left(\frac{1+\lambda^2}{2},\frac12,\frac12\right).
\]
Substitution into $y''+\tfrac12Py=0$ gives
\[
z^{(1\pm i\lambda)/2}(1-z)^{1/2}F(a,a;2a;z).
\]
Its conjugate solutions have nonzero constant Wronskian, so the phase on the positive real interval is strictly increasing. The zero-balanced connection coefficient
\[
g=\frac{\Gamma(1+i\lambda)}
{\Gamma((1+i\lambda)/2)^2}
\]
has a lifted logarithm fixed jointly from $\lambda=0$. Uniform cusp asymptotics on compact parameter intervals and positivity at $\lambda=0$ eliminate an unnoticed integer multiple of $2\pi$.

The actual reflection seam is the cusp-adjacent perpendicular from the boundary axis. In the normalized development, its angle traverses a prescribed half-circle segment, selecting the first axis crossing and the cap coordinate with unit seam and foot equal to $1$. The local derivative gives
\[
\log r=\frac{2A-\pi/2}{\lambda}.
\]
Pullback of the upper-half-plane metric gives
\[
\frac{\lambda^2|d\rho|^2}
{|\rho|^2\sin^2(\lambda\log|\rho|)}.
\]
Its first geodesic, at radius $\exp(-\pi/(2\lambda))$, has circumference $2\pi\lambda$. These explicit maps fix the gamma formula's geometric normalization; merely matching a monodromy multiplier would leave logarithmic branches.

Gamma duplication gives
\[
A=\lambda\log2+\phi(\lambda/2).
\]
The digamma difference gives
\[
\phi'(\xi)=\int_0^\infty
\frac{\cos(\xi t)}{e^{t/2}+1}\,dt.
\]
With
\[
f''(t)=\frac{e^{t/2}(e^{t/2}-1)}
{4(e^{t/2}+1)^3}>0,
\]
two integrations by parts yield
\[
\phi'(\xi)=\xi^{-2}\int_0^\infty
f''(t)\bigl(1-\cos(\xi t)\bigr)\,dt>0.
\]
The source's Stirling branch on the right half-plane gives $\lim\phi=\pi/4$; the clean independent proof also obtains it by a Riemann–Lebesgue decomposition. Pairing sine half-periods proves the alternative positivity remark.

Then $0<\phi<\pi/4$ and
\[
\xi\phi'+\pi/4-\phi>0
\]
prove the exact radius derivative. Taylor expansion at zero gives the prefactor $16$ and exponent $-\pi^2/\ell$; the other endpoint is $4$. The tensor image, inverse, determinant $2r^3r'$, and degree one on the angle circle follow from the actual polar map. All original numerical checks were reproduced with the exact program, without promoting finite tolerances to an all-parameter proof.

## Natural complex structure and nonholomorphicity

Strict monotonicity and continuity of $h$ give a homeomorphism onto its open annulus. Under the assumed holomorphicity, the inverse is holomorphic because injective maps of Riemann surfaces have local degree one. Conjugate rotations and lift them from the identity to the actual normalized twist
\[
\tau\longmapsto\tau+\frac{s\ell}{2\pi}.
\]
Wolpert's arclength form gives
\[
\iota_V\omega=-d\left(\frac{\ell^2}{4\pi}\right);
\]
the flow preserves $\omega$. Holomorphicity would also preserve $J$ and hence the Weil–Petersson metric. The cited isometry theorem on $S_{0,4}$ makes that group countable, contradicting the uncountable distinct real shifts upstairs.

The target's exact Wolpert and Brock–Margalit editions and locators are separately checked against primary sources. The completed independent torus-cover proof reaches the same result without importing that isometry classification. The full quantifier over continuous $h$ uses no derivative of $h$. Any algebraic étale realization respecting the specified complex structures would analytify to the same holomorphic map by the complex implicit-function theorem, so the obstruction is proved through the actual functor.

## Strict support, external caps, and the discovered error

The known K1 repair is essential: pole coefficients alone do not characterize a unique general Jenkins–Strebel differential. The permitted extremal result specifies exactly the positive-weight punctured-disk characteristic domains, whose complement is the critical graph.

Positive-weight subfamilies from $Q_{a+b}$ are competitors for each weight. Equality forces a maximum for each and hence identical full positive-weight disks. Their pointed coordinates differ only by rotation, so $-a(dw/w)^2$ gives the exact local proportionality; analytic continuation then gives it globally. Every double-pole coefficient is compared, including zero weights, where $Q_a$ has at most a simple pole. The positive-support maximum equals $H$ defined with all disks, by shrinking and inserting zero-weight disks. The support function of $K$ equals $H$ by translating admissible radius vectors down by $\varepsilon\mathbf1$. The coordinate-product claim is then refuted using actual projection and concatenation maps and disjoint weights.

The external full-cap proposition's cut/cap and remove/sew functors pass. Equal boundary lengths make the toric phase an arclength isometry. The signed Fermi metric is even in the normal coordinate and joins smoothly with curvature $-1$; the remaining cusps are complete and external boundaries are retained. Doubling proves that compatible conformal component maps preserve the core metric. Restrictions, extensions by arclength translation along the entire cylinder, and quotient gluing are inverse on objects and Hom sets.

The following paragraph's unqualified denial of numerical reconstruction is false. Toric Theorem A gives the exact inverse $s(y,0)$ from the complete normalization/tensor/external-radius tuple. Its natural frame maps and canonical-core uniqueness recover every full cap and pairing, including all morphisms.

The replacement and its exact counter-projection were checked separately before insertion. The same missed claim in earlier closed paper 5 received a supplementary correction with preserved closure history. The complete proof and literal record are **ROOT_EXTERNAL_CAP_CORRECTION_PRECHECK.md** and **EXTERNAL_CAP_RECONSTRUCTION_PROPOSAL.json**. The subsequent scope paragraphs, original source lines **1324–1350**, were checked again: they already acknowledge recovery from all radii and do not use the false denial. The remaining isotopy claim retains its actual counterexample and does not identify unequal tensors.

## Source-reading and gate limits

Every source proof environment and all **63 numbered units** have an individual inventory or route below. The abstract, overview, unnumbered arguments, scope, provenance, all citation uses, and bibliography were read.

Known K1 and new M1 are outside numbered-statement changes; all numbered target statements remain unchanged. C1 corrects the actual published Fırat page range, and C2 fixes the explicitly cited version-1 URL. The Hua attribution is verified and retained.

The root has fully read and accepted the complete independent B/C/addition proofs and the qualified finite-jet proof. A fresh, strict statement-only A proof remains a separate gate until its written freeze is read. All primary-citation, history, and novelty checks, and the final whole-paper referee and layout review, remain separately identified gates; they are not inferred from this analytical pass.

Original recorded UTC: **2026-12-07T09:26:52.398636+00:00**.

## Ordered per-unit checks

### A — Finite cap data

Original source **109–130**; original PDF **p. 4**.

The canonical formula is
\[
P=\mathcal S(h)+A(h'/h)^2,\qquad
A=\frac{1+(\ell/(2\pi))^2}{2}.
\]
Equal $N$-jets give $O(z^{N-2})$; equal $A$ yields a zero of order $N>2\kappa$ in $K^2(2D)$. Unequal $A$ gives a nonzero quadratic differential $q$ and the sextic expression
\[
q^2P-\frac12qq''+\frac58(q')^2-cq^3,
\]
whose twisted zero order $N>6\kappa$ forces it to vanish. The stable local divisor obstruction forbids this.

The finite equations through $z^{N-3}$ have a unique solution among all complex unknowns, compared with one actual canonical $P$. Recover every
\[
\ell_i=2\pi\sqrt{2A_i-1},
\]
including cusps. Mondello's uniqueness and identity of the completed marked automorphism give all cores and caps. Full root proof below; the complete qualified independent proof is accepted; the fresh clean A gate is active.

### (1.1) — eq-cap-radius-definition

Original source **154–156**; original PDF **p. 5**.

The cap normalization sends the center and labelled cusps to $0,1,\infty$. The value $r=|dz/dw|$ at zero is the conformal radius in the chosen tangent frame.

### (1.2) — eq-cap-tensor-definition

Original source **162–166**; original PDF **p. 5**.

The actual derivative pushforward sends the unit-cap tangent tensor to $r(\ell)^2e^{i\theta}$. The circle pairing fixes the sign convention.

### (1.3) — eq-cap-gamma-phase

Original source **175–179**; original PDF **p. 5**.

The analytic $\log\Gamma$ on the right half-plane, real on the positive axis, defines the real lifted difference $\phi$, with $\phi(0)=0$.

### B — Exact radius and exact tensor image

Original source **182–208**; original PDF **p. 5**.

Derive the three-pole Schwarzian and hypergeometric pair from the actual collar; the Wronskian excludes real zeros. Joint phase continuation from $\lambda=0$ fixes the gamma logarithm, and the actual adjacent seam fixes the remaining lifted angle. Duplication gives
\[
r=4\exp\left(\frac{\phi-\pi/4}{\xi}\right).
\]
The positive second-derivative-kernel integral proves monotonicity of $\phi$ and $r$; the endpoints give $(0,4)$. The tangent pushforward gives
\[
q=r^2e^{i\theta},
\]
the inverse uses $r^{-1}(\sqrt{|q|})$, the Jacobian is $2r^3r'$, and the winding number is one. The clean completed independent proof is accepted; the original phase program passed.

### (1.4) — eq-cap-main-radius

Original source **184–187**; original PDF **p. 5**.

Gamma duplication and the geometrically fixed cusp phase give
\[
r=4\exp\left(\frac{\phi(\xi)-\pi/4}{\xi}\right),
\qquad \xi=\frac{\ell}{4\pi}.
\]

### (1.5) — eq-cap-main-endpoints

Original source **190–195**; original PDF **p. 5**.

The small-$\xi$ Taylor expansion
\[
\phi(\xi)=2\log2\,\xi+O(\xi^3)
\]
yields $\log16-\pi^2/\ell+O(\ell^2)$ for the logarithmic radius. Boundedness of $\phi$ gives $r\to4$ as $\ell$ becomes large.

### (1.6) — eq-cap-main-map

Original source **197–199**; original PDF **p. 6**.

The explicit tensor map has image $0<|q|<16$, with inverse
\[
\ell=r^{-1}(\sqrt{|q|}),\qquad
\theta=\arg q\pmod{2\pi}.
\]
The endpoints are excluded.

### (1.7) — eq-cap-complex-domain

Original source **217–219**; original PDF **p. 6**.

The Teichmüller quotient by the cyclic group generated by the selected Dehn twist is the natural complex cylinder used by Theorem C.

### (1.8) — eq-cap-twist-period

Original source **221–224**; original PDF **p. 6**.

The Fenchel–Nielsen arclength twist $\tau$ changes by $\ell$ under one full twist. The coordinate $\theta=2\pi\tau/\ell$ has period $2\pi$.

### C — Failure of holomorphicity

Original source **228–237**; original PDF **p. 6**.

For continuous strictly monotone $h$, the assumed holomorphic injective radial map has a holomorphic inverse. Conjugate rotations and lift them to
\[
\tau\longmapsto\tau+\frac{s\ell}{2\pi}.
\]
Wolpert's formula makes the flow Hamiltonian with Hamiltonian $\ell^2/(4\pi)$. Holomorphicity together with preservation of the symplectic form makes it a Weil–Petersson isometry, contradicting countability of the actual cited $S_{0,4}$ isometry group. All times give distinct upstairs maps.

The independent complete proof instead derives an impossible length law from the torus cover, pure mapping-class transformations, and the explicit annulus bound. Analytification of an étale map is holomorphic through the complex implicit-function theorem; this is the exact comparison used.

### 3.1 — Projective connection

Original source **319–332**; original PDF **p. 8**.

The Schwarzian is invariant under postcomposition by Möbius maps, and its chain rule supplies the projective-connection law. Analytic continuation gives a developing map and holonomy. Differences cancel the Schwarzian term and are quadratic differentials.

### 3.2 — Local model at a capped end

Original source **334–356**; original PDF **p. 8**.

On the core collar, develop the boundary axis as $i\exp\zeta$, with arclength deck transformation $\zeta\mapsto\zeta+\ell$. The cap coordinate
\[
w=\exp(2\pi i\zeta/\ell)
\]
gives a power with exponent $-i\ell/(2\pi)$. Its Schwarzian is
\[
\frac{1+(\ell/(2\pi))^2}{2w^2}.
\]
At a cusp, use $\log w$ and coefficient $1/2$. Composition with pointed cap coordinates gives the entire connection and intrinsic double-pole coefficient. Holonomy remains that of the core and its funnel completion.

### (3.1) — eq-cap-power

Original source **340–344**; original PDF **p. 8**.

The cylinder arclength exponent gives the developing power $w^{-i\ell/(2\pi)}$. The opposite sign changes no Schwarzian coefficient.

### (3.2) — eq-cap-residue

Original source **348–350**; original PDF **p. 9**.

At every end, the intrinsic double-pole coefficient is
\[
A_i=\frac{1+(\ell_i/(2\pi))^2}{2}.
\]
Cusp length zero gives $1/2$.

### (3.3) — eq-cap-connection

Original source **352–354**; original PDF **p. 9**.

The Schwarzian chain rule gives
\[
P=\mathcal S(w)+A_i(w'/w)^2
\]
in every local coordinate, including the complete lower Laurent coefficients.

### 4.1 — A sextic differential from a projective connection

Original source **399–414**; original PDF **p. 9**.

Choose $u$ with $u'=\sqrt q$ away from zeros. Its ambiguity is $\pm u+b$, so
\[
\mathcal S(u)=\frac{q''}{2q}-\frac58(q'/q)^2
\]
is a projective connection. Multiplying the quadratic difference by $Q^2$ yields a genuine sixth differential. The displayed polynomial extends over zeros and has pole order at most six at every mark, hence lies in $K^6(6D)$. The original exact program checks covariance under $z=t+t^2$ and rejects the coefficient $3/8$.

### (4.1) — eq-cap-sextic-connection

Original source **411–413**; original PDF **p. 9**.

The natural coordinate $u$ with $u'=\sqrt q$ gives
\[
\mathcal S(u)=\frac{q''}{2q}-\frac58(q'/q)^2.
\]
Subtracting $cQ$ gives the exact projective relation used for the sextic.

### 4.2 — The stable divisor obstruction

Original source **432–437**; original PDF **p. 10**.

An unmarked zero of $q$ of order $m>0$ forces a double-pole coefficient
\[
-\frac{m(m+4)}8
\]
for $P$, contrary to regularity. At a marked point, orders $m\geq-1$ force the same coefficient: it equals $3/8$ for $m=-1$, zero for $m=0$, and a negative value for $m>0$, contrary to the actual $A_i\geq1/2$.

Identical sextic vanishing therefore forces double poles at every mark and no other zero, implying $4g-4=-2n$, contrary to $\kappa>0$. All cusp and complex-scalar cases are included.

### (4.2) — eq-cap-jet-model

Original source **463–466**; original PDF **p. 10**.

The normalized derivative-one cap germ $h$ removes arbitrary scalar coordinate rotation, while the logarithmic derivative and Schwarzian stay invariant.

### (4.3) — eq-cap-jet-orders

Original source **470–473**; original PDF **p. 10**.

The relation $h_2-h_1=O(z^{N+1})$ gives both the Schwarzian difference and the squared-logarithmic-derivative difference as $O(z^{N-2})$. No hidden extra coefficient is required.

### (4.4) — eq-cap-linear-recovery

Original source **518–520**; original PDF **p. 11**.

With a fixed reference connection $P_0$ and a basis of $H^0(X,K^2(2D))$, matching Laurent coefficients through degree $N-3$ is a finite linear system in its basis coefficients and distinguished $A$. The actual canonical solution and divisor obstruction prove a unique complex solution.

### 4.3 — The unstable projective model

Original source **533–542**; original PDF **p. 11**.

On $\mathbb P^1$ with two marks, $h=z$ and $\mathcal P=A(dz)^2/z^2$ satisfy the local identity for every $A$. The differential $Q=(dz)^2/z^2$ has no twisted zeros, and $\kappa=0$. This is the explicitly excluded projective model; it does not assert an unstable hyperbolic core.

### 4.4 — Rigidity of the scalar coordinate germ

Original source **544–550**; original PDF **p. 11**.

The normalized germ is unchanged by nonzero scalar multiplication of the pointed coordinate. Equal germs give equal finite jets, so Theorem A recovers the length vector and projective connection. The argument uses the actual same ambient coordinate at the marked point.

### 4.5 — Rigidity of one full cap

Original source **560–574**; original PDF **p. 11**.

Equal pointed embedded disks have unit coordinates related by a unit rotation. Dividing each coordinate by its derivative removes that rotation, giving equal normalized germs and Theorem A. This reproduces the older full-cap theorem with its precise equality of domains.

### 4.6 — Forgetting a positive end

Original source **579–585**; original PDF **p. 11**.

Change one positive boundary length to zero while retaining the fixed compact marked surface. Equality of any retained positive full cap would force equality of every length by Corollary 4.5, contradicting the changed coefficient. The conclusion concerns full embedded domains; no isolated-radius conclusion is substituted.

### 4.7 — Bergman disks on a compact torus

Original source **606–613**; original PDF **p. 12**.

On $\mathbb C/\Lambda$, the pullback canonical $P$ is $\Lambda$-periodic. A round cap of radius below the injectivity radius has an affine pointed coordinate, forcing
\[
P=\frac{A}{(z-z_0)^2}
\]
locally, with $A>1/2$. The meromorphic identity theorem on $\mathbb C$ makes that formula global; it cannot be invariant under a nonzero lattice translation. The flat Bergman metric balls below the injectivity radius are exactly those round disks.

### (5.1) — eq-cap-three-connection

Original source **650–653**; original PDF **p. 12**.

The rational three-pole connection
\[
P=\frac{A_0}{z^2}+\frac{A_1}{(z-1)^2}
+\frac{A_\infty-A_0-A_1}{z(z-1)}
\]
has all specified double-pole coefficients. Inversion $z\mapsto1/z$ has zero Schwarzian.

### 5.1 — The first two normalized cap coefficients

Original source **671–688**; original PDF **p. 13**.

For the unique three-pole $P$, expand
\[
w=\mu z(1+bz+cz^2+\cdots).
\]
The coefficients are
\[
\frac{A_0}{z^2}+\frac{2A_0b}{z}
+(4A_0+6)c-(A_0+6)b^2.
\]
Compare the rational connection coefficients to solve
\[
b=\frac{A_0+A_1-A_\infty}{2A_0},
\qquad
c=\frac{A_0+2A_1-A_\infty+(A_0+6)b^2}{4A_0+6}.
\]
The denominators are positive for $A_0>1/2$. Rotation of $\mu$ cancels. Inversion gives
\[
z=rw-br^2w^2+(2b^2-c)r^3w^3.
\]

### (5.2) — eq-cap-b

Original source **679–684**; original PDF **p. 13**.

Simple-pole coefficient matching gives
\[
b=\frac{A_0+A_1-A_\infty}{2A_0}.
\]
Since $A_0>1/2$, the denominator does not vanish.

### (5.3) — eq-cap-c

Original source **679–684**; original PDF **p. 13**.

Constant-term matching gives
\[
c=\frac{A_0+2A_1-A_\infty+(A_0+6)b^2}{4A_0+6}.
\]
Positivity of $A_0$ excludes a zero denominator.

### 5.2 — A fixed circumference with a changing cap

Original source **718–731**; original PDF **p. 13**.

The length triples $(2\pi,2\pi,2\pi)$ and $(2\pi,4\pi,2\pi)$ give coefficient vectors
\[
A=(1,1,1),\qquad A=(1,5/2,1),
\]
hence $b=1/2$ and $b=5/4$, while the first circumference stays $2\pi$. These are actual canonical caps by Mondello, with coefficients derived from their unique rational connection.

### 5.3 — No fixed concentric-disk model

Original source **733–739**; original PDF **p. 13**.

Pointed concentric subdisks of a fixed disk have uniformizers $u/\rho$. Normalizing the derivative cancels $\rho$, so their coefficient $b$ is constant. The preceding two actual length triples have different $b$, refuting the proposed fixed-concentric family by the explicit uniformizer maps.

### 6.1 — Cap derivative

Original source **764–771**; original PDF **p. 14**.

The cap map $z(w)$ has derivative $a$ at zero; its phase-normalized radius is $|a|$. Pushing the unit tangent forward multiplies it by $a$, so the sewn tangent tensor coefficient is
\[
e^{i\theta}a_+a_-.
\]
This fixes the tangent normalization, and its relation to the dual cotangent normalization, through the exact derivative map.

### 6.2 — Koebe's obstruction in tangent normalization

Original source **773–777**; original PDF **p. 14**.

Normalize the univalent cap as $h/h'(0)$. Omission of the other marked point $1$ gives the omitted value $1/h'(0)$; Koebe's quarter inclusion implies $|h'(0)|\leq4$. The tangent tensor product has modulus at most $16$, so $q=17$ is excluded.

The inverse tensor $p=1/q$ obeys $|p|\geq1/16$ at this general bound, with strictness only when independently established. The exact canonical Theorem B gives the strict inequality $|q|<16$.

### (7.1) — eq-cap-lambda

Original source **802–804**; original PDF **p. 15**.

The parameters are
\[
\lambda=\frac{\ell}{2\pi},\qquad
\xi=\frac{\lambda}{2}=\frac{\ell}{4\pi}.
\]
The circumference in the unit coordinate $w$ is $2\pi\lambda$, fixing all special-function arguments.

### 7.1 — Known three-end uniformization

Original source **808–829**; original PDF **p. 15**.

The meromorphic connection with three specified double-pole coefficients is unique: the difference has at most simple poles on the three-pointed $\mathbb P^1$, in a line bundle of degree $-1$.

The displayed hypergeometric solutions satisfy $y''+\tfrac12Py=0$ by direct substitution, with exponents $(1\pm i\lambda)/2$ at zero and repeated cusp exponents. Their ratio develops the projective structure. Fırat's original credit and normalizations are source-checked; the root independently verifies the equation.

### (7.2) — eq-cap-projective

Original source **810–814**; original PDF **p. 15**.

The three-pole connection with coefficients
\[
\frac{1+\lambda^2}{2},\qquad \frac12,\qquad \frac12
\]
uniquely determines the ODE used for one cap and two cusps.

### (7.3) — eq-cap-solutions

Original source **816–821**; original PDF **p. 15**.

Substitution of
\[
z^a(1-z)^{1/2}F(a,a;2a;z),
\qquad a=\frac{1\pm i\lambda}{2},
\]
cancels the double poles and gives Gauss's equation. The Wronskian $i\lambda$ proves independence.

### (7.4) — eq-cap-developing

Original source **823–827**; original PDF **p. 15**.

The ratio of independent ODE solutions has Schwarzian $P$ and the appropriate peripheral multiplier. A constant Möbius normalization relates it to the actual core development.

### (7.5) — eq-cap-cusp-phase

Original source **840–846**; original PDF **p. 15**.

Use
\[
g_\lambda=
\frac{\Gamma(1+i\lambda)}
{\Gamma((1+i\lambda)/2)^2}.
\]
Define $A$ by the analytic logarithm continued from $\lambda=0$, retaining the unwrapped phase.

### 7.2 — Lifted phase along the seam

Original source **849–859**; original PDF **p. 15**.

The real-interval solutions are conjugate, and their constant Wronskian is $i\lambda$ in the stated sign order. A zero of one would force both to vanish, contradicting the Wronskian. Thus the lifted argument has derivative
\[
\frac{\lambda}{|y_+|^2}>0.
\]
Uniform zero-balanced connection asymptotics on compact $\lambda$ ranges and positivity at $\lambda=0$ fix the continuous gamma phase without a hidden integer multiple of $2\pi$.

### (7.6) — eq-cap-phase-derivative

Original source **853–857**; original PDF **p. 15**.

For conjugate solutions, the constant Wronskian gives
\[
\Theta'=\frac{\lambda}{|y_+|^2}>0
\]
on $0<x<1$, with nonvanishing denominator.

### (7.7) — eq-cap-cusp-limit

Original source **873–876**; original PDF **p. 16**.

The zero-balanced hypergeometric connection and joint phase continuation give the cusp limit $\Theta=2A$ exactly, including its lifted value rather than only its value modulo $2\pi$.

### 7.3 — The unit-circle seam

Original source **890–903**; original PDF **p. 16**.

Reflection fixes both cusps and the capped center, hence is conjugation in the normalized coordinate $z$. The cusp-adjacent real segment develops to the unit circle in the appropriate half-plane; its first perpendicular intersection with the peripheral axis is the actual boundary.

The chosen power of $D$ therefore has $|w|=1$ on that boundary, foot $w=1$, and positive oriented arclength. Its derivative recovers $r$ with phase $A$ and the $\pi/2$ term, without selecting a later logarithmic lift.

### (7.8) — eq-cap-w-coordinate

Original source **894–897**; original PDF **p. 16**.

The displayed exponential power of $\log D$ subtracts $2A-\pi/2$. Its exponent changes by $2\pi i$ under monodromy, so it is single-valued, has unit seam, and has the selected foot equal to $1$.

### (7.9) — eq-cap-phase-radius

Original source **900–902**; original PDF **p. 16**.

The local derivative of that pointed unit coordinate is
\[
\exp\left(-\frac{2A-\pi/2}{\lambda}\right).
\]
Its reciprocal is the requested conformal radius.

### (7.10) — eq-cap-cylinder-metric

Original source **931–934**; original PDF **p. 17**.

With $U=e^{-2iA}D$ and $\rho=U^{1/(i\lambda)}$, the pullback metric is
\[
\frac{\lambda^2|d\rho|^2}
{|\rho|^2\sin^2(\lambda\log|\rho|)}.
\]
The first geodesic radius $e^{-\pi/(2\lambda)}$ has length $2\pi\lambda$.

### 7.4 — Fırat's formula in the two-cusp normalization

Original source **948–950**; original PDF **p. 17**.

Fırat's gamma quotient, specialized to two zero cusp parameters, has logarithm $-4iA(\lambda)$ in the compatible lift. Multiplying by $i/(2\lambda)$ and retaining $\exp(-\pi/(2\lambda))$ gives
\[
\log r=\frac{2A-\pi/2}{\lambda}.
\]
Gamma duplication gives the reduced quotient phase $\phi$ and $\xi=\lambda/2$, hence the identical requested formula. The published unit-disc mapping radius is transported by the exact $w/z$ derivative, not inferred from a similar name.

### 8.1 — Positive phase derivative

Original source **986–1000**; original PDF **p. 18**.

Subtract the digamma integrals on the right half-plane to obtain
\[
\phi'(\xi)=\int_0^\infty
\frac{\cos(\xi t)}{e^{t/2}+1}\,dt.
\]
Integrate twice by parts, using $f'(0)=-1/8$ and exponential endpoint decay, to get
\[
\xi^{-2}\int_0^\infty f''(t)(1-\cos(\xi t))\,dt.
\]
Since $f''(t)>0$ for $t>0$, this is strictly positive for every $\xi>0$. Stirling's formula with the specified right-half-plane logarithm gives limiting phase $\pi/4$.

### (8.1) — eq-cap-phase-integral

Original source **988–991**; original PDF **p. 18**.

The digamma-difference integral gives
\[
\phi'(\xi)=\int_0^\infty
\frac{\cos(\xi t)}{e^{t/2}+1}\,dt.
\]
The subtraction is absolutely convergent.

### (8.2) — eq-cap-positive-integral

Original source **993–997**; original PDF **p. 18**.

Two integrations by parts give the strictly positive density $f''(t)$ times $(1-\cos(\xi t))/\xi^2$. The endpoint terms account for the exact value $1/8$.

### (8.3) — eq-cap-stirling

Original source **1040–1044**; original PDF **p. 18**.

The analytic $\log\Gamma$ ratio on the right half-plane has asymptotic
\[
\frac12\log(i\xi)+O(1/\xi).
\]
Its phase is $\pi/4$ without a branch jump.

### 8.2 — A second positivity argument

Original source **1049–1064**; original PDF **p. 19**.

One integration by parts gives a positive sine-transform expression with a strictly decreasing positive $\operatorname{sech}^2$ weight. Pair consecutive half-periods: the weight difference is positive where the sine is positive. Absolute integrability justifies summation, giving the same strict sign for every positive frequency.

### 8.3 — The radius is a global increasing coordinate

Original source **1066–1069**; original PDF **p. 19**.

The facts $\phi(0)=0$, $\phi'>0$, and $\lim\phi=\pi/4$ give $0<\phi<\pi/4$. The logarithmic-radius derivative numerator
\[
\xi\phi'+\pi/4-\phi
\]
is strictly positive. The odd Taylor expansion
\[
\phi(\xi)=2\log2\,\xi+O(\xi^3)
\]
gives
\[
\log r=\log16-\frac{\pi^2}{\ell}+O(\ell^2).
\]
The other endpoint is $4$. The nonzero derivative and endpoints yield the global real-analytic inverse.

### (8.4) — eq-cap-radius-derivative

Original source **1076–1079**; original PDF **p. 19**.

Differentiating $\log r$ gives the positive numerator
$\xi\phi'+\pi/4-\phi$, divided by $\xi^2$. Also,
\[
\frac{d\xi}{d\ell}=\frac1{4\pi}>0.
\]

### (9.1) — eq-cap-inverse

Original source **1119–1122**; original PDF **p. 20**.

The global inverse is
\[
\ell=r^{-1}(\sqrt{|q|}),\qquad
\theta=\arg q\in\mathbb R/(2\pi\mathbb Z).
\]
The exact range gives existence, and strict monotonicity gives uniqueness.

### 10.1 — Known Weil–Petersson inputs

Original source **1156–1164**; original PDF **p. 20**.

The exact Wolpert arclength contraction
\[
\iota_{\partial_\tau}\omega=-d\ell
\]
is the needed convention; the primary source has been visually checked by separate workers.

The Brock–Margalit $S_{0,4}$ result makes the full Weil–Petersson isometry group an image of the countable extended mapping-class group, with the specified exceptional finite kernel. The actual manuscript uses only countability. The primary edition and locator check remains tied to the source-history report; it is not replaced by the independent alternative proof of C.

### (10.1) — eq-cap-wolpert

Original source **1159–1161**; original PDF **p. 20**.

Wolpert's unit-arclength duality
\[
\iota_{\partial_\tau}\omega=-d\ell
\]
supplies the exact contraction used in the normalized twist flow.

### (10.2) — eq-cap-lifted-flow

Original source **1182–1184**; original PDF **p. 21**.

Target rotations by angle $s$ lift uniquely from the identity to
\[
(\ell,\tau)\longmapsto
\left(\ell,\tau+\frac{s\ell}{2\pi}\right).
\]
This is the actual flow, including its length-dependent arclength shift.

### (10.3) — eq-cap-flow-hamiltonian

Original source **1197–1201**; original PDF **p. 21**.

For $V=(\ell/(2\pi))\partial_\tau$,
\[
\iota_V\omega
=-\frac{\ell}{2\pi}\,d\ell
=-d\left(\frac{\ell^2}{4\pi}\right).
\]
Hence the lifted flow is symplectic.

### 11.1 — Strict coupling of cap radii

Original source **1252–1260**; original PDF **p. 22**.

With $c=a+b$, restrict the unique positive-$c$ extremal disk system to each positive support. Equality of the two deficits forces the same positive-$a$ disk as $Q_a$. On that exact disk,
\[
Q_c=\frac{c_i}{a_i}Q_a
\]
through the formula $-a(dw/w)^2$. Global continuation and every double-pole coefficient give $b=ta$, $t>0$, also at zero weights. Homogeneity gives the converse.

The identity
\[
\sup_{y\in K}a\cdot y=H(a)
\]
follows by shrinking admissible logarithmic radii. Disjoint supports would be additive on any actual coordinate product, contradicting the proved strictness. Known K1 supplies the disk-only definition.

### 11.2 — The full-cap geodesic equivalence

Original source **1309–1311**; original PDF **p. 23**.

Cut actual geodesics and retain full cylinders and caps at paired and external flags; equal banks have toric arclength pairings. Conversely, remove full caps, sew equal boundaries, and use the even Fermi metric
\[
dr^2+\cosh^2(r)\,ds^2
\]
across signed $r$. Cusps and retained external boundaries give a complete finite-area metric.

Component conformal maps preserve the core metric by doubling; restrictions and unique cap extensions are inverse on Hom sets. The cases of an empty edge set, loops, and external flags pass. The false following numerical-insufficiency paragraph is separately refuted and corrected as M1; it is outside this proposition.
