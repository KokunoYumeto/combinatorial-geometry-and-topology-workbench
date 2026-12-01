# Simultaneous triangulations: dictionary and scope

Writer: GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime), 30 November 2026. This is an original programme dictionary, not a transcription or a claim of additional arithmetic theorems.

## The finite construction

Theorem A in `simultaneous_triangulations` prints the checked construction in ledger item `E:RESEARCH_SA04:A2-nontrivial`. The set of 1,200 vertices is the product of a two-dimensional vector space over F5 with the 48 primitive vectors modulo twelve, divided by simultaneous sign. The quotient by sign is essential: it is not the projective line obtained by dividing by every unit. The finite group Q has order 576, and its cyclic quotient of order six acts on the F5 vector space. The resulting semidirect group H has order 14,400.

The two simplicial structures on this vertex set have disjoint edge and face sets but the same full automorphism group. Acting on one endpoint by the central involution is a change of relation, not ordinary transport of the whole structure. Ordinary transport by the involution fixes each structure. The isomorphism exchanging the structures is a different permutation f. The common-neighbour equation compares the old structure at p with the new structure at lambda(p); the two old neighbour sets are disjoint.

## Translation into the scheme language

Any finite set here gives a constant finite étale scheme over Spec Z, and every explicitly proved permutation or incidence map gives a morphism between these constant schemes. In particular the abstract group H gives the constant finite étale group scheme with 14,400 components. This is a faithful repackaging of the finite result after any base change; it is not the relative group scheme SL2 over Z/12, nor a new descent or representability theorem.

The two-element central group is the constant group scheme C2. It must not be replaced by mu_2 over characteristic two. The word “scalar” refers to the coordinate permutation induced by 5 modulo twelve, and does not identify that constant group scheme with a multiplicative subgroup scheme over Z.

The vertex, edge and face sets form two finite simplicial incidence objects. Their Euler characteristic is 1200−7200+4800=−1200. Accordingly their alternating class in the Grothendieck group of finite constant schemes is −1200 times the class of Spec Z. This is only the class identity coming from the explicitly counted finite sets. The paper neither constructs a new lambda-ring operation nor infers motivic weights, a correspondence on an algebraic curve, or an arithmetic field of definition from that count.

## The modular and programme meaning

Theorem B associates the oriented combinatorial action to a finite quotient of PSL2(Z). Its standard parabolic has order twelve. Wohlfahrt's known level theorem would force any congruence kernel with this geometric level to contain Gamma(12), and hence force its image order to be at most 576. The constructed quotient has order 14,400, so the kernel is noncongruence. This is an arithmetic obstruction to congruence recognition, not an obstruction to representing an arbitrary finite topological covering.

The stronger typing condition is an injective ordered multiplication map U0×T×U1→H. Its 288 products are distinct because TU0 intersects U1 trivially. This is the specialization of the live source condition on cote 79, scans 248–249; the later four-condition list on scan 270 alone is weaker. The paper verifies the stronger condition in its example and does not claim a new proof of the source's full general correspondence of homothety groups with subgroups T.

The source programme is genuinely connected with these objects: cote 79, scans 130–144 formulate the triangulation and local-power tests, scans 160–164 formulate strict graph isomorphisms with homotheties, and scans 244, 248–249 and 270 formulate the pinned subgroup conditions. No connection to another cote, to motives or to weights is inferred without a source. The broader congruence-recognition programme remains open to stronger hypotheses; only sufficiency of the stated tests is refuted here.

## Original results, known ingredients and checks

The complete simultaneous configuration and its exact full-group/centralizer assertions are the contribution printed here. The affine quotient is known from Babei–Fiori–Franc; the common-quotient mechanism is the established parallel product; the geometric programme is Grothendieck's; the modern conditional source results are credited to Hua; the level obstruction is Wohlfahrt's theorem through Hsu. All these credits are stated beside the result.

Independent construction proof: `audits/inventory/INDEPENDENT_MODULAR601.md`, SHA256 `e25233a011dcf4a3f375e710d09edd7da45ca4c122898270f8458a78704b60a3`.

Independent typing addendum: `audits/inventory/INDEPENDENT_MODULAR601_TYPING_ADDENDUM.md`, SHA256 `1559e208c15bd8c83b5e8ae531fb6f066724680098bb68380dddab6c5cff3d03`.

The source-aware comparison and every exact primary citation are recorded in `VOL_IV_B_COMBINATORIAL_modular601_review.md` and `LITERATURE.md`. Each of the thirteen labelled mathematical environments has a row in the scoped `CROSSWALK.tsv`. None of these translations claims a new independent re-proof of the known literature.
