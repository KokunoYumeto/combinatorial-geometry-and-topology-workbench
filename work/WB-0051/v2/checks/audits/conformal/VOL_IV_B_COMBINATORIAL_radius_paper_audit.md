# Radius-domain paper: complete proof and reading audit

Date: 30 November 2026. Root checker: GPT-6 Astra (OpenAI); current reasoning
effort is not exposed. This audit is a targeted full-proof check, not a
claim of root independence from the earlier attached proofs. The separate
independent reconstructions have their own frozen files and exposure records.

## Main conclusions and checks

Theorem A is proved by the polarized energy identity and a direct properness
argument. The factor is pi for x=(ell/(2pi))^2. All signs were recomputed from
the common normal pointing from the core into the cap. The moving seam gives
the cap-minus-core normal jump +V; the two Green identities cancel their seam
integral. The active-end exponential estimates and inactive-cusp O(1/Y)
estimate justify all limiting integrations. Positive area of the stable core
rules out the zero energy vector. The support function is continuous even
on zero-weight faces by the nonnegative-cost argument, not by a false
semicontinuity inference about suprema. The full collar bound is uniform in
the other lengths. Competitor annuli are truncated inside their own disks
and the canonical disks simultaneously, so the area comparison has the exact
constant kappa. The proof excludes both zero-length and infinite-length
escapes over a compact part of the claimed image.

Theorem B uses Liu's precise weighted extremum and equality case. The
complexity assumption excludes the three-punctured sphere; the paper proves
the needed case by z=w^2, with weights (4a0,a1,a1,4ainfinity), and verifies
the radius transformations and constant term in the functional. At an
inactive branch point parity removes an upstairs simple pole. Normality is
proved through the peripheral cyclic covering; the projected limit stays
embedded by the local argument principle. Kernel maximality is checked
with inverse-map normal families. Positive-weight radius lower bounds come
from the normalized defect. A surviving zero-weight disk would give an open
subset of the critical complement, impossible because that complement has
empty interior. The recession formula follows by a squeeze and Cesaro
integration. No Hausdorff boundary convergence or quantitative zero-weight
rate is claimed.

Theorem C repeats edge variables at two distinct flags, including loops,
and leg variables once. The combined incidence map is injective, which is
the exact reason the pulled-back Hessian remains positive definite. The
same defect/properness proof gives the complete joint image. Phase circles
are toric twists; a real marked twist must be consistently lifted or
quotiented. The logarithmic contraction to the canonical x=1 modulus is
intrinsic and equivariant. Z^E is asserted only for labelled fibers, not
for arbitrary finite quotient groups. The diverging x=t1 sequence has a
positive finite tensor limit on a support boundary, proving failure of
properness to the unrestricted fiber. Prescribed external shapes require
domain equality after the unique radius inversion.

## Independent proof record

The inventory worker froze the energy proof at 13:10:07 UTC, SHA256
dca946345fb1353d8baf6df02203478741da8afa6bba24351ac8ba8210a5d73d,
and image/positive-weight proof at 13:22:39 UTC, SHA256
9132ee0ff7021395657451199026bd0309c3b71cb85af4e5966473d2bc2804cd.
The double-cover method hint was provided by root and is disclosed; that
worker derived its details. Its zero-weight addendum froze at 14:44:05 UTC,
SHA256 7358518125880b1409eafa14573673a142949a2696c9964121b0934840eeac07,
before reading root's zero-weight proof. A wrong Liu title in that frozen
addendum is corrected separately; the theorem locator and mathematics were
unchanged. Root read all three proofs in full and checked their scopes.

The surface worker independently proved the graph conclusions from the
statement and explicitly granted component theorem. Its small-range proof
granted the stated classical sharp extrema; the assembled paper now obtains
them from the checked Strebel theorem and explicit maps. Its later targeted
regularity/seam audit is source-informed and separately identified as
CHECK-20261130-SURFACE-RADIUS-TARGETED-01. It confirms all signs and constants,
and prompted explicit real-analytic reflection, three Möbius
correspondences, and fixed-coordinate-cutoff wording. Root adopted and
checked these precisions. No new independent proof is inferred from this
later comparison.

## Primary sources and corrections

All cited references were opened. Mondello's finite-stratum analyticity,
Liu's Theorem 3.4 and Lemmas 1.7/1.2, McMullen's full collar Theorem 2.18,
and El Emam–Sagman's Theorem A are matched to their precise use. The earlier
Ahlfors–Bers locator conflated Theorem 11 of that paper with Section 5.7 of
a later book, and its PDF could not be accessed. It supports no claim of
verification here; the opened modern regularity theorem is used instead.
Fırat's Appendix B action identity is known, as are the Hadasz–Jaskolski
variational formulas. Fırat's title was checked against the primary TeX and
corrected in the draft bibliography to Bootstrapping closed string field
theory. Hua's orange obstruction receives explicit credit. No source text
or third-party figure is reproduced in the delivery.

## Whole-paper readings and layout

Root read the entire TeX source, including all 20 stated results, every
proof, the introduction, scope and methodology, as the adversarial expert.
Root separately read all 17 PDF pages as a newcomer and inspected every
page image. The cost function was changed from J to calligraphic J to avoid
collision with the positive-weight index set. Bibliography alignment was
changed to remove underfull spacing around long source URLs. Every page
affected by the final regularity and typography edits was rerendered and
reviewed; unchanged pages were compared byte-for-byte to inspected renders.
The final log has zero overfull boxes, zero underfull boxes and no unresolved
references or warnings. The exact examples program was rerun successfully
with SymPy 1.14.0 after its output path was made portable.

The crosswalk preserves composite source clauses and distinguishes related
claims. In particular the fixed tensor-fiber nonalgebraicity corollary does
not silently close the older assertion about a whole cut-moduli component.
The paper is complete at the precise scope printed. Registry numbering and
public filing remain the user's later filing step.
