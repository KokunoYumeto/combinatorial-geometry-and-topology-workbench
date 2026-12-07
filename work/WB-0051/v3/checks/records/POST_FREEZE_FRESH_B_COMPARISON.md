# Post-freeze comparison: Theorem B and Proposition 5.1

**Worker:** `/root/prompt_requirements`. **Model:** GPT-6 Astra Pro, session identity. **Environment:** ChatGPT Work; mode and exact reasoning selector not exposed. **Completed UTC:** 2026-12-07T01:24:18.027407+00:00.

## Verdict and access boundary

**PASS.** The exact v3 candidate's corrected defining predicate, Proposition 5.1, complete proof of Theorem B, and referenced recession corollary agree with the independently frozen reconstruction. I found no additional mathematical defect in this assigned scope. The three-puncture frame constants are correct: the manuscript's additive term and the frozen proof's exact factor two are related by an explicit frame change, proved below.

Target source read after the parent's explicit post-freeze authorization:

- `next_version/canonical_caps_conformal_radii.tex`: 66,932 bytes, 1,433 physical lines, SHA-256 `dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0`.
- Frozen proof: [FRESH_BLIND_B.md](FRESH_BLIND_B.md), 23,109 bytes, SHA-256 `569b80c311e1edc10260239fba61472cbf37c30a752637bc610153a0a1a16231`.
- Frozen receipt: [FRESH_BLIND_B_RECEIPT.json](FRESH_BLIND_B_RECEIPT.json), SHA-256 `b7a3b96c332e50ff912980e8693f8a5ed747f023c0981322ca6e46c206bc9408`.

Both frozen files were rehashed before and after the comparison and remain byte-identical. No previous target review or other paper-2 worker's notes were opened for this comparison. Theorem A remains the declared preceding dependency; this record does not re-audit its complete proof.

Actual candidate read bounds were lines 90–192, 241–334, 586–679, 790–969, 1106–1165 and 1370–1383. In particular I read all of Proposition 5.1 and its proof (842–904), the added uniqueness counterexample (906–922), the complete Theorem B proof (924–968), the recession corollary and proof (816–835), and the complete compactness/kernel lemma used by B (591–642). No build or PDF page gate is claimed here.

## Claim-by-claim comparison

| Candidate locus | Exact check and conclusion |
|---|---|
| Definition, 151–160 | The predicate now requires every characteristic domain to be a punctured disk at a positive-weight mark, with coefficient -a_i there and at most simple poles elsewhere. This is the defining condition supplied before the frozen proof. The circumference 2pi sqrt(a_i) is the same local integral checked there. |
| Theorem B, 162–179 | All five conclusions are covered: positive-weight kernel convergence, positive radius convergence, zero-weight radius collapse, constant normalized-map limits, support identity and the potential recession formula. The radius indices are the active indices I; inactive cusps acquire no new radius variable. |
| Proposition 5.1, 842–865 | Liu Theorem 3.4 is applied to only the positive distinguished punctures and to all characteristic domains. Reduced modulus and squared circumference give the factor 2pi multiplying the weighted logarithms. Positivity/finiteness of the radii, hence finite reduced norm, follows from the pointed disk domains and the earlier uniform bound. Lemma 1.7's equality case gives uniqueness of the maximizing positive-weight disks. |
| Exceptional type, 867–882 | Stability with a nonempty active set leaves exactly (g,n)=(0,3) outside 3g+n-3>0. The t-squared covering, ramification-square weights, invariant descent, pole orders and disk quotients are the same construction as frozen Section 4.2. The local and frame calculations are expanded below. |
| Extremality descent, 884–894 | The standard-frame radii give precisely the displayed fixed additive constant -2a_1 log2. Equality is preserved because the same constant occurs for every competitor. The frozen proof uses different, explicitly compatible upstairs frames; those change the functional by +2a_1 log2. |
| Zero weights in H, 896–903 | Shrinking the positive extremal disks gives disjoint compact closures avoiding all other marks, allowing small disks at every remaining active mark. Letting the shrink factor tend to 1 proves equality with the full-system supremum. The proof does not need that full-system supremum to be attained when some weights vanish. |
| Compactness, 591–642 | The peripheral cyclic cover is a punctured disk, with degree-one cusp filling. If its derivative modulus is C_i, the lifted map satisfies R=C_i times the derivative modulus. Bounded lifts give normality; a positive radius lower bound prevents a constant limit. The argument-principle proof checks projection injectivity and disjointness. The inverse-map argument proves the complete pointed kernel assertion. This provides the compactness role handled by universal covers and the explicit bound in frozen Section 5. |
| Cost bounds, 925–938 | Writing b_i=U_i-F_i>=0, the displayed cost minus J(a_m) lies in (0,kappa/T_m]. Continuity bounds total cost. At a positive limiting weight its coefficient has a positive lower bound, so its logarithmic radius has a lower bound. All signs and factors match frozen equation (2). |
| Extremizer identification, 940–951 | Dropping nonnegative zero-weight costs gives positive-weight log-radius sum at least H(a). The shrink-and-insert argument supplies the opposite inequality. Equality rigidity identifies every subsequential disk. Normalized maps onto each fixed disk are unique after their positive derivative is fixed, so normality upgrades subsequential identification to the whole sequence. No vanishing-weight product was discarded by an unjustified limit. |
| Zero-weight collapse, 953–962 | A radius bounded below on a subsequence would create a further nonempty open limiting disk disjoint from all positive-weight disks. Their complement has empty interior. The contradiction gives radius collapse; the univalent-or-constant alternative for normalized lifted maps then gives the constant center maps. This also covers a coordinate that grows to infinity at lower order than T_m. |
| Recession, 816–835 and 964–966 | The a=0 case is separate. For a!=0 the support inequality is the upper bound. The lower bound [H(x_0+t a)-kappa-x_0 dot U]/t is correct because every x_0 coordinate is positive and F_i<=U_i. Homogeneity and continuity squeeze the directional derivative to H(a); integration and Cesaro averaging give the quotient. Zero entries of a cause no problem. |
| Topology statement, 181–184 | The conclusion is pointed conformal-kernel convergence. The circumference/coefficient calculation gives weights proportional to squared normalized lengths. No boundary Hausdorff limit is used in the proof. |

## Exact three-puncture maps and frame transformation

Write the base coordinate as z and the upstairs coordinate as w, with z=w^2. The base marks are 0,1,infinity; upstairs they are 0,1,-1,infinity. The ramification indices are 2 at 0 and infinity and 1 at each preimage of 1.

The local pullback coefficient calculation is exact. At a branch mark, a term -a dz^2/z^2 pulls back to -4a dw^2/w^2. At an unbranched preimage its double coefficient is unchanged. Therefore the upstairs weights are (4a_0,a_1,a_1,4a_infinity). The deck involution preserves these data and the all-characteristic-domain predicate, so uniqueness makes Q' invariant. At an unselected branch point its even Laurent coefficient has no simple-pole term; division by 4w^2 yields at most a simple pole in z. At a selected branch point the coefficient divides by four. A fixed characteristic disk at a branch center is quotiented by its order-two disk automorphism fixing the center. A disk automorphism fixing 0 is a rotation; the nontrivial order-two one is multiplication by -1, so the quotient map is the square map. The two disks over 1 are exchanged. This proves the claimed descended disk geometry and pole data. Pullback of a second candidate proves uniqueness.

### Standard coordinate frames used by the manuscript calculation

Take base coordinate germs z at 0, z-1 at 1 and 1/z at infinity. Take upstairs germs w at 0, w-1 at 1, w+1 at -1 and 1/w at infinity. The local relations are

    z=w^2                         at 0,
    1/z=(1/w)^2                   at infinity,
    z-1=2(w-1)+(w-1)^2            at w=1,
    z-1=-2(w+1)+(w+1)^2           at w=-1.

For a pointed disk component over a base disk, let f and g be its normalized base and upstairs maps. Their composite f^(-1) composed with pi composed with g is a proper disk map of degree e, with its only zero at 0 of order e, hence exp(i theta) zeta^e. If the local map has leading coefficient c, comparison of the first nonzero terms gives

    R_down=|c| R_up^e.                                      (1)

At the branch centers c=1 and e=2, so R_up^2=R_down. At w=1,-1, e=1 and |c|=2, so R_up=R_down/2. The minus sign at -1 changes the normalizing rotation but not the positive conformal radius. Summing with the upstairs weights gives

    4a_0 log(sqrt(R_0))
      +a_1 log(R_1/2)+a_1 log(R_1/2)
      +4a_infinity log(sqrt(R_infinity))
    =2(a_0 log R_0+a_1 log R_1+a_infinity log R_infinity)
      -2a_1 log2.                                            (2)

All sums omit zero-weight entries; no radius at a missing positive-weight disk is required. In particular the constant also behaves correctly when a_1=0. Equation (2) is exactly the manuscript's 889–890 expression.

### Compatible upstairs frames used in the frozen proof

At each preimage of 1, use the coordinate germ z-1 composed with pi, rather than w-1 or w+1. Its derivatives relative to those standard upstairs germs are respectively 2 and -2. The radius in each compatible frame is thus twice its standard-frame radius. At 0 and infinity, choose w and 1/w as before; these are the square roots of the base coordinate germs. Formula (1) now has |c|=1 at every marked preimage. Thus R_up^e=R_down throughout, and the two unbranched changes add exactly 2a_1 log2 to the left side of (2). This cancels its constant and produces the frozen proof's exact factor two.

The same calculation handles the originally prescribed arbitrary frames. If z_i'=alpha_i z_i+O(z_i^2) and w_u'=beta_u w_u+O(w_u^2), then

    R_i'=|alpha_i|R_i,
    R_u'=|beta_u|R_u,
    c_u'=alpha_i c_u / beta_u^{e_u}.

Consequently

    sum_u e_u^2 a_i log R_u'
      =2 sum_i a_i log R_i' - sum_u e_u a_i log|c_u'|.

The last sum depends only on the fixed coordinate frames and the covering, so it is identical for every competitor and for the extremal system. This proves preservation of both the inequality and its equality case in the specified frames. The manuscript's last sentence about fixed additive constants is therefore justified by an exact formula.

## The added counterexample to the unrestricted predicate

Lines 906–922 are valid. On the fixed four-punctured sphere with punctures 0,1,2,infinity, the circle |z-1/2|=3/4 encloses 0 and 1 and excludes 2 and infinity. It is a simple essential nonperipheral curve: both complementary components contain two punctures. Thus it is an admissible one-curve system for Liu's height theorem. For each h>0, that theorem gives a differential with this characteristic annulus of height h and circumference 2pi at every puncture. The double-pole coefficient at each is -1. The cases h=1 and h=2 are distinct because the characteristic annulus and its height are determined by the differential. They satisfy the same prescribed pole data, and each has an additional open characteristic annulus. This proves the failure of uniqueness under pole data alone and validates the precise repaired predicate. The primary Theorem 3.1 statement on p.223 was already read during the blind source check; no new source or other worker's argument was needed for this comparison.

## Relation to the frozen low-topology controls

The manuscript's one-positive-weight example at base 0 (1112–1132) is obtained from the frozen example at infinity by the explicit inversion y=1/z. It sends -a dz^2/[z(z-1)] to a dy^2/[y^2(y-1)] and sends the frozen disk map (1+u)^2/(4u) to 4u/(1+u)^2. The frame y is exactly the frozen frame 1/z, so the radius stays 4.

For the two-equal-weight case, use zeta=z/(z-1). This sends the manuscript's positive marks 0,1 to the frozen positive marks 0,infinity and sends its zero-weight mark infinity to the frozen regular mark 1. Pulling back -a d zeta^2/zeta^2 gives -a dz^2/[z^2(z-1)^2]. The regions |zeta|<1 and |zeta|>1 become Re z<1/2 and Re z>1/2. At both positive marks the relevant coordinate derivative has modulus 1, so their two radii remain 1. The manuscript's displayed u=z/(1-z) is -zeta and therefore gives the same differential and radii. This is the explicit relation between the two low-topology checks; no unidentified change of normalization is used.

## Preserved computation and required delivery replay

The original pre-comparison invocation was a Python stdin program. Its exact source is preserved as data in [ORIGINAL_EXECUTION_PROVENANCE.json](../checks/fresh_blind_b/ORIGINAL_EXECUTION_PROVENANCE.json), together with the original execution status and output identity. Its actual original JSON file was copied unchanged as [ORIGINAL_RESULT.json](../checks/fresh_blind_b/ORIGINAL_RESULT.json).

The delivered [exact_algebra_checks.py](../checks/fresh_blind_b/exact_algebra_checks.py) retains all 14 original checks, including the two negative controls. Its mathematical prefix is byte-identical to the executed source. The only edits are changing the output path to local RESULT.json and removing the final statement-packet hash metadata read/print. [IO_ONLY.diff](../checks/fresh_blind_b/IO_ONLY.diff) records the exact difference. The delivered script is 1,635 bytes, SHA-256 `41d69a134218d889e21a8b18d933a1f6915e0f02cd3e4645a3b735783aa47315`.

As the required final delivery gate, that script was run once in a new directory containing only the delivered script at launch. It read no manuscript, statement packet, fixture or other worker file. All 14 checks passed, exit status was 0, and separately captured stderr was empty. The result is byte-identical to the original 614-byte JSON with SHA-256 `e867ca3f1f379f8f8454f3b9403fcc227626e5505b9f84b0ac49148c18bcf52a`. No additional mathematical controls were introduced.

The complete receipt is [DELIVERY_REPLAY.json](../checks/fresh_blind_b/DELIVERY_REPLAY.json), SHA-256 `3a16891422299b0f2a120d673a0807d66df24c6f1f132ad90fe823a9e476b00f`, with separately retained [stdout](../checks/fresh_blind_b/REPLAY_STDOUT.txt), [stderr](../checks/fresh_blind_b/REPLAY_STDERR.txt) and [result](../checks/fresh_blind_b/REPLAY_RESULT.json). The original invocation did not separately capture stderr, so its provenance does not retroactively claim such a capture. These are exact finite algebra checks; the domain and radius convergence assertions remain the mathematical arguments in the frozen proof and the source comparison above.

## Scope of this pass

All assigned mathematical and literal comparisons pass for source hash dcb338322bbdaa79caf9971769015129542f56f82626d013c8f9075fc36706b0. No manuscript edit is requested. The source-use limitation remains the one stated in the frozen proof: the specified Liu passages were directly checked, while the original Strebel monograph and all classical proofs elsewhere were not re-audited. This report does not certify the whole paper, later-paper work, or a build/render. The final candidate source and both frozen records were rehashed at handoff; the frozen records were not modified.
