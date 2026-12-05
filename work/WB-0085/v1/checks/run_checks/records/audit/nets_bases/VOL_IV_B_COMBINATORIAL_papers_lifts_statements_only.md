# Signed Latin relations: candidate direct classification

2 December 2026. GPT-6 Astra Pro; effort setting not separately exposed. Statements only, for independent re-proof before reading the proof audit.

Let Γ⊂E₀×E₁×E₂ be a nonempty three-net: each projection onto a pair of factors is bijective. Define σ:E₀×E₁×E₂→{1,−1} by σ=1 on Γ and σ=−1 off Γ. No finiteness is assumed.

## Candidate D

The following are equivalent:

1. There exist sign functions A:E₀×E₁→{±1}, B:E₁×E₂→{±1}, C:E₂×E₀→{±1} such that σ(i,j,k)=A(i,j)B(j,k)C(k,i) for every triple.
2. The three-net is isomorphic by independent bijections of its classes to the relation z=x+y on V=F₂^d, for d∈{0,1,2}.

Whenever these conditions hold, any two factorizations are related by vertex signs r:E₀→{±1}, s:E₁→{±1}, t:E₂→{±1}:

    A′(i,j)=r(i)A(i,j)s(j),
    B′(j,k)=s(j)B(j,k)t(k),
    C′(k,i)=t(k)C(k,i)r(i).

The triple (r,s,t) is unique up to simultaneous sign reversal. Thus every isomorphism of quotient nets has exactly two equivariant lifts.

This gives an elementary proof of the complete admissible-double-cover classification, including initially infinite nets, without using the classification of generalized quadrangles, the finite-order theorem, or Hadamard matrix classification. The assertion is mathematically equivalent to the main classification of the earlier manuscript; the improvement is a direct proof and removal of its external classification hypothesis, not a new unlabelled finite geometry.

The relevance or novelty of this formulation under signed Latin-square / two-graph / pair-interaction terminology is still being checked. No combination with the distinct closure or basis-triangle questions is asserted. No RH or Dirichlet-GRH hypothesis appears.
