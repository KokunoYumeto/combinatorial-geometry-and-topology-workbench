# Nonauthor pre-insertion check of the exact five-change proposal

Worker: `/root/trace_failures_blind`. This is a post-freeze actual-source check. The frozen Theorem B record remains unedited at SHA-256 `5697137ada238c55e38b4a380f9fa4a0ed177be8bf092ceec418b42b8d65c991`.

## Receipt

- Checked UTC: 2026-12-07T01:04:16.492709+00:00.
- Proposal: `records/CORRECTION_PROPOSAL.json`, 5,171 bytes, SHA-256 `78f676e2907de3b69c5b0bdbefd5cf07612e22df837ebbff735613aef6e8c64a`.
- Input TeX: `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/02_2612.00008v2/source/canonical_caps_conformal_radii.tex`, 65,369 bytes, SHA-256 `3f725add21a45660a10fe645033b0147f7500296a41f3607ed8bef52fef7078a`.
- Every old literal occurs exactly once at its sequential replacement step. All five replacements were simulated in memory; no manuscript was written by this worker.
- Exact resulting in-memory TeX: 66,932 bytes, SHA-256 `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`.

## Mathematical check of the counterexample in C04

The surface is fixed throughout: `S=P¹\{0,1,2,∞}`. It has `g=0,n=4`, so Liu's standing condition `3g+n−3>0` holds, with value 1. The curve `γ={|z−1/2|=3/4}` is smooth, simple, and misses all marked points. The distances of 0 and 1 from its center are `1/2<3/4`; the distance of 2 is `3/2>3/4`, and ∞ lies outside. Each side contains two punctures, so γ is neither null-homotopic nor peripheral. Its singleton is an admissible curve system; in this surface it is also maximal.

Set all four distinguished circumferences to exactly `2π`. Apply Liu's height theorem to the one annulus, first with height 1 and then with height 2. Both heights and all circumferences are positive. The theorem supplies differentials `Q_1,Q_2` on this same fixed conformal surface, each with a characteristic annulus of γ-type and the prescribed height, and with one characteristic punctured disk at each of the four marks. The double-pole coefficient at each mark is exactly

\[
 -(2\pi/(2\pi))^2=-1.
\]

There are no unselected marked points, so the clause about at-most-simple poles at other marks is vacuous here. This choice avoids needing any additional assertion about unselected punctures for the counterexample.

The height of the maximal characteristic annulus is an invariant of the differential: it is the transverse height in the metric `|Q|^{1/2}` on that annulus. A fixed differential has the same characteristic annulus of the specified type and the same metric height. Equality `Q_1=Q_2` would therefore imply `1=2`. Thus the witnesses are distinct, with identical specified double-pole coefficients. Multiplication by a scalar cannot account for the difference, since preservation of the coefficient −1 would force that scalar to equal 1.

Each witness has an open characteristic annulus disjoint from its characteristic punctured disks. Thus its disk family does not have empty-interior complement. The revised predicate excludes exactly these witnesses by requiring all characteristic domains to be the prescribed punctured disks. Liu's Theorem 3.4 supplies the unique differential in that smaller, explicitly stated class.

Primary source: Jinsong Liu, *Jenkins–Strebel differentials with poles*, CMH 83 (2008), 211–240, publisher PDF <https://ems.press/content/serial-article-files/43156>, SHA-256 `1198aee06fa702b6cc26def3192764d537af96dbb7c4bab6e42ea281d77bf99a`. The standing hypotheses and introductory statement are on p. 212; the annulus/punctured-disk definition is on p. 218; the actual Theorem 3.1 statement is on p. 223; the disk-only Theorem 3.4 is on p. 226. These loci were read. Pages 218, 223, and 226 were also visually checked. The fixed-surface scope is explicit in Theorem 3.1; Theorem 2.4 on p. 223 independently parametrizes all marked conformal structures for each fixed height array.

## Every proposed literal

| Change | Verdict | Reason |
|---|---|---|
| C01 | PASS | The introduction now places the exhaustive characteristic-disk condition inside the uniqueness predicate and explicitly requires a Jenkins–Strebel differential. The former meromorphic/pole-data sentence did not do that. |
| C02 | PASS | Proposition 5.1 now states the uniqueness assertion actually supplied by Liu 3.4. The coefficients, other marked poles, and positive-weight index set are preserved. |
| C03 | PASS | The citation sentence explicitly imposes the disk-only characteristic decomposition; this agrees with the theorem cited and the subsequent descent proof. |
| C04 | PASS | The fixed surface, admissible nonperipheral curve, identical coefficients, and heights 1 and 2 give the rigorous counterexample above. The paragraph explains the mathematical necessity of the new predicate. |
| C05 | PASS for the checked amendment description | The version-3 paragraph accurately describes the mathematical correction and keeps the historical version-2 paragraph intact. Its separate McMullen URL statement belongs to the source-record repair identified in the proposal; this worker does not claim to have performed that repair. |

## Downstream use and dependency boundary

The existing Proposition 5.1 proof already constructs precisely the differential now specified: it uses the theorem with only punctured-disk characteristic domains, descends that disk system in the three-puncture case, and transfers the extremal inequality and equality criterion. No part of that proof needs a differential with an additional characteristic annulus.

The proof of B uses the unique maximizing disk system and its empty-interior complement. Those are exactly the revised proposition's assertions. The positive-weight limiting domains, zero-weight collapse, and recession conclusion are preserved. Corollary 4.5 derives recession directly from the support and defect estimates and does not use unrestricted pole-data uniqueness.

The graph proof's use of B at its nonproperness step concerns positive finite limiting flag radii. That use is preserved by the corrected disk-system predicate. The main graph image, Hessian, and support arguments do not invoke pole-data-only uniqueness. This is a dependency check, not an independent closure of all of Theorem C.

Examples 7.1–7.3 explicitly identify their characteristic disk domains and the complementary critical graph; their applications of Proposition 5.1 use the corrected predicate. Their calculations and the support values used in 7.5 therefore remain unchanged. The extremal-length obstruction 7.4 and algebraic-curve argument 7.6 do not use unrestricted uniqueness.

**Pre-insertion result:** the five exact proposed literals pass this nonauthor check for the mathematical correction and its stated downstream use. Theorem A remains a declared dependency and remains under its separate audit. This receipt neither inserts the proposal nor closes paper 2.
