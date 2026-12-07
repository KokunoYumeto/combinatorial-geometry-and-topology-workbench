# Bounded novelty pass and exact Möbius special case

Reviewer: `/root/trace_source_audit`, GPT-6 Astra Pro; separate mode/effort not exposed. Paper audited: hexagon:2612.00028v2. This is a bounded literature comparison, not a priority certification.

## Queries actually issued

Search engine 2: `"canonical" "tangent tensor" "isotopy"`; `"plumbing" "cross ratio" "cubic"`; `"conformal radii" "signed" "lengths"`; `"toric sewing" fibers`.

Search engine 1: `"A cubic closed string field theory" "2611.14670"` (90-day recency); `"conformal radius" "plumbing" "fiber" "length" -site:hexagonmath.org -site:open-research-index.vercel.app`.

Results included the target v1/v2 (`turn893927013search3`, `turn893927013search0`, `turn893927013search38`) and same-series merged 2612.00005v2/v3 (`turn893927013search2`, `turn893927013search22`). The latter metadata says that v2 reproduced the radius, collar and toric papers and v3 instead cites those results. Only that bounded provenance statement was used; no later manuscript was audited here. A slide result and a recent string-field paper supplied a further lead. No claim that these queries exhaust the literature is made.

Root and the fibers reviewer separately check Radnell–Schippers and Yamada and the proposed credits. This note does not substitute for their actual primary readings or independent insertion check.

## Primary text actually read for the additional lead

Harold Erbin, **A cubic closed string field theory**, arXiv:2611.14670v1. Primary metadata: <https://arxiv.org/abs/2611.14670>, web ref `turn746583358academia4`. Actual versioned source: <https://arxiv.org/src/2611.14670v1>.

The archive at `/tmp/paper5_source_audit/primary/ErbinNovelty/source.bin` is 213,510 bytes, SHA256 `43ee8c92a297aad77155f3f613cfe0e79251845caf94e474e39a68e249164269`. The inspected file is `tex/sections/06-worldsheet.tex`, SHA256 `7d410f00c94d4478b2b53d7e9e9edf4760ae77a3f6f6f9308b2fb0059ba5a038`. **Lines 224–259** give the marked Möbius vertex, the seam relation and the displayed cross-ratio formula, with labels `eq:ws:half`, `eq:ws:plumbing`, `eq:ws:cross-ratio`. Nearby source search results were read to locate this passage. The remainder of the 99-page paper was not audited. In particular no judgment on its field-theory construction is made.

## Explicit relation to the target's Theorem B

Write `b>0` for Erbin's stub parameter, avoiding confusion with the target's cubic germ coefficients. The inspected passage has sewing coordinates `w_1 w_2=q`, with the two surviving marked points on each component at `w=±2b` and the sewn puncture at `w=0`. On each component use

\[
z=\frac{2w}{w+2b},\qquad
w=b\frac{z}{1-z/2}=b\,g(z).
\]

This maps the sewn puncture to 0, the `+2b` mark to 1 and the `−2b` mark to infinity. Thus the actual derivative-one germs are

\[
g(z)=\frac{z}{1-z/2}=z+\frac12z^2+\frac14z^3+\cdots,
\qquad t=\frac q{b^2}.
\]

For `q≠0`, the sewn sphere has global coordinate `W=w_1`, with `w_2=q/W`. Its four marked points in target order are

\[
p_{1,\infty}=-2b,\quad p_{1,1}=2b,\quad
p_{2,\infty}=-\frac q{2b},\quad p_{2,1}=\frac q{2b}.
\]

The marked normalization is

\[
M(W)=\frac{8b^2}{4b^2+q}
       \frac{W+q/(2b)}{W+2b}.
\]

It takes the first three indicated points to infinity, 1 and 0, respectively. Evaluation at the fourth gives

\[
\Lambda(t)=\frac{16b^2q}{(4b^2+q)^2}
=\frac1{Z_{\mathrm{Erbin}}(q)}
=\frac{t}{(1+t/4)^2}
=t-\frac12t^2+\frac3{16}t^3+O(t^4).
\]

The target's general cubic formula at `β_1=β_2=1/4` gives

\[
\frac9{16}-\frac54\left(\frac14+\frac14\right)
  +4\left(\frac14\right)^2=\frac3{16}.
\]

This proves the exact marked-coordinate special-case relation. The canonical germs in the target instead have `β_i=5/16+1/[16(λ_i²+4)]>5/16`, so this inspected family supplies the Möbius specialization and the elementary rational comparison, not the varying canonical coefficients used in the isotopy construction. No assertion about uninspected portions of Erbin's paper follows from this calculation.

Parent has assigned a separate nonauthor check of this relation and of whether a manuscript credit sentence should be added. This reviewer recommends retaining the exact relation in the audit record; the broader proposed Yamada attribution addresses the general analytic Taylor machinery. No manuscript edit was made here.
