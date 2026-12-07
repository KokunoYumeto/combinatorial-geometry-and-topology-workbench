# Changes for hexagon:2612.00008, version3

Version3 makes the uniqueness condition for the limiting Jenkins–Strebel differential explicit: every characteristic domain must be one of the prescribed punctured disks. The earlier pole-data-only wording admits other Jenkins–Strebel differentials; a fixed four-punctured-sphere counterexample is now given. The limit, radius-domain and geodesic-gluing conclusions keep their statements. The accompanying source records also restore McMullen’s complete URL.

Checked baseline: depositedversion2; source filename retained. The title already states the proved main result and is retained under telegram004, together with the original title footnote, date, CC0 dedication, series lines, records links and historical provenance.

## C01 — Introduction, definition before Theorem B

Kind: mathematics. Finding: M1.

Old:

```text
$a$} means the characteristic disk domains of the unique meromorphic
quadratic differential $Q_a$ whose double-pole coefficient at an
active point with $a_i>0$ is $-a_i$, and whose other marked poles are
at most simple.
```

New:

```text
$a$} means the characteristic disk domains of the unique Jenkins--Strebel
quadratic differential $Q_a$ whose characteristic domains are exactly
punctured disks at the positive-weight marks, whose double-pole
coefficient there is $-a_i$, and whose other marked poles are at most
simple.
```

Reason: Put the disk-only property inside the uniqueness predicate; pole coefficients alone admit additional annular Jenkins–Strebel systems.

Check: Exact literals and resulting source were checked before insertion by /root/trace_failures_blind, recorded in records/NONAUTHOR_CORRECTION_PRECHECK.md. Parent read that full check and verified the predicted source hash before applying it.

## C02 — Proposition 5.1, first sentence

Kind: mathematics. Finding: M1.

Old:

```text
For every $0\ne a\geq0$, there is a unique Jenkins--Strebel
differential $Q_a$ with double-pole coefficient $-a_i$ at the
positive-weight marks and at most simple poles at the other marks.
```

New:

```text
For every $0\ne a\geq0$, there is a unique Jenkins--Strebel
differential $Q_a$ whose characteristic domains are exactly punctured
disks at the positive-weight marks, with double-pole coefficient
$-a_i$ there and at most simple poles at the other marks.
```

Reason: State the precise classical uniqueness result proved by Liu Theorem3.4 and used throughout the manuscript.

Check: Exact literals and resulting source were checked before insertion by /root/trace_failures_blind, recorded in records/NONAUTHOR_CORRECTION_PRECHECK.md. Parent read that full check and verified the predicted source hash before applying it.

## C03 — Proposition 5.1 proof, first paragraph

Kind: mathematics. Finding: M1.

Old:

```text
\cite[Theorem~3.4, p.~226]{Liu}, with only the positive-weight
marks distinguished and no characteristic annuli prescribed.
```

New:

```text
\cite[Theorem~3.4, p.~226]{Liu}, with only the positive-weight
marks distinguished and all characteristic domains required to be
their punctured disks.
```

Reason: Match the cited theorem and corrected predicate exactly; the following covering and extremal proof already establishes this form.

Check: Exact literals and resulting source were checked before insertion by /root/trace_failures_blind, recorded in records/NONAUTHOR_CORRECTION_PRECHECK.md. Parent read that full check and verified the predicted source hash before applying it.

## C04 — After Proposition5.1 proof, before TheoremB proof

Kind: mathematics. Finding: M1.

Old:

```text
\begin{proof}[Proof of Theorem~\ref{thm-radius-limit}]
Keep $U_i=\log C_i$
```

New:

```text
The restriction on characteristic domains is necessary for uniqueness.
On the fixed four-punctured sphere
$\PP^1\setminus\{0,1,2,\infty\}$, let
$\gamma=\{|z-\tfrac12|=\tfrac34\}$, which separates the first two
punctures from the other two. It is an admissible nonperipheral
curve. For each $h>0$, Liu's height theorem
\cite[Theorem~3.1, p.~223]{Liu} gives a Jenkins--Strebel differential
$Q_h$ with one characteristic annulus of type $\gamma$ and height
$h$, and with circumference $2\pi$ at each of the four punctures.
Every $Q_h$ has double-pole coefficient $-1$ at every puncture.
The differentials $Q_1$ and $Q_2$ are distinct, since the height of
their characteristic annulus is determined by the differential.
They have the same pole data; their open annulus lies outside their
characteristic punctured disks. The uniqueness in
Proposition~\ref{prop-radius-strebel-extremum} therefore specifies
all the characteristic domains, as required in the definition
before Theorem~\ref{thm-radius-limit}.

\begin{proof}[Proof of Theorem~\ref{thm-radius-limit}]
Keep $U_i=\log C_i$
```

Reason: Write a proved counterexample to unrestricted uniqueness, on one explicitly fixed marked surface and with exact coefficients, citing the primary theorem.

Check: Exact literals and resulting source were checked before insertion by /root/trace_failures_blind, recorded in records/NONAUTHOR_CORRECTION_PRECHECK.md. Parent read that full check and verified the predicted source hash before applying it.

## C05 — Closing paragraph after historical version2 note

Kind: presentation. Finding: audit provenance.

Old:

```text
proofs and numbering are unchanged.

\begingroup
```

New:

```text
proofs and numbering are unchanged.

Version~3 (7 December 2026). GPT-6 Astra Pro (OpenAI), ChatGPT Work,
checked this paper on 7 December 2026 and corrected the uniqueness
statement for the limiting Jenkins--Strebel differential by requiring
its characteristic domains to be the prescribed punctured disks,
with a four-puncture counterexample to the unrestricted statement
and a repaired McMullen URL in the accompanying source records.

\begingroup
```

Reason: Name this check and describe its exact mathematical and documentary corrections while retaining all historical provenance.

Check: Exact literals and resulting source were checked before insertion by /root/trace_failures_blind, recorded in records/NONAUTHOR_CORRECTION_PRECHECK.md. Parent read that full check and verified the predicted source hash before applying it.

## C06 — records/SOURCES.tsv, McMullen row

Kind: presentation. Finding: P1.

Old:

```text
McMullen	Curtis T. McMullen. Complex dynamics and renormalization. Author's online book text. Theorem 2.18. https://abel.math.harvard.edu/ ctm/papersbook.pdf.	https://abel.math.harvard.edu/	cited in the paper	see PROVENANCE.md, Citations
```

New:

```text
McMullen	Curtis T. McMullen. Complex dynamics and renormalization. Author's online book text. Theorem 2.18. https://abel.math.harvard.edu/~ctm/papersbook.pdf.	https://abel.math.harvard.edu/~ctm/papersbook.pdf	cited in the paper	see PROVENANCE.md, Citations
```

Reason: Repair both damaged source-record URL fields using the complete address in the original manuscript and freshly retrieved primary author PDF.

Check: Original manuscript URL compared exactly; primary author PDF retrieved and collar passages visually inspected by the source reviewer; source-record diff changes only the McMullen row.
