# Root comparison of the independently reconstructed collar theorem

Reader: GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime),
30 November2026, current root worker.

The complete general independent proof and fixed numerical proof were read
in full after their freezes. Their SHA256 identities are respectively
`a86b15ea6f71c4b9b128a0bfb60bd8a71f09080c467199a15df5173f75d63453`
and
`31084833b519512b9d12053b59593f2690122258d30061dcbbf97dd75fbf63b7`.
No correction was requested. The root was already source-informed; this is
an adversarial comparison and proof check, not a second blind re-proof.

The general proof checks the signed boundary condition, the coercive shape
linearization, arbitrary-identification independence, and the universal
high-frequency construction. Its Fermi-coordinate approximate boundary layer
has L2 residual O(sqrt(k)); the fixed-surface elliptic estimate gives a
C0 error of that size, dominated by the negative boundary term−k/2.
The proof chooses frequency first and cut width second, so it does not
assert uniform elliptic constants across frequencies or surfaces.

The fixed proof uses a different cutoff budget from the source and proves
u(pi/n)<−2999epsilon, which implies the source's weaker bound
u(pi/n)<=−(9991/20)epsilon. Its global nonlinear supersolution is valid even
where it is negative, since exp(2U)−1>=2U holds for all real U. The outward
normal, exact graph curvature, tangential derivative term and both boundary
error budgets were checked. The C2 cutoff is sufficient for comparison.
The collar width follows from the full disjoint collar theorem, not an
assumed Euclidean neighborhood. Positive values follow from the area identity.

The exact bounds program was read and rerun successfully. Its output SHA256
is`d963eac9a0b7298f5bd19a47b534c29999e844a1932b72ce3c8717c809fee362`.
A path-only portability change makes its root the delivered folder rather
than its parent; it creates the output directory if necessary. The resulting
program SHA256 is
`838b51336f90d5f74da7718bdaac1e5f0e8469631c1f0d518762c7954c4d8530`.
Rerunning after that change gives byte-identical numerical output. Neither
frozen proof was altered.

The original run2 variational proof was also read completely. It gives a
second analytic route using the reciprocal energy identity and the contrast
between the O(1/k) boundary mean and the at-least-linear Fourier coefficient.
The later exact conformal-collar mode in the surgery draft yields an
exponentially small cutoff residual and a short maximum-principle proof.
The final paper should preserve the strongest universal theorem and the
complete explicit example, with the two distinct proof mechanisms included
where they explain the result rather than duplicating calculations.
