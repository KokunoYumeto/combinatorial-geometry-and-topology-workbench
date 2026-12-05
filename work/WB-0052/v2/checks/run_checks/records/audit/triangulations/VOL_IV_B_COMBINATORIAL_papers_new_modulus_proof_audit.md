# Proof audit: arbitrary moduli prime to six

Prepared by GPT-6 Astra Pro on 2 December 2026. A separate reasoning-effort setting is not exposed. This is original audit work and a proposed mathematical strengthening, not the final manuscript. The writer read the prior proofs; this document is therefore **not** an independent blind re-proof. The separate statements-only file is the input intended for such a re-proof.

## Decision and precise novelty boundary

The affine factor in the public simultaneous-triangulations paper can be replaced by V=(Z/mZ)^2 for every positive integer m prime to 6. The prior m=5 example becomes an infinite, explicitly parametrized family, including composite m. The affine genus-one quotients and parallel-product method have earlier precedents; no novelty is claimed for either in isolation. The strengthened assertion concerns their complete displaced-star, centralizer, full-automorphism, subgroup-typing and noncongruence configuration. Priority remains subject to literature review.

The operations paper and the triangulations paper should remain separate unless a new theorem genuinely links their main claims. Sharing dessins, modular actions and Grothendieck's source volume does not supply such a theorem. Their proof inputs and mathematical questions are distinct.

## 1. The fixed level-twelve factor

Write R=Z/12Z and Q=SL_2(R)/{I,-I}. Let P be primitive vectors in R^2 modulo sign. Primitive means the coordinates generate the unit ideal. It does not mean a projective line modulo all units.

CRT gives |SL_2(R)|=|SL_2(Z/4)| |SL_2(F_3)|=48·24=1152. In the first factor the reduction kernel consists of I+2M with tr(M)=0 over F_2, hence has eight elements. Thus |Q|=576. There are 96 primitive vectors and sign acts freely, giving |P|=48. Every primitive vector is the first column of a determinant-one matrix, so Q is transitive. A matrix acting trivially on P must have first and second columns respectively ±e1 and ±e2. Determinant one forces equal signs, and therefore the action is faithful.

The elements X=[[0,-1],[1,0]] and U=[[1,1],[0,1]] generate Q. For a primitive first column (a,c), choose t modulo 12 so a+tc is a unit. Such a t exists by separately avoiding at most one residue modulo 2 and modulo 3. Elementary row operations then reduce to a diagonal matrix diag(v,v^-1). Upper elementary matrices are powers of U, lower ones are X-conjugates, and the identity

    (E12(v) E21(-v^-1) E12(v)) X = diag(v,v^-1)

puts the remaining diagonal in the generated group.

There is a homomorphism psi:Q->Z/6 with psi(X)=3, psi(U)=5 and psi(5I)=0. One construction combines the sign character of SL_2(F_2) acting on its three nonzero vectors with the quotient SL_2(F_3)/Q_8, identifying the latter with Z/3 so that U maps to 2. The quaternion subgroup consists of ±I and the six trace-zero determinant-one matrices; this description establishes normality. Both factors kill the simultaneous sign. The matrix 5I is trivial modulo 2 and is -I modulo 3, so its character vanishes.

## 2. Uniform generation over the ring Z/mZ

Use the matrices A and B and the permutations in the statements-only file. The integral equalities A^3=-I, A^6=B^2=I, BAB=A^-1 and Be1=e1 hold before reduction, and hence modulo every m. Set H*=V semidirect Q, with q acting on V by A^psi(q). Its faithful action is

    (w,q)(u,[v])=(w+A^psi(q)u,[qv]).

The proposed generators are x=(e1,X), r=(0,U); their Q-images generate Q. To recover all translations without dividing by a possibly nonunit field element, let y=xr^3 and M=XU^3. Since psi(M)=0, y has identity linear part and translation e1. Calculation in R gives

    M^2=3M-I,  M^3=8M-3I,  M^6=5I,  M^12=I.

Consequently y^12 is translation by 12e1. Coprimality gcd(m,6)=1 makes 12 invertible modulo m, so a power of y^12 is translation by e1. Conjugation by r gives translation by A^5e1=(0,-1). These two translations generate V as an additive group over Z/mZ. Hence H=<x,r>=H*, with |H|=576m^2. The argument includes m=1, where V is trivial; no claim that A itself then has order six is needed.

The stabilizer of s=(0,[e1]) consists of (0,U^j), so is <r> of order 12. Translations and Q-transitivity give transitivity on S. Faithfulness follows by evaluating at all (0,[v]): a trivial action has zero translation and trivial Q-component. Finally x^2=1; the affine part of xr has linear part A^2 and translation e1, and I+A^2+A^4=0. Together with (XU)^3=-I this gives (xr)^3=1.

## 3. Surface, triangle and automorphism assertions

Use H as the directed-edge set. The involution h->hx reverses a directed edge, and h->hr cycles the twelve directed edges at a vertex. The usual oriented ribbon construction gives a connected orientable closed surface, because x,r generate H and xr has order three. The vertices at the ends of the twelve directed edges from s are

    n_j=(A^(5j)e1,[(j,1)]),  j in Z/12Z.

They are distinct and none equals s, solely from their R-coordinate; the sign cannot change a last coordinate 1 to 1. Direct evaluation gives xrxs=n_-1. Thus the faces through s are exactly {s,n_j,n_(j-1)} and its link is a simple 12-cycle. Transitivity supplies this at every vertex, eliminating loops, repeated edges, repeated face vertices and doubled faces.

An edge has determinant ±1 between representatives of its two P-coordinates. For n_j,n_k that determinant is j-k; therefore two neighbours of s can be adjacent only if j-k=±1. Those are exactly the already constructed link edges. Every graph triangle can be moved to one containing s, so every graph triangle is a face. This is the needed check that graph automorphisms cannot ignore a smaller chosen face set.

The counts now follow from the regular directed-edge action: v=|H|/12=48m^2, e=|H|/2=288m^2, f=|H|/3=192m^2. Thus chi=-48m^2 and genus=24m^2+1.

The involution theta fixes s and x, conjugates r to r^-1, and reverses the link order. It preserves the edge orbit and the face set, and is outside H. The resulting group <H,theta> has 1152m^2 elements. Any automorphism fixing a flag fixes one triangular face pointwise. It fixes the face across each edge, and then propagates across the connected dual graph. Hence flag stabilizers are trivial. The number of flags equals 6f=1152m^2, proving this is the full graph and simplicial automorphism group G0. Its orientation-preserving subgroup is H.

## 4. Centralizer, twist and family

The element lambda=(0,5I) belongs to H, because psi(5I)=0. It is central in G0. A permutation centralizing a transitive group is determined by the image of s, which must be fixed by its stabilizer and in particular by r. Crucially, the determinant of the integral matrix A^5-I is 1. It is invertible over **every** Z/mZ; no field hypothesis is used here. The first coordinate of any r-fixed point therefore vanishes.

For the second coordinate, [(c+d,d)]=[(c,d)]. The positive sign gives d=0 and c a unit, yielding the two classes [e1] and [5e1]. The negative sign imposes 2d=0 and 2c+d=0. The four possibilities have d=0,c=0 or6, or d=6,c=3 or9; none is primitive. Hence Fix(r)={s,lambda s}. Since both 1 and lambda centralize G0, its full permutation centralizer is exactly this pair.

No old edge joins p to lambda p: move p to s; lambda s has P-coordinate [(5,0)], whereas every old neighbour has [(j,1)]. The endpoint twist E1(p,q)<=>E0(p,lambda q) is symmetric because lambda is an involutive old-graph automorphism, and is loop-free by this observation. Its neighbours at s are lambda n_j, with P-coordinate [(5j,5)], disjoint from the old neighbours since 5 is not ±1 modulo 12. Transitivity gives disjoint edge sets everywhere.

For f, the integral B and the R-matrix C=diag(5,1) satisfy

    f^2=1, fxf=lambda x, frf=r^5, ftheta=theta f, flambda=lambda f.

Indeed CXC=5X, CUC=U^5, Be1=e1 and BA^5B=A^-5=A^25. In particular f normalizes H and G0. Also fs=lambda s and fxs=xs, so it sends the old base edge to a new one and, by H-normalization, sends all E0 to E1. It therefore takes the complete three-clique face set to that of E1. This proves every surface assertion for K1, equality of both full automorphism groups and of the oriented groups, and disjointness of face sets.

Any permutation preserving the unordered family either belongs to G0 or becomes such after composing with f. The full family group thus has 2304m^2 elements. Its centre lies in the G0-centralizer, and both 1 and lambda commute with f, so its centre is exactly {1,lambda}.

The endpoint definition gives N1(lambda p)=N0(p). At p=s the common set consists of n_j. The old link has step ±1. The identity fn_j=n_(5j), together with fs=lambda s, gives step ±5 for the new link at lambda s. The comparison transports to all p under H. Finally the two classes of (Z/12Z)^*/{±1} are [1],[5], and 5^2=1; hence the stated central-scalar-to-link-power map is an isomorphism. The common star is at **different** centres; a same-centre assertion is false.

## 5. Typing and congruence

Let U0=<r>, U1=xU0x, T=<lambda>, N=<lambda,x>, B0=TU0. The first two U groups have order 12. Since lambda does not fix s, T meets U0 trivially, so |B0|=24. The distinct commuting involutions x,lambda generate a Klein four group N. This proves the index and square requirements.

An element r^j fixing xs=n0 must have j=0, giving U0 intersect U1=1. The elements of B0 send s into {s,lambda s}; the other two elements of N do not, so B0 intersect N=T. More strongly, lambda^a r^j fixes xs only if a=j=0: a=1 gives last R-coordinate ±5, and a=0 forces j=0. Hence B0 intersect U1=1. The commuting disjoint product U0 T equals B0, and the last intersection makes B0 x U1 multiplication injective. This yields exactly 12·2·12=288 distinct products.

The modular presentation PSL_2(Z)=<X,U | X^2=(XU)^3=1> gives a surjection rho_m to H. Since |r|=12, every cusp width of the normal kernel is 12. If the kernel were congruence, Wohlfahrt's theorem would force it to contain Gamma(12), making H a quotient of the 576-element Q. For m>1, |H|=576m^2 contradicts this. For m=1 rho_1 is the natural level-12 quotient and its kernel is Gamma(12). This gives an internal congruence positive control in the same family.

## 6. Compatible covering tower

If d divides m, reduction V_m->V_d commutes with the integral matrices and induces a surjection H_m->H_d, whose kernel is the additive translation group W=(dZ/mZ)^2. The associated vertex map preserves edges, faces and the maps theta, lambda, f. At a vertex it maps the twelve neighbours n_j(m) bijectively to n_j(d), since their distinct P-coordinates are unchanged. It maps the cyclic link identically, and therefore is locally an isomorphism on the entire triangulated neighbourhood of every vertex. Thus the realization is an unramified covering of closed surfaces.

Each fibre has |W|=(m/d)^2 vertices, and W acts freely and transitively on it by deck transformations. A deck transformation of a connected covering is determined by its value at one point; thus W is the full deck group. The same proof applies to K1, either from the endpoint definition or by conjugating by f. When d=1 the original surface is the standard level-12 Farey triangulation obtained from the quotient of the modular directed-edge action.

## 7. Exact relation to the known genus-one quotients

Let Gamma=PSL_2(Z), and consider the **integral** affine homomorphism to Z^2 semidirect C6 which sends X to (e1,3) and U to (0,5), with 1 in C6 acting by A. The same integral identities establish the modular relations. Its translation subgroup is generated by images of commutators: [x,r] is translation by e1-A^5e1=(1,1), and conjugating that by r gives translation by A^5(1,1)=(1,0). Thus the homomorphism is onto, and Gamma' maps onto Z^2.

The classical modular commutator subgroup Gamma' is free of rank two, so Gamma'/Gamma'' is Z^2. The induced surjective map from this rank-two free abelian group to Z^2 is an isomorphism. Consequently the kernel of the integral affine representation is precisely Gamma''. Reducing its translation coordinates modulo m has kernel Gamma'(m), defined as the inverse image of m(Gamma'/Gamma''). The full rho_m records both this affine representation and the Q representation. The quotient Gamma/Gamma' is already detected by Q through psi, so its kernel is exactly Gamma(12) intersect Gamma'(m), also when m=1.

This is the genus-one isogeny construction in Babei, Fiori and Franc, §3.2.2, combined with the level-12 quotient. It gives a precise comparison to that prior work, rather than merely a resemblance between finite group orders. It should be credited as a familiar affine/abelian-cover input. The contribution proposed here remains the full simultaneous geometric configuration and its uniform persistence under these covers.

## 8. Verification evidence and limits

The independently written program `VOL_IV_B_COMBINATORIAL_papers_triangulation_family_check.py` generates the group from x,r using their affine and R-matrix actions; it does not use |H| to build it. It then builds the entire edge sets, all three-cliques, all vertex links and the subgroup products. Full runs at m=1,5,7,25 pass. The composite modulus m=25 tests the ring generalization. Expected-failure runs at m=2,3 show that the full ambient transitivity and cardinality assertions fail without the coprimality hypothesis. Identity twisting fails edge disjointness, and same-centre common stars fail, as required negative controls.

Computed certificates support but do not replace the analytic full-automorphism, centralizer, arbitrary-m, covering and noncongruence proofs above. The program does not exhaust Sym(S), and it does not claim to do so. No minimality or classification claim follows from the checks. The statements-only file must still undergo a genuinely independent re-proof before promoting this proposal to a final theorem.

## References and exact input locators

Babei, A., Fiori, A., & Franc, C. (2023). Families of φ-congruence subgroups of the modular group. *Mathematika, 69*(4), 1104–1144. https://doi.org/10.1112/mtk.12218 . The opened arXiv source is https://arxiv.org/src/2206.12442 ; §3.1 recalls the rank-two modular commutator group and its abelianization, and §3.2.2 defines Γ′(N) after the change to PSL2(Z) in §3.2.1. Our Γ′(m) is exactly that projective isogeny subgroup. This source is used for attribution; the affine kernel identification above is proved directly.

Hsu, T. (1996). Identifying congruence subgroups of the modular group. *Proceedings of the American Mathematical Society, 124*(5), 1351–1359. https://doi.org/10.1090/S0002-9939-96-03496-X . Definition 2.2 and Theorem 2.3, p.1352, give the level theorem used in §5. Exact opened PDF URL and hash are in the external-source register.

Singerman, D., & Strudwick, J. (2020). The Farey maps modulo n. *Acta Mathematica Universitatis Comenianae, 89*(1), 39–52. https://www.iam.fmph.uniba.sk/amuc/ojs/index.php/amuc/article/view/913 . The primitive-vector and count comparison is in §§3–4, pp.41–43, and the star formula in §6, Theorem 5, pp.44–45. The two erroneous source sentences identified in the literature audit are not used in the proof.

Asciak, K., Conder, M. D. E., Pavlíková, S., & Širáň, J. (2023). Orientable and non-orientable regular maps with given exponent group. *Journal of Algebra, 620*, 519–533. https://doi.org/10.1016/j.jalgebra.2023.01.004 . The opened journal-pre-proof §3, pp.6–7, defines the parallel product by kernel intersection. This supplies context for §7, not its particular centralizer or geometric claims.

Wilson, S. E. (1979). Operators over regular maps. *Pacific Journal of Mathematics, 81*(2), 559–568. https://msp.org/pjm/1979/81-2/pjm-v81-n2-p23-s.pdf . The unit hole operations on pp.560–564 retain the underlying graph, whereas the endpoint twist used here changes its edges.

The public m=5 baseline is `OUR_PAPERS/public/2612.00009v1/a_noncongruence_pair_in_grothendiecks_triangulation_programme.tex`; the supplied held-back v2 has the same mathematical statements and proofs and only changes a literature locator, date and provenance. The source-reading manifest hashes both exact files. No claim is made that the earlier m=5 construction originated in this audit.
