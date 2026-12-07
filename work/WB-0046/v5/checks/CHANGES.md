# Version 4 change note

This revision corrects two mathematical overstatements. The complete marked numerical data reconstruct the equal-length cap system through s(y,0), with inverse maps on objects and morphisms. For the gamma formula, the reduced quotient's principal argument equals its bounded continuous phase; the winding issue concerns the unreduced coefficient. The exact phase map and resulting radius multiplier are now stated.

The revision also specifies the known disk-only Jenkins–Strebel uniqueness predicate, cites the actual public Radius version 3, corrects the Fırat page range, and fixes the explicitly cited cap-paper version 1 URL. The finding-stating title and PDF metadata, date and closing check note are updated. The eleven exact changes below preserve the original authorship disclosure, CC0 declaration, series affiliation and record links. Every mathematical replacement passed a separate pre-insertion check.

The same external-cap overstatement was missed in the original audit of entry 5. Its supplementary correction, final referee, build and all-page review are complete; the original closure and zero-mathematics-finding verdict remain preserved as superseded history.

## C01 — known mathematics K1

Location: original1246–1249.

Old text:

```tex
$(0,\infty)^I$ onto $K$ \citep[Theorem~A]{OwnRadius}. For $0\ne a\geq0$, $Q_a$ is the
Jenkins--Strebel differential with double-pole coefficient $-a_i$ at every mark
with $a_i>0$ and at most simple poles at the other marks; its characteristic
disks are the extremal disks for $H(a)$ \citep[Proposition~5.1]{OwnRadius}.
```

New text:

```tex
$(0,\infty)^I$ onto $K$ \citep[Theorem~A]{OwnRadius}. For $0\ne a\geq0$, $Q_a$ is the
unique Jenkins--Strebel differential whose characteristic domains are exactly
punctured disks at the positive-weight marks, with double-pole coefficient
$-a_i$ there and at most simple poles at the other marks. Its characteristic
disk domains have complement equal to the critical graph and uniquely maximize
the positive-weight functional, with value $H(a)$
\citep[Proposition~5.1]{OwnRadius}.
```

Reason: Specify all characteristic domains, so uniqueness is the exact corrected disk-only extremal theorem.

Check: separate NONAUTHOR_KNOWN_K1_PRECHECK.md/json before insertion; root full literal, mathematical-use and public-version comparison in ROOT_KNOWN_K1_ACCEPTANCE.md.

## C02 — known K1 supporting citation update

Location: OwnRadius bibliography,original1410.

Old text:

```tex
\emph{The radius domain and geodesic-gluing image in Grothendieck's conformal surgery}. (2026). Hexagon, 2612.00008, version~1. \url{https://hexagonmath.org/2612.00008}.
```

New text:

```tex
\emph{Canonical caps are determined by their conformal radii, which fill the strict support domain}. (2026). Hexagon, 2612.00008, version~3. \url{https://hexagonmath.org/2612.00008v3}.
```

Reason: Actual publicv3 title and fixed version link accompany the requested version update; changing only version while retaining the historicalv1 title would misidentify this edition.

Check: separate NONAUTHOR_KNOWN_K1_PRECHECK.md/json before insertion; root full literal, mathematical-use and public-version comparison in ROOT_KNOWN_K1_ACCEPTANCE.md.

## C03 — new mathematics M1: numerical reconstruction of full external caps

Location: paragraph immediately after the full-cap geodesic equivalence. Discovered during entry88 after the original paper5 closure.

Old text:

```tex
In this equivalence, equality of full external disks as embedded domains is part of the data; Corollary~2.3 of that paper states the extra condition in numerical coordinates. Merely storing their radii does not produce that groupoid. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Its Theorem~C separates them.
```

New text:

```tex
In this equivalence the external caps are full embedded domains. They can also be recorded by numerical coordinates together with the marked normalization and the paired tangent tensors. In the tangent frames of that paper, put
\[
 y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad c_e=q_e/|q_e|.
\]
Write $s(y,d)$ for the squared-length part of the inverse in its Theorem~A, where $d_e=s_{e,+}-s_{e,-}$. Equal paired lengths impose $d=0$, so these numerical data in the theorem's admissible image recover $s(y,0)$ and hence every full canonical cap, with boundary length $2\pi\sqrt{s_h(y,0)}$, and every pairing $w_hw_{h'}=c_e$. A label-preserving conformal isomorphism of the marked normalizations respecting the numerical data transports these reconstructed caps and pairings to one another: uniqueness of the inverse and of the canonical cores, together with the theorem's equivariance under frame changes, gives this naturality. Keeping the same underlying component maps therefore makes forgetting and reconstruction inverse on morphisms as well as on objects. For prescribed external domains $D_l^*$, the additional equations are $D_l(s(y,0))=D_l^*$; Corollary~2.3 states the corresponding equations on the full toric product before $d=0$ is imposed. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Its Theorem~C separates them.
```

Reason: The unqualified denial of numerical reconstruction contradicts the exact inverse s(y,0) in the cited Toric Theorem A. The replacement proves the inverse on objects and morphisms and states the prescribed-domain equations.

Check: separate root full proof/literal check before insertion, ROOT_EXTERNAL_CAP_CORRECTION_PRECHECK.md; authored exact proposal EXTERNAL_CAP_RECONSTRUCTION_PROPOSAL.json under entry88 records.

## C04 — credit and citation C1

Old text:

```tex
His equations (3.11), (3.13), (3.14a), (3.23) and (3.30)--(3.34), pp.~14--17 and 24--25, give the projective connection, hypergeometric solutions, connection coefficients and local mapping-radius construction for general boundary data.
```

New text:

```tex
His equations (3.11), (3.13), (3.14a), (3.23) and (3.30)--(3.34), pp.~14--17 and 22--24, give the projective connection, hypergeometric solutions, connection coefficients and local mapping-radius construction for general boundary data.
```

Reason: Published page range excludes3.30–3.32; correct to22–24.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C05 — credit and citation C2

Old text:

```tex
\emph{One cap determines every boundary length in Grothendieck's conformal surgery}. (2026). Hexagon, 2612.00005, version~1. \url{https://hexagonmath.org/2612.00005}.
```

New text:

```tex
\emph{One cap determines every boundary length in Grothendieck's conformal surgery}. (2026). Hexagon, 2612.00005, version~1. \url{https://hexagonmath.org/2612.00005v1}.
```

Reason: The bibliography names historicalv1; use its fixed URL.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C06 — required telegram004 finding-stating title

Old text:

```tex
\title{Grothendieck's conformal surgery:\ finite cap data and one cut of a four-punctured sphere\thanks{
```

New text:

```tex
\title{Finite cap jets determine all boundary lengths in Grothendieck's conformal surgery\thanks{
```

Reason: Required finding-stating title and matching metadata/date, or required check-provenance sentence; separate precheck passed.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C07 — metadata matching title

Old text:

```tex
\hypersetup{pdftitle={Grothendieck's conformal surgery: finite cap data and one cut of a four-punctured sphere},pdfauthor={}}
```

New text:

```tex
\hypersetup{pdftitle={Finite cap jets determine all boundary lengths in Grothendieck's conformal surgery},pdfauthor={}}
```

Reason: Required finding-stating title and matching metadata/date, or required check-provenance sentence; separate precheck passed.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C08 — next-version date

Old text:

```tex
\date{5 December 2026}
```

New text:

```tex
\date{7 December 2026}
```

Reason: Required finding-stating title and matching metadata/date, or required check-provenance sentence; separate precheck passed.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C09 — required single check-provenance sentence

Old text:

```tex
These checks are not formal verification. No human has checked this paper. Our text and original programs are dedicated to the public domain under CC0~1.0.
```

New text:

```tex
These checks are not formal verification. No human has checked this paper. A check by GPT-6 Astra Pro (OpenAI, ChatGPT Work) on 7 December 2026 specified the disk-only Jenkins--Strebel uniqueness condition, corrected the reconstruction of external caps from numerical data and the F\i rat page range, and updated the radius-paper and original cap-rigidity version locators. Our text and original programs are dedicated to the public domain under CC0~1.0.
```

Reason: Required finding-stating title and matching metadata/date, or required check-provenance sentence; separate precheck passed.

Check: ROOT_CITATION_AND_EDITORIAL_ACCEPTANCE.md; exact separately authored citation proposals and FINAL_TITLE_PROVENANCE_PRECHECK.md/json read and accepted before insertion.

## C10 — new mathematics M2: scope of gamma-phase warning

Old text:

```tex
Specifying this logarithm is necessary: replacing a continuous phase by the principal argument of a quotient would leave a spurious exponential ambiguity in the radius.
```

New text:

```tex
These logarithms fix the phase before its range is proved. Lemma~\ref{lem-cap-positive-phase} gives \(0<\phi(\xi)<\pi/4\), so the principal argument of \(\Gamma(1+i\xi)/\Gamma(1/2+i\xi)\) equals \(\phi(\xi)\) for every \(\xi>0\). For the unreduced coefficient \(g_\lambda=\Gamma(1+i\lambda)/\Gamma((1+i\lambda)/2)^2\), where \(\lambda=2\xi\), the continuous phase is \(A(\lambda)=\lambda\log2+\phi(\lambda/2)\) and is unbounded. Replacing \(A\) by \(A+2\pi m\), \(m\in\Z\), multiplies the radius in \eqref{eq-cap-phase-radius} by \(\exp(4\pi m/\lambda)\); using the principal argument of \(g_\lambda\) can therefore change the geodesic branch.
```

Reason: The reduced quotient has principal argumentphi exactly; only the unreduced coefficient has the proved branch-loss control. The replacement gives the duplication equality and signed radius multiplier.

Check: Separate authored complete M2 proof and exact proposal; ROOT_GAMMA_PHASE_CORRECTION_PRECHECK.md before insertion. The exact lambda0 control was root-proposed and separately verified by the author. All later phase uses rechecked.

## C11 — check-provenance scope

Old text:

```tex
and updated the radius-paper and original cap-rigidity version locators.
```

New text:

```tex
updated the radius-paper and original cap-rigidity version locators, and corrected the warning about reduced and unreduced gamma phases.
```

Reason: Record the additionally proved M2 correction in the single required closing check sentence; no new mathematical premise.

Check: Separate authored complete M2 proof and exact proposal; ROOT_GAMMA_PHASE_CORRECTION_PRECHECK.md before insertion. The exact lambda0 control was root-proposed and separately verified by the author. All later phase uses rechecked.
