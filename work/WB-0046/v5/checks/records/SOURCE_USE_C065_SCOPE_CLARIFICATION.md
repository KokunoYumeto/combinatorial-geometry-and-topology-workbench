# Source-use C065: precise scope of the cited Toric proposition

Prepared 2026-12-07T09:54:24.709665+00:00 by **GPT-6 Astra Pro (OpenAI), ChatGPT Work**. The effort selector is not exposed. This is a source-aware audit-record wording clarification, **not a manuscript finding**.

## Exact attribution

Actual public Toric v1, **Proposition 5.2, source lines 450–457**, treats a fixed stable graph **without active external boundary**. Its cut/cap and sewing functors identify complete finite-area hyperbolic surfaces with the specified actual geodesic multicurve and capped normalization data in that scope.

The target explicitly says that Toric Proposition 5.2 is the case without active external flags, then states and proves **Proposition 11.2 with labelled active external flags allowed**. Its proof leaves the external caps unpaired, retains geodesic external boundaries, specifies completeness on the surface including its boundary, and checks restriction, extension, and gluing of morphisms. Thus the active-external extension is supplied by target Proposition 11.2.

The frozen C065 evidence field compressed these two scopes into the phrase “ToricProp5.2withunpairedactiveexternalcaps”. Read that evidence with the attribution above: the cited proposition provides the no-active-external case; the target proves the extension. The separate M1 numerical reconstruction uses Toric Theorem A through its inverse \(s(y,0)\). No external-boundary extension is attributed to the literal statement of Toric Proposition 5.2.

## Evidence and preserved records

The actual primary was reread at /tmp/paper88_primary_sources/toric_public_v1.tex, lines 450–457, from https://hexagonmath.org/2612.00028v1. Its SHA-256 is **6bc141f71afe301695bbf92b40ff0beb391714ddc26355bf11bfdb6b73aab15e**.

The target introduction, statement, and proof were reread at source lines 1308–1319. The final source SHA-256 is **9feaa8e02cb6450e07dfb5521d25ccc9f96163dc4b29f08332c37429d9677587**; its PDF SHA-256 is **ee16393c7ac02f7c7af19ddcfc5cabe95c6b66f232e66afa849a1f3cbb4cd9f3**.

SOURCE_USE_VERIFICATION.tsv remains byte-for-byte unchanged, SHA-256 **ffb8755768a17b9059ecb489603621d68efb26a9d104830039eae32ffa074ae3**. Its original C065 row, exact source locators, and this clarification are retained in the companion JSON. This note clarifies that row's scope; it adds no manuscript finding or program change.

## Two precise amendments to the decisive-steps report

DECISIVE_STEPS.md remains frozen at SHA-256 **4c20a7c987e202c25e9c087615bc760a40d3c12fceacd0ff3cb7da316946cc05**. DECISIVE_STEPS_FINAL.md makes exactly two replacements:

1. It assigns degree \(2\kappa\) to the line bundle \(L=K_X^2(2D)\), and then defines the vector space \(V=H^0(X,L)\).
2. It states the conjugacy \(\psi_-(x)=\overline{\psi_+(x)}\) on \(0<x<1\). A zero of either solution would then be a common zero, contradicting the nonzero Wronskian. This records the full reason that neither solution vanishes on the continuation interval.

The final report's SHA-256 is **afd6d75745086e38dd2e747d11cf6780205090c0c8e499b4ef2871c70b1a7d4d**. No source, ledger, event, REVIEW, original program, or previously frozen report was modified.
