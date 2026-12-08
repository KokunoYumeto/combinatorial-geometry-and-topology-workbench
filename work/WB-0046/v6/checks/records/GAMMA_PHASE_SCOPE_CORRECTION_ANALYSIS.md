# M2 — Scope of the gamma-phase warning

Reviewer: **GPT-6 Astra Pro**, **ChatGPT Work**; reasoning-effort selector **not exposed**. This is a source-aware correction proposal. The independent B/C reconstruction remains frozen and unchanged.

## Exact finding

The candidate at SHA-256 `8e1b62d2ed8d88f56f642fd2ba32e02d0297b1d280b2c565dcc7e968eef24d35`, source line 180, immediately after defining the reduced gamma phase, states that specifying its analytic logarithm is necessary and that replacing a continuous phase by the principal argument of a quotient would leave a spurious exponential ambiguity. In that immediate scope, this overstates necessity. The displayed reduced quotient has its continuous phase in the principal range for every positive parameter. Substituting its principal argument therefore leaves the radius exactly unchanged.

The unreduced connection coefficient does have a phase that leaves the principal range. The proposed replacement states both facts and the actual coordinate effect of changing its lift. This is a correction to an explanatory mathematical assertion, not a gap in Theorems B/C or their proofs.

## Exact mathematical comparison

Use the analytic logarithm of Gamma on the right half-plane that is real on the positive real axis. Define

\[
G(\xi)=\frac{\Gamma(1+i\xi)}{\Gamma(1/2+i\xi)},\qquad
L(\xi)=\log\Gamma(1+i\xi)-\log\Gamma(1/2+i\xi),\qquad
\phi=\operatorname{Im}L.
\]

The gamma function has no zeros there, and exponentiation gives the actual identity

\[
G(\xi)=e^{\operatorname{Re}L(\xi)}e^{i\phi(\xi)}.
\]

The source's positive-kernel calculation, independently derived in the frozen blind proof, gives

\[
\phi'(\xi)=\xi^{-2}\int_0^\infty
 \frac{e^{t/2}(e^{t/2}-1)}{4(e^{t/2}+1)^3}(1-\cos \xi t)\,dt>0,
\quad \phi(0)=0,\quad \lim_{\xi\to\infty}\phi(\xi)=\pi/4.
\]

It follows that `0 < phi(xi) < pi/4` for every `xi > 0`. Therefore the principal argument, with values in `(-pi, pi]`, is exactly

\[
\operatorname{Arg}G(\xi)=\phi(\xi).
\]

There is no integer correction in this particular equality and no adverse branch control obtained by using `Arg G` in the reduced radius formula.

For the actual unreduced coefficient

\[
g_\lambda=\frac{\Gamma(1+i\lambda)}{\Gamma((1+i\lambda)/2)^2},
\qquad\lambda=2\xi,
\]

duplication gives the exact map

\[
g_\lambda=\frac{2^{i\lambda}}{\sqrt\pi}G(\lambda/2).
\]

Both logarithmic sides agree at `lambda = 0`, where `g_0 = 1/pi` is positive. Continuity fixes their lifted phases, yielding

\[
A(\lambda)=\lambda\log2+\phi(\lambda/2).
\]

This lift is strictly increasing because `A' = log 2 + phi'(lambda/2)/2 > 0`, starts at zero and is unbounded. Its principal argument thus subtracts nonzero multiples of `2pi` for some positive lengths. The radius determined by the adjacent geodesic is

\[
r(2\pi\lambda)=\exp\left(\frac{2A(\lambda)-\pi/2}{\lambda}\right).
\]

Replacing `A` by `A+2pi m`, for an integer `m`, changes this radius by exactly

\[
\frac{r_m}{r}=\exp(4\pi m/\lambda).
\]

This is the actual branch-to-radius map. The seam calculation fixes `m=0` for the canonical adjacent geodesic; the correction does not treat the other lifts as that canonical cap.

## Exact adverse case

Take `lambda_0 = 2pi/log 2`. Then

\[
A(\lambda_0)=2\pi+\phi(\lambda_0/2),\qquad
0<\phi(\lambda_0/2)<\pi/4,
\]

so `Arg(g_lambda0) = phi(lambda0/2) = A(lambda0)-2pi`. Substitution of this principal phase into the unreduced radius formula gives

\[
\frac{r_{\mathrm{wrong}}}{r}
 =\exp(-4\pi/\lambda_0)
 =\exp(-2\log2)=\frac14.
\]

This is an exact symbolic control, with no numerical sampling. The root proposed this parameter after receiving the reviewer's scope observation; the reviewer checked the algebra separately. No independent-blind status is asserted for this follow-up control.

## Proposed literal and gate

The companion JSON contains the exact old and new literals and the projected whole-source hash. The old literal occurs exactly once. The replacement explicitly identifies the reduced quotient, its correct principal argument, the unreduced coefficient, its unbounded lifted phase and the signed exponential factor. All theorem formulas and proof steps remain valid.

The source-aware reading used lines 173–180, 900–902, 952–978, 986–1047 and 1071–1095 of the exact candidate. The relevant entire source had already been read. The original independent derivation was frozen at `2026-12-07T09:06:08.817185Z`; its Markdown SHA-256 is `293df44ebe465bc5799483c81fe5eca9accbe15d5f1e8adf2ebe5001fa23b6f4` and JSON SHA-256 is `47ed9a24bdd463cf69404b031bed79209665a2d5b400fad359440a03e853623f`.

No mathematical helper was created or run. The file-construction command only checked exact literals, source hashes and report serialization. This proposal is frozen for the root's independent precheck; this reviewer has not edited the candidate.

Frozen: `2026-12-07T09:30:48.691564+00:00`.
