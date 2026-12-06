# Statement-only packet: toric cuts, finite plumbing and isotopy

Prepared 30 November 2026 by GPT-6 Astra (OpenAI; reasoning effort not
exposed by runtime). This packet contains statements and explicitly
granted dependencies only, without the candidate proofs, source programs
or intended construction for the existential claim. The checker must
record prior exposure and freeze its proof before reading those materials.

## Granted dependencies already independently checked in this run

For a fixed stable pointed normalization component X with active marked
points, positive squared lengths s_i=(ell_i/(2pi))^2 determine its unique
canonical caps by inverse infinite grafting. In fixed tangent frames the
map F_X(s)=(log r_i(s)) is the gradient of a real-analytic potential S_X,
has positive definite Hessian, and is a real-analytic diffeomorphism onto
the open convex domain

K_X={x : a.x < H_X(a) for every nonzero a>=0},

where H_X is the homogeneous continuous support function of pointed
disjoint disk radii. Its values on each coordinate vector are finite.
Along positive rays the recession function of S_X is H_X. A vanishing
length coordinate forces the corresponding F_i uniformly to minus
infinity, independently of the other lengths; all F_i have fixed upper
bounds. These results, including zero-direction and coercivity issues,
are established in the completed radius-domain paper.

For a fixed stable graph, equality of the two squared lengths at each
node gives the geodesic surgery model. If P sums the two node-branch
log radii and keeps each external log radius, its exact radial image is

V={y : a.y < sum_v H_Xv((P^T a)|_v) for every nonzero a>=0}.

The geodesic length solution is unique and real-analytic. Actual node
tensor phases determine the toric seam identifications. Full real twists
instead require the corresponding covering. All normalizations are
identified with the fixed labelled objects before any finite automorphism
quotient. Full external disk shapes impose equality with the reconstructed
canonical external disks; their radii alone are not their shapes.

For a one-active-cap pant, normalize its capped sphere with cap center0
and the two cusp markings1,infinity. If its positive boundary has length
2pi lambda, the radius r(lambda) is a strictly increasing real-analytic
bijection (0,infinity)→(0,4). Its tangent-normalized cap coordinate is

g_lambda(z)=z+z^2/2+beta(lambda)z^3+O(z^4),
beta(lambda)=5/16+1/[16(lambda^2+4)].

These are consequences of the independently checked radius and cap-jet
results; the checker may grant them and must say so. Canonical cap
coordinates extend holomorphically across their analytic boundary circles
to some strictly larger embedded disks avoiding the other markings.

## Claim A: complete toric fibers

Fix a stable graph with E edges and L external boundary legs, fixed
normalization components and all other external markings cuspidal. Allow
each of the 2|E|+|L| active flags its own independent positive squared
length. Glue paired canonical caps by orientation-reversing isometries
of their normalized angular circle torsors, without requiring equal
circumferences. Retain the resulting actual analytic seams. Isomorphisms
preserve seams, normalization identification and labels. The output
records node tensors and external cap radii.

This map has exactly the geodesic image V, with every phase allowed.
Over a fixed output its full cap-logarithm fiber is a nonempty open
convex subset of an affine space of dimension |E|. More strongly, after
orienting each edge, the squared-length differences

d_e=s_(e,+)−s_(e,−)

give a global real-analytic product V×R^E for the toric source. The map
is projection and the simultaneous geodesic model is exactly d=0.
The product is equivariant for signed edge permutations and varies
real-analytically with the normalization. Scaling d to zero gives a
fiber-preserving strong deformation retraction. Finite stabilizers give
a vector orbibundle; no assertion that every coarse fiber is a vector
space is intended. For full external disks, the fiber is precisely the
set of d whose reconstructed external members equal those disks.

## Claim B: a four-point cubic coefficient

On two projective lines, with node0 and external markings1,infinity,
choose analytic node germs

g_i(z)=z+z^2/2+beta_i z^3+O(z^4).

For small complex t plumb by g_1(z)g_2(w)=t. Normalize the resulting
four-pointed sphere by sending the first infinity to infinity, the first1
to1, and the second infinity to0. The coordinate of the second1 is

Lambda(t)=t−t^2/2+[9/16−5(beta_1+beta_2)/4+4beta_1 beta_2]t^3+O(t^4).

For the granted one-cap germs the cubic coefficient equals

11/64+1/[64(lambda_1^2+4)(lambda_2^2+4)].

Check convergence/holomorphic dependence sufficiently to justify that
this is a Taylor coefficient of the genuine plumbing family, and not
only a formal computation. Higher unspecified germ coefficients must
not enter the asserted coefficient.

## Claim C: failure of descent to cut isotopy in one fixed surface

There exists a four-labelled punctured sphere X and two isotopic
essential embedded analytic cuts C and C_geo such that both cuts are
canonically torically compatible, C_geo is the unique complete-hyperbolic
geodesic in that isotopy class, and raw canonical cutting and capping
gives different nodal tensors in the normalized pair of three-pointed
spheres. Thus the operation on actual toric cuts does not descend to
cut isotopy classes. Replacing the representative by its geodesic first
defines a different operation.

This claim is about two cuts on one fixed X. Distinct cut objects with
the same tensor do not by themselves prove it. A full analytic existence
proof, or a refutation, is requested. An exact phase specified by an
analytic rule is sufficient; no unsupported numerical angle is required.

## Supporting finite tests

1. The ordered one-cap radius pairs (1,1) and (2,1/2), glued by the
same unit-phase toric identification, give different labelled cut objects
with identical node tensor coefficient1. No claim that these particular
underlying uncut spheres are distinct is made.

2. Two identical one-cap pants of positive boundary length2pi, welded by
h(exp(i theta))=exp(i(−theta+sin(theta)/2)), give an analytic separating
cut whose boundary identification is not a pointed-cap antiisomorphism
after canonical cutting/capping. This gives a failure of the tensor
construction on arbitrary analytic cuts, under that literal reading.

The algebraic moduli of cut classes and the Hinich ramification example
are separate source-review tasks and are not part of this packet.
