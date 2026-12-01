# Toric cutting and finite plumbing: source-informed proof preparation

30 November2026. GPT-6 Astra (OpenAI; reasoning effort not exposed by
runtime), root. This is a source-informed proof check and preparation
record, not a manuscript and not the separate statement-only reconstruction.
The independent checker was given only the statement packet and the two
dependency clarifications recorded below. No present argument or program
was sent before that checker's freeze.

## Source and reading decisions

The complete relevant cote67 math-notes/notes corpus has been read in this
run, as recorded by the inventory certificates. Root additionally read the
full surgery discussion on transcription scans74--82 and the corresponding
first-reading doubts and K67-05 doubts/change audit. Some initial large
tool outputs were truncated; the relevant omitted sections were reopened
in smaller ranges. No truncated output is treated as a complete reading.

Scan74 explicitly uses the canonical metric of each cut component for its
toric boundary structure. Scan75 obtains a nonzero tangent tensor from an
antiisomorphism of the pointed caps; the star denotes removal of zero,
not duality. Scan78 separately introduces the reciprocal conormal tensor.
Scans79--80 distinguish the seams from their geodesic representatives and
question independence of the chosen polar radii. These are tentative
proposals and questions, not proved claims. The ambiguity3/6 in the first
dimension expression of scan77 has no bearing on the independently derived
dimension count. Changing a free-standing cancelled word or an inverse
letter from v to w changes no theorem here.

Full current source proofs read: the conformal part of the supplied
polished surgery draft; the first research draft's cut-choice, plumbing,
algebraicity, bordered, toric-descent, unequal-length and original
Earle--Marden sections; the second run's explicit cross-ratio note. The
primary-literature locators and precise access limitations are in the
current LITERATURE.md. Known fixed-coordinate annulus independence is
credited to Wolpert as recorded by Kra, AppendixIII. Hinich's ramification
mechanism is known. Neither is confused with canonical cap-germ variation.

## Product of the toric source over its exact image

Let H be the active flags, with two flags for every edge and one for every
positive external boundary. Set s_h=(ell_h/(2pi))^2. The completed radius
theorem gives F=grad S from the positive orthant onto the product D of the
component open convex downward support domains, with positive Hessian.
Let P add the paired edge logarithms and retain each external logarithm.
Its transpose repeats each edge coordinate on both flags. The radial
image V_rad=P(D) equals the geodesic radial image: necessity follows from
the support inequalities, and sufficiency from the completed equal-length
inverse. With fixed tangent frames V_full=V_rad times(S1)^E.

For prescribed oriented differences d_e=s_e+ minus s_e-, write
s=P^T t+a(d), where a has values d_e/2 and minus d_e/2 on the two flags,
and zero on external flags. The domain is t_e>|d_e|/2, t_l>0. On this
domain minimize S(P^T t+a(d))-y.t. Its Hessian is P D^2S P^T, strictly
positive because P^T is injective. Its recession in each nonzero
nonnegative direction b is H_Gamma(b)-y.b>0 when y is in V_rad.
The elementary convex escape argument gives bounded sublevel sets: an
unbounded sublevel sequence, normalized about a fixed interior point,
would produce a nonnegative recession direction with nonpositive slope.
The recession is unaffected by translation within the convex domain.

There is an affine lower bound. The lower-semicontinuous closure on a
bounded sublevel set attains its minimum. A finite boundary minimizer is
impossible: move every t coordinate slightly inward. At least one flag
length then vanishes in the boundary limit, and its log radius tends
uniformly to minus infinity, whereas every other log radius has a fixed
upper bound. The inward directional derivative tends to minus infinity,
so moving inward decreases the objective. Thus the minimum is interior.
Its equation is PF(s)=y, and strict convexity gives uniqueness.

The implicit function theorem gives joint real analyticity in y,d and the
marked normalization parameters. The local domain has strict positivity,
so the absolute value in the convenient description of its boundary is
not an analyticity obstruction. The data (y, edge phases,d) are therefore
global coordinates, and d=0 is exactly simultaneous geodesic matching.
Signed edge permutations act linearly on d. The scaling d to0 is an
equivariant fiber-preserving strong deformation retraction. Finite
stabilizers give an orbifold vector bundle; this does not identify every
coarse fiber with a vector space. Prescribing entire external disks cuts
out the subset on which the reconstructed disks equal those prescribed.

The source's real dimension is6g-6+2n+L+E, versus6g-6+2n+L for its target:
the normalization has dimension6g-6+2n-2E, there are2E+L independent flag
lengths and E phases. Equal-length conditions remove E dimensions.

## Genuine cubic sewing coefficient

Write g_i(z)=z+z^2/2+beta_i z^3+O(z^4). The plumbing family g_1(z)g_2(w)=t
is a genuine proper analytic nodal family for sufficiently small t. On
the central union of two spheres the line bundle of the first infinity
has multidegree(1,0), H1=0 and H0 dimension2. Analytic cohomology and base
change therefore give a holomorphic family of meromorphic functions Z
having its sole simple pole at that infinity. Normalize its leading pole
coefficient to1 and its value at the second infinity to0. These two
normalizations are independent at the central fiber and nearby.

In node coordinates x=g_1(z), y=g_2(w), xy=t, the function Z vanishes on
the second central component, so its convergent local power series is
divisible by x. On the two charts its Laurent expansions have the forms

    Z1=z+B(t)+sum C_m(t) z^(-m),
    Z2=sum D_m(t) w^(-m),

with C_m=O(t^(m+1)) and D_m=O(t^m). This follows termwise from x^i y^j
with i>=1. Analytic dependence proves these are convergent Taylor/Laurent
coefficients, not merely a formal sewing assertion.

Put A_i=beta_i-1/4 and a=1/2-beta_1. Expanding the negative Laurent part
after z=g_1^(-1)(t/g_2(w)) gives

    D1=t+t^2/2+[a(3/2-3beta_2)+A1 A2]t^3+O(t^4),
    D2=-t^2/2-3a t^3/2+O(t^4),
    D3=a t^3+O(t^4).

The reciprocal substitution gives C1=A2 t^2+O(t^3),
B=t/2+(1/2-3beta_2/2)t^2+O(t^3). Terms with m>=2 in the first
Laurent expansion have no negative w-power through degree3: their
leading order after substitution is t g_2(w)^m, and every further
factor t/g_2(w) raises the t degree. They can affect regular matching
terms but not the displayed D_j. The same pole budget shows D_m for
m>=4 cannot affect evaluation through degree3. This explicitly explains
why unspecified fourth and higher germ coefficients do not enter.

Consequently Z1(1)=1+t/2+(1/4-beta_2/2)t^2+O(t^3) and
Z2(1)=t+[a(1-3beta_2)+A1 A2]t^3+O(t^4). Their ratio, which is the
specified cross-ratio, equals

    t-t^2/2+[9/16-5(beta_1+beta_2)/4+4beta_1 beta_2]t^3+O(t^4).

For the canonical one-cap germs beta(lambda)=5/16+1/[16(lambda^2+4)],
the cubic coefficient is11/64+1/[64(lambda_1^2+4)(lambda_2^2+4)].
The root's new exact program verifies these identities with symbolic
fourth and fifth germ coefficients; its32 successful checks include
both older rational ramification specializations. Its explicit scope
excludes the analytic convergence and isotopy arguments.

## Two isotopic cuts on one fixed four-pointed sphere

Let r(lambda) be the canonical one-cap radius, an increasing analytic
bijection(0,infinity) to(0,4). Put r1=r(1), r*=r(1/2),
r2=r*^2/(4r1), r0=r*/2, and R=r1 r2=r0^2. Define lambda2 and lambda0
by their radii r2,r0. Then0<lambda2<lambda0<1/2.

Compare the plumbing families of the unequal pair(1,lambda2) and the
balanced pair(lambda0,lambda0). Each cap germ extends to an embedded
disk strictly larger than its full cap, avoiding the external markings.
Thus both cross-ratio functions are holomorphic on |t|<R rho for some
rho>1. At t=R eta, |eta|=1, the usual plumbing is exactly the toric
welding along the full canonical cap boundaries.

For h(lambda)=1/(lambda^2+4),

    h(1)h(lambda2)<1/20<16/289<h(lambda0)^2.

The difference Delta(c)=Lambda_unequal(Rc)-Lambda_balanced(Rc) has
nonzero cubic coefficient, bounded above by-31R^3/369920. It is analytic
past the unit circle. Choose N as the least positive integer for which
Delta(exp(i/N)) is nonzero; such N exists by the identity theorem.
This defines an exact phase eta, without a numerical root claim.

Let X be the unequal welding at q=R eta and C its seam. The balanced
welding at the same tensor has different labelled cross-ratio. Let C_geo
be the unique complete-hyperbolic geodesic on X in the isotopy class of C.
It is canonically toric, since cutting the complete metric gives equal
geodesic boundary lengths on the two banks. If raw canonical capping of
C_geo had tensor q, the equal-length inverse would identify X with the
balanced welding, contrary to the cross-ratio inequality. Hence C and
C_geo are isotopic cuts on this one fixed X with different tensors.

The supporting radius-pair example(1,1) versus(2,1/2) establishes only
noninjectivity on labelled cut objects. The above additional argument is
necessary for the stronger fixed-surface isotopy conclusion.

## Two supporting classical or elementary corrections

The analytic boundary identification h(exp(i theta))=exp(i(-theta+
sin(theta)/2)) has strictly negative angular derivative and extends as
H(w)=w^(-1)exp((w-w^(-1))/4) to an injective sufficiently thin collar.
Welding two equal one-cap pants by it is analytic. Cutting recovers those
same conformal pants and their canonical caps, but h is not a constant
multiple of w^(-1), so it is not a pointed-cap antiisomorphism. This is
the obstruction for arbitrary analytic cuts, not an obstruction for the
torically compatible category.

For four labelled punctures the torus double cover identifies pure
mapping classes with Gamma(2)/{plus or minus I}. The stabilizer of an
unoriented primitive slope is generated, after conjugacy, by tau to
tau+2. Thus the connected moduli component carrying that cut isotopy
class is H/<tau to tau+2>, the punctured disk. It cannot be the
analytification of a smooth separated finite-type complex algebraic
curve: its fundamental group forces an algebraic compactification of
genus0 with two points removed, hence C*, whose universal cover is C,
whereas the punctured disk has disk universal cover. This is a classical
consequence of the opened mapping-class results, not a new main theorem.

## Statement-only checker clarifications, before its freeze

1. The initial packet called its radial domain V and then used V in a
   product omitting phases. The corrected full source is
   V_full times R^E with V_full=V_rad times(S1)^E in fixed frames.
2. The varying-normalization clause may grant joint real analyticity of
   canonical cap coordinates and radii in local marked normalization
   parameters and positive lengths. This is stated and proved in the
   completed radius paper's graph theorem. It was not explicit in the
   initial packet's fixed-normalization dependency list.

Neither clarification supplied a toric proof or the construction of C.
The checker's frozen proof will be compared with this preparation only
after its freeze. No current pass is inferred from an outline message.
