# Finite cap jets determine all lengths

Root derivation, 2 December 2026. GPT-6 Astra Pro; separate reasoning-effort setting not exposed. The statement was sent to the separate conformal worker without this argument. That worker independently returned the same sextic-divisor mechanism before access to this note.

Let kappa = 2g-2+n > 0 and N = 6 kappa + 1. In a common centered coordinate z, normalize the two positive cap coordinates by their derivative: h_j = w_j/w_j'(0) = z + O(z²). The claim is that h_1-h_2=O(z^(N+1)) implies equality of the entire length vectors.

Write P_j for the canonical projective connection and A_j=(1+x_j)/2 at the chosen cap, where x_j=(ell_j/(2 pi))². Locally P_j = Schwarzian(h_j)+A_j(h_j'/h_j)². Every marked double-pole coefficient of either connection is at least 1/2, including cusps.

The jet hypothesis gives Schwarzian(h_2)-Schwarzian(h_1)=O(z^(N-2)) and (h_2'/h_2)²-(h_1'/h_1)²=O(z^(N-2)).

If A_1=A_2, P_2-P_1 is a global section of K_X²(2P), of degree 2 kappa, vanishing to order at least N at the chosen point when expressed as a section of that bundle. Since N>2 kappa, it vanishes. All peripheral coefficients, hence lengths, coincide.

Otherwise put Q=(P_2-P_1)/(A_2-A_1), a meromorphic quadratic differential with poles of order at most two at the marks. Its local coefficient agrees with q=(h_1'/h_1)² up to O(z^(N-2)). On the complement of the zeros and poles of Q, the Schwarzian of a local primitive of sqrt(Q) is Q''/(2Q)-5(Q')²/(8Q²). This defines a projective connection independently of sign and additive integration constants. Therefore

R = Q² P_1 - (1/2)Q Q'' + (5/8)(Q')² - (A_1-1/2)Q³

is a globally defined sextic differential. The displayed polynomial expression extends through zeros of Q and has poles of order at most six at the marks. For q it is identically zero by the Schwarzian chain rule applied to log h_1. Substitution of Q-q=O(z^(N-2)) shows R=O(z^(N-6)) at the chosen mark. Thus R is a section of K_X^6(6P), degree 6 kappa, with a zero of order at least N>6 kappa. It is zero globally.

If Q has a zero of order m>0, the resulting expression for P_1 has double-pole coefficient -m(m+4)/8. This contradicts either holomorphy at an ordinary point or the coefficient >=1/2 at a mark. A simple pole of Q would give coefficient 3/8, also impossible. If Q is holomorphic and nonzero at a mark, P_1 would be holomorphic there, again impossible. Thus Q has precisely a double pole at every mark and has no zeros. Its divisor would have degree -2n, whereas a quadratic differential has degree 4g-4. Equality would force kappa=0, a contradiction.

This establishes the finite-jet assertion. It immediately strengthens full-cap rigidity because equal domains give uniformizing coordinates differing by a phase. It also proves rigidity from scalar-proportional uniformizer germs; it does not identify a germ of an open set with a coordinate germ.

## Linear reconstruction

Fix any reference meromorphic projective connection P_0 with poles at most double at P, for example the complete cuspidal connection. The unknown connection lies in P_0+H^0(X,K_X²(2P)). Given the normalized cap N-jet, solve the finite linear equations

P - Schwarzian(h) - A(h'/h)² = O(z^(N-2))

for this affine-space coordinate and the scalar A. A solution exists for the actual cap. Two solutions would have difference as above. The sextic argument uses only the actual P_1 and its positive peripheral coefficients, so it excludes every nonzero scalar ambiguity even if the second algebraic candidate is not itself known to be canonical. The solution is unique. All lengths are read from the recovered double-pole coefficients. This is exact finite-dimensional linear recovery; it does not provide a numerical conditioning bound.

## Tests to perform

Verify the Schwarzian identity and sextic covariance under a non-Möbius coordinate change; check jet orders with arbitrary formal coefficients; recover explicit three-puncture connections from cap jets; reject low-order truncations that leave positive-dimensional ambiguity; use the unstable two-punctured cylinder, with coordinate h=z for every circumference, as a necessary negative control for stability. The bound N is sufficient, not asserted optimal.
