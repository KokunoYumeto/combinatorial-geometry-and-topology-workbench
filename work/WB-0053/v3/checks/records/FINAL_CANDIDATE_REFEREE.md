# Final candidate referee report

## Decision

**Approved at the mathematical and source-amendment level. No needed fix was found.** This approval is bound to the final, notation-clarified source:

`next_version/isotopic_cuts_canonical_tangent_tensors.tex`

- SHA-256: `cb034b44c836cf7c56cbd07dd67797431f9ab36dbfa2e33fe350d02465fbe4ac`
- Size: 62,292 bytes
- Length: 720 lines
- Original audited source SHA-256: `1c3a949058d3e527989d4dea9a7b2c11389f452ee982964af44511a460c9434f`

The reviewer is `/root/paper5_blind_fibers`, the separate agent who supplied the frozen Theorem A reconstruction, the full original-source referee report, and the nonauthor Radnell–Schippers/Yamada credit check. This final review makes no manuscript edit and no claim to have performed the final PDF build or viewed its rendered pages; those gates are being handled by the root.

## 1. Complete reading and exact change coverage

The complete 720-line first candidate, hash `8858b2854762a8bc3986928d5e49184da201d35ebf156f3d88ff607d6af55bda`, was read. The first long tool result omitted part of its middle, so candidate lines 255–470 were explicitly reread; that repaired the full-text coverage by the recorded clock `2026-12-07 03:38:06 UTC`.

The subsequent change was confined to the announced Erbin notation literal:

```tex
with component coordinate $z=1-\xi$
```

became

```tex
writing $\xi$ for his component coordinate and setting $z=1-\xi$
```

The clarified paragraph, candidate hash, size, and `CORRECTION_INSERTION.json` history were then checked directly. The history retains the first hash and the exact replacement. This reading sequence covers the final candidate through a complete prior read plus the inspected exact delta.

I read the actual `next_version.diff`, `CHANGES.md`, and the correction-insertion record. I also read the complete `NONAUTHOR_ERBIN_SPECIAL_CASE_CHECK.md` and the S01 RadiusDomain title/version finding in `SOURCE_AUDIT.md`. The Radnell–Schippers/Yamada additions were compared with my own completed primary-source approval record.

### The existing mathematics is unchanged

The complete diff changes only the nine items in Section 2 below. Every inserted credit paragraph lies outside the existing statement and proof environments. Every deleted line belongs to the title date or the RadiusDomain bibliography entry. Therefore the following original blocks are byte-for-byte unchanged:

- All 19 named mathematical statements, including Definition 1.1 and Theorems A–C.
- All 17 proof environments, including the full proofs of A, B and C.
- All 22 numbered equations, their labels, and their order.
- The pre-existing displayed calculations outside those environments.

The original title, disclosure, CC0 dedication, series text, records links, and historical check paragraphs are retained. The mathematical judgments in `SOURCE_COMPARISON_AND_REFEREE.md/json` therefore apply to the corresponding final-candidate blocks.

### The supplied diff actually produces the final source

The stored diff and GNU `diff` choose different context placement around a blank line near the first credit insertion. Their patch texts consequently are not byte-identical. This was resolved by testing the actual patch, rather than treating context placement as a source defect.

In a newly created temporary directory, I copied only the audited deposited TeX and applied the stored diff with:

```sh
patch --batch -p1 < next_version.diff
```

The patch completed with exit code zero and no rejected hunk. The patched TeX has SHA-256 `cb034b44c836cf7c56cbd07dd67797431f9ab36dbfa2e33fe350d02465fbe4ac`, exactly the final candidate. The actual replay directory was `/tmp/paper5_final_diff_check_7AbUQj`. This confirms that the recorded diff accounts for the complete final source. No bespoke verification program was written or executed for this final delta check; the commands used the standard `diff`, `cmp`, `patch`, `rg`, `wc`, and `sha256sum` utilities.

## 2. Review of all nine changes

| Change | Final content checked | Supporting record and assessment |
|---|---|---|
| C01 | Title date becomes 7 December 2026. | Matches the current audit date. The original historical disclosure and version-2 paragraph remain intact. Approved. |
| C02 | Yamada credit for convergent fixed-coordinate plumbing expansions and the genus-zero example. | Matches `NONAUTHOR_LITERATURE_CREDIT_CHECK.md`, whose primary-source reading and exact coordinate maps support the inserted sentence. Approved. |
| C03 | Erbin's exact Möbius-coordinate sewing, explicit stub parameter, component-coordinate naming and parameter/marking conversion. | Matches the separately approved Erbin source and mapping calculation. The final extra wording explicitly names \(\xi\) before the conversion \(z=1-\xi\). Approved. |
| C04 | Radnell–Schippers cap/border correspondence and holomorphic sewing credit before Proposition 5.2. | Matches the approved Theorem 5.9/6.7 paragraph and the explicit phase-descended cap/border maps. Approved. |
| C05 | RadiusDomain's actual title and explicit `2612.00008v2` locator. | Exactly implements `SOURCE_AUDIT.md` S01. The cited Theorems A–C, Lemmas 3.1 and 4.3, Section 6 and Example 7.1 are retained. Approved. |
| C06 | Erbin bibliography entry, arXiv:2611.14670v1 and named paragraph. | Matches the nonauthor source record's verified author, title, version, and locator. Approved. |
| C07 | Radnell–Schippers bibliography entry with journal data, arXiv v2 and Theorems 5.9/6.7. | Matches the inspected TeX and the separately identified MPI PDF witness; the entry does not misidentify that earlier PDF as the v2 PDF. Approved. |
| C08 | Yamada bibliography entry with journal, pages, DOI, theorem and example locators. | Matches the original journal source inspected in the earlier nonauthor check. Approved. |
| C09 | One closing version-3 sentence naming this check and the exact correction scope. | Accurately describes the three credits and radius-citation correction. It introduces no claim of a human check, proof-assistant verification, or broader theorem change. Approved. |

The three new bibliography keys are the keys used by the three new credit paragraphs. No new theorem or equation label is introduced, and no existing label is changed.

## 3. Mathematical support for the inserted wording

### Yamada

The inserted paragraph is the previously approved wording. The parameter conversion

\[
z_1=\zeta/R_1,\qquad z_2=\eta/R_2,
\qquad\epsilon=t/(R_1R_2)
\]

identifies Yamada's plumbing equation with the target's equation. On the genus-zero fiber, the normalized bidifferential recovers the target's normalized differential by

\[
dZ_t(Q)=-\left.\omega_t(P,Q)/du(P)\right|_{P=p_{1,\infty}}.
\]

The prior approval record gives a fixed-component integral for the numerator and the holomorphic square-root reconstruction of the denominator, avoiding any unsupported termwise integration across a shrinking neck. The final sentence credits the established expansion machinery and identifies the concrete four-point coefficient extracted here. It makes no claim that Yamada printed the particular canonical-cap cubic formula.

### Erbin

The separate nonauthor record verifies the actual versioned source and gives its component coordinate relation

\[
\xi=\frac{2b-u}{2b+u}.
\]

The final candidate now explicitly declares \(\xi\) to be that component coordinate. The printed conversion yields

\[
z=1-\xi=\frac{2u}{2b+u},\qquad
g(z)=u/b=\frac{z}{1-z/2}
=z+\tfrac12z^2+\tfrac14z^3+\cdots.
\]

Thus \(\beta_1=\beta_2=1/4\) and \(u_1u_2=q\) becomes \(g_1g_2=t=q/b^2\). The four-marked Möbius normalization in the approval record gives

\[
\Lambda(t)=\frac1{Z(b^2t)}
=\frac{16t}{(4+t)^2}
=\frac{t}{(1+t/4)^2}.
\]

Its cubic coefficient is \(3/16\), exactly

\[
\frac9{16}-\frac54\left(\frac14+\frac14\right)
+4\left(\frac14\right)^2.
\]

The inserted text states this explicit specialization and preserves the generic cubic theorem and its proof. It makes no claim that this one evaluation determines the two-variable polynomial or supplies the canonical-cap isotopy example. This final review reread the source-aware approval and checked its displayed algebra; it does not claim a new independent reading of Erbin's original TeX.

### Radnell–Schippers

The inserted paragraph is the previously approved wording. With \(J(z)=1/z\), \(\phi_h=w_h\), \(\psi_h=1/w_h\), and \(\psi_{h'}=c/w_{h'}\), their sewing map is exactly

\[
\psi_{h'}^{-1}\circ J\circ\psi_h
=w_{h'}^{-1}(c/w_h).
\]

The prior record gives the inverse disk attachment, the extension of morphisms, descent under coordinate-phase changes, and preservation of inactive marked points. The equal-length Fermi metric compatibility is already proved in the unchanged Proposition 5.2 argument. The new wording attributes the known cap/border and sewing construction and retains that exact canonical restriction and metric calculation.

### RadiusDomain

The updated title agrees with the allowed radius manuscript already used in the independent proof. S01 separately verifies the deposited v2 title, its versioned URL, and the unchanged mathematical locators. This is the approved citation-identity correction; no new radius assertion has been inserted into the target.

## 4. Closure of this referee gate

The final source contains the approved credit and bibliography amendments, the explicit Erbin variable clarification, the current date, and one accurately scoped closing sentence. The complete mathematical statement/proof text remains the audited text, and the new inline specialization is supported by its explicit maps.

**Required source fixes: none.** This report closes the final-candidate mathematical/source referee gate for SHA-256 `cb034b44c836cf7c56cbd07dd67797431f9ab36dbfa2e33fe350d02465fbe4ac`. The final build and rendered-page inspection remain the root's separately recorded responsibilities.
