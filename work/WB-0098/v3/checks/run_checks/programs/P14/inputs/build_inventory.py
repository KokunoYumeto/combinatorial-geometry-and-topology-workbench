"""Build the original, source-located ring-notes audit inventory.

The short-batch assessments below are the checker's own working text, not
extracted source claims. Named long-note units receive new paraphrases.
No proof execution or primary witness reading is inferred from this script.
"""
from pathlib import Path
import csv, json, re, hashlib
from datetime import datetime, timezone

OUT=Path(__file__).resolve().parent
metadata=json.loads((OUT/'VOL_IV_B_COMBINATORIAL_papers_SOURCE_LOCATORS.json').read_text())
man=json.loads((OUT/'reading_manifest.json').read_text())+json.loads((OUT/'cote83_manifest.json').read_text())
byid={m['id']:m for m in man}
rows=[]

def route(text):
    t=text.lower()
    if any(w in t for w in ['stiefel','cohomolog','brauer class','clifford','kummer','b12']):
        return 'geometry of forms / cohomology series'
    if any(w in t for w in ['typescript','documentary','pagination','jury','political leaflet','letter date','council']):
        return 'historical apparatus; not a mathematical theorem'
    if any(w in t for w in ['lambda-split','λ-split','lambda extension','λ-extension','quadral','trialit','n-ality','torsor product','trace cube','four-matrix','three-matrix','azumaya','noncommutative bitorsor']):
        return 'other series: linear algebra / invariant theory / descent'
    if any(w in t for w in ['farey','congruence map','adjoint','modular map','level kernel']):
        return 'ring paper or triangulations; independent adjoint gate preserved'
    return 'ring paper: retain only the precise stated hypotheses'

def add(cote,source,locator,claim,disposition='Targeted mathematical/historical assessment; see claim for exact qualifications.',credit='',ledger='No exact source-item locator match was found; topic overlap is not a novelty verdict.',rid=''):
    rows.append(dict(audit_id=f'RN-{len(rows)+1:04d}',cote=str(cote),source_path=source,source_locator=locator,
                     claim=claim,disposition=disposition,series_route=route(claim),prior_credit=credit,
                     ledger_relation=ledger,reading_manifest_id=rid,checker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
                     evidence_mode='Full note reading followed by targeted assessment; no legacy calculation rerun implied.'))

def short_source(batch):
    ms=[m for m in man if f'/{batch}/' in m['path_in_zip']]
    return '; '.join('source/'+m['path_in_zip'] for m in ms),','.join(m['id'] for m in ms)

# These files contain original assessments from the full reading. Preserve
# explicit mathematical units, with the paired notes and mathnotes as sources.
for cote in ('70','72','78'):
    text=(OUT/f'working_cote{cote}.md').read_text()
    parts=re.split(r'(?m)^## ',text)[1:]
    for part in parts:
        header,body=part.split('\n',1)
        batch=re.search(r'K\d+-\d+',header).group()
        source,rid=short_source(batch)
        if cote=='70':
            paras=[p.strip() for p in body.split('\n\n') if p.strip()]
            for p in paras:
                lead=re.search(r'(?:Distinct mathematical units:|Distinct units:|Distinct claims to inventory are:)',p)
                if lead:
                    pre=p[:lead.start()].strip()
                    if pre:add(cote,source,header,pre,rid=rid)
                    items=p[lead.end():].split(';')
                    for x in items:
                        if x.strip():add(cote,source,header,x.strip().removesuffix('.').removeprefix('and ') + '.',
                                        'Source-located claim unit; evaluated by the accompanying assessment rows for this batch.',rid=rid)
                else:
                    for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])',p):
                        if x.strip():add(cote,source,header,x.strip(),rid=rid)
        else:
            for bullet in re.split(r'(?m)^- ',body)[1:]:
                p=bullet.strip()
                # Each connected paragraph preserves its exact assumptions;
                # breaking equations at decimal points would lose their scope.
                add(cote,source,header,p,rid=rid)

P72='source/'+byid['R01']['path_in_zip']
P83='source/'+byid['R50']['path_in_zip']

def named(cote,source,data,credit='',ledger='No direct long-note item locator in ENTRIES.tsv; compare topic records, not only path strings.'):
    for item in data.strip().split('\n'):
        if not item.strip():continue
        key,claim=item.split('|',1)
        hits=metadata['sources'][source]['locators']['named'].get(key,[])
        loc=key+(' (line '+','.join(hits)+')' if hits else '')
        add(cote,source,loc,claim,credit=credit,ledger=ledger,rid='R01' if cote==72 else 'R50')

named(72,P72,r'''
A01|The parameter scheme D(1+ρt) has multiplication t+s+ρts, identity 0 and inverse −t/(1+ρt); the source's tentative identity 1 confuses the parameter with its multiplicative character.
A02|The Hopf algebra gives a smooth one-dimensional group, additive over ρ=0 and multiplicative where ρ is invertible. This is a known multiplicative-to-additive deformation; the present audit did not independently verify every literature comparison in the old note.
A03|Backward substitution from final coordinate 1 constructs a primitive common fixed vector over every coefficient ring; its initial coordinate is ρ. An affine centre requires ρ to be a unit.
A04|In the recorded chain frame, all commuting linear endomorphisms have the form cI+t wπ; invertibility requires c and c+tρ to be units. Hua 68.1 already proves the exact linear centralizer statement.
A05|For rank at least three, a unit 2-by-2 minor removes the scalar discrepancy in projectively commuting reflection lifts; fppf descent then identifies the projective centralizer with Uρ. This is a proof in the old note beyond the explicit formal scope claimed in Hua 68.1; do not attribute its projective descent to that theorem.
A06|The transpose of wπ acts by ℓ↦ℓ(w)π. The contragredient group action instead uses the inverse transpose; the historical replacement of the terminology is mathematically meaningful.
A07|The line with the sections [1:0] and [1:−ρ] removed is a concrete Uρ torsor, trivialized by [0:1]. Its two deleted sections coalesce on ρ=0, producing an affine line rather than a multiplicative fiber.
A08|On the finite-centre reflection chart the module of invariant quadratic polynomials is free of rank one, normalized by q(a0)=1; the mixed coefficients propagate by β. Polynomial invariance over all algebras, rather than a finite set of rational points, is essential.
A09|The orthogonal subgroup of Uρ is cut out by tσ+t²ρ′σ′=0. The whole group preserves the quadratic polynomial exactly when both coefficients vanish; localization at 1+ρt is injective even with zero divisors. Quadric preservation equals form preservation only after the stated normalization and saturation argument.
A10|The parity half-continuants are formed integrally over Z before specialization. The subgroup equation factors as tσ′(1+ρ′t) in one parity and tσ′(2+ρ′t) in the other; dividing by two after base change would lose characteristic-two fibers.
A11|The old note gives an F2 example with orthogonal subgroup F2[t]/(t²+t) and another with F2[t]/t². These separate a visible nonidentity section from a nonreduced subgroup with only the identity geometric point.
A12|A unit ρ alone does not ensure a fiberwise nonidentity antipodism. In odd characteristic-two dimension the nominal antipodal map can be the identity on the whole projective space; later stronger unit hypotheses exclude the counterexample.
A13|The even-parity binary restriction has two sections separated by a unit determinant under its displayed hypotheses. In the odd characteristic-two case its equation can be a double point; a rational section by itself proves no etaleness.
A14|The source changes the meaning of σ and of primes between the centre and dual calculations. The explicit relation between the two σ conventions must precede any comparison of discriminants.
A15|The printed trigonometric normalization fails an exact substitution. This is an algebraic discrepancy, not an authorization to change the ink to a preferred cosine identity.
A16|Two opposite diagonal reflection lifts give the same projective transformation in rank two. The higher-rank minor argument needs its unit and finite-centre hypotheses and does not itself solve global line-bundle descent.
A17|At a boundary point with ρ=0, the invariant quadratic module can have rank two. This supplies a negative control for extending the normalized rank-one assertion beyond its finite-centre chart.
IS01|Over a field, invariant subspaces are obtained from two explicit flags by the rank-one dichotomy ai∈W or W⊂ker φi. Hua 68.2 already proves the field classification; the old note supplies additional coincidence and count analysis.
IS02|The cancelled early invariant-space draft already contains the forward-propagation mechanism, but its cancellation must be preserved when tracing the final theorem.
IS03|The two flags change labels inside scan080. Correspondence with the final list requires the coordinate spaces, not bare labels.
IS04|The vertical incidence A(i+1)⊂K(i) holds exactly at βi=0. A finite centre does not force that incidence; the old note gives a field counterexample.
IS05|Cross-flag coincidences are controlled by μi=0 together with neighboring zero β parameters, with endpoint modifications. The exact count is 4+2z−c, where z counts zero β entries and c counts such coincidences.
IS06|The general upper bound 2n+4 is attained precisely when all β parameters vanish and all relevant μ parameters are nonzero. Candidate positions must not be counted before checking coincidences.
IS07|For n=2 over F2 with all parameters zero, there are five invariant subspaces. This refutes the literal minimum criterion using only strict interior indices, whose condition is then empty.
IS08|For n≥2 the minimum of four spaces occurs exactly when all β entries are nonzero; rank n=1 has an additional degenerate minimum case. These exceptions are not contained in a single unqualified endpoint sentence.
IS09|When ρ≠0 the common fixed line lies outside the invariant hyperplane, so the claimed finite-centre noncontainment is valid, including endpoints.
IS10|The early irreducibility sentence is crossed out and replaced by a correspondence. Final primary scan083 explicitly includes both ρ≠0 and βi≠0; do not claim that the whole historical source omitted ρ.
IS11|In the characteristic-two reflection specialization the sharper bound is n+3. Counting blocks of zero β entries, endpoint contacts and flag coincidences gives the exact formula; all β entries zero attains the bound.
IS12|The coordinate theorem does not automatically identify the author's projective-category definition. The source incidence conditions and descent data still have to be compared.
E01|Admissible determinant permutations are matchings of a path. A matching of p edges on n vertices contributes (−1)^p 2^(n−2p), and there are binomial(n−p,p) such matchings.
E02|A correct gap parametrization includes the empty matching and the final slack gap. The restricted source parametrization misses valid determinant terms.
E03|Expansion of the tridiagonal determinant gives the continuant recurrence with the terminal values L0=1 and L1=2. This is an all-rank algebraic proof, not an extrapolation from small tables.
E04|The low-degree continuants are controls for argument count and reversal; reversal in arbitrary rank follows by reversing the path, independently of finite computations.
E05|Distinct matching monomials cannot cancel with independent indeterminates, but specializations can identify terms. Modulo two the surviving terms are maximal matchings; odd half-continuants must be defined over Z first.
E06|The centre vector is the tail-continuant sequence with last entry 1. Its scalar ρ is the full continuant, and the affine normalization divides by ρ only on its unit locus.
E07|The quadratic polar matrix has explicit diagonal, adjacent and structural-zero entries. Its full determinant and its restriction to the invariant hyperplane are different quantities and have different signs.
E08|Negating the diagonal-oriented tridiagonal matrix contributes a dimension-dependent determinant sign. The source's negative-diagonal matrix cannot be assigned the positive continuant without that factor.
E09|Dual-basis entries are interval continuants. The endpoint interval j=i already detects the required length shift; this supplies a direct control against an index repair based only on plausibility.
E10|Ordinary polar determinants, parity-normalized discriminants, and translated quadric radii answer different questions. Their exact change of notation is necessary for characteristic-two smoothness.
E11|Four interval continuants satisfy σσ′=β+γρ. The same scalar identity produces rank-one composition defects and a polynomial inverse numerator; prove universally before specializing instead of cancelling a possibly nonunit ρ over the target ring.
E12|The dual numerator vectors remain polynomial before an inverse exists. Their affine normalization needs β invertible, not necessarily σ invertible; their zero locus is detected by the independent coefficients γ and 2γ−σ.
E13|The n=1 and n=2 examples test the full dual construction and isolate an exponent ambiguity. They do not replace the all-rank identities.
E14|The centred projection preserves differences between vertices. A source formula with factor −1/ρ on those differences conflicts with the later coordinate definition.
E15|Translated vertex norms and edge-sum norms agree through the parity identities. A squared homothety ratio is polynomial data; an actual homothety requires the denominator units and a chosen square root after a suitable base change.
E16|Administrative notices and jury lists form documentary observations, not mathematical proof dates.
E17|Council-session counts are historical metadata and do not establish chronology for the mathematical reverse sides.
E18|Attendance lists and line-break alternatives are documentary matters outside the ring theorem.
E19|Physical scan numbers, authorial folio numbers and reused printed numbers require an explicit concordance; do not silently substitute one for another.
B12.1|For q=x²+yz, the even Clifford algebra is explicitly M2 over every ring, and the conic is P1 through [a:c]↦[ac:−a²:c²]. Matrix-unit arguments classify its rank-two right ideals. This split calculation belongs to the geometry-of-forms series and does not prove a general twisted Azumaya descent theorem.
''',credit='Hua (2026), §68 for the named linear/field/pinned/local results; old first-reading note for extensions explicitly distinguished above.',ledger='Topic candidates: E:hua-findings:72-automorphisms-deform-gm-to-ga; E:hua-findings:72-invariant-subspaces-string; E:hua-findings:72-pinned-realisations-over-base; RESEARCH_SA04 quadric/loci/SW entries. Exact first-reading source-item locators absent.')

# Each source-local reading issue gets its own row, without rewriting the witness.
named(72,P72,r'''
E-Q045-margin-a1|The inserted basis-vector name in the marginal pairing conflicts with the stated normalization. Record the algebraic discrepancy and retain the unresolved ink.
E-Q047-identity|The source lower bound p≥1 drops the diagonal determinant term; the empty matching is indispensable and is included later.
E-Q047-gap|The written equality for only the internal gaps omits the last slack gap, already losing one matching when n=3 and p=1.
E-Q049-recurrence|The recurrence must be derived from the exact displayed tridiagonal matrix before comparing the altered normalization.
E-Q049-arity|A continuant subscript and its argument count disagree in the frozen formula; the matrix size fixes the mathematical arity but not the ink.
E-Q049-full-sketch|The schematic polar matrix contains off-band entries incompatible with the stated chain form; the sketch is not a complete reliable matrix definition.
E-Q049-last-exponent|The last power in the monomial determinant prefactor needs comparison with the product of successive basis weights.
E-Q049-tilde-index|The quotient defining the normalized determinant has an index ambiguity; make the source normalization explicit before assigning a reduced discriminant.
E-Q050-product|A displayed normalization omits the product of the β factors required by the weighted determinant.
E-Q050-L4|The source L4 example includes a nonmatching adjacent-edge product. The matching formula identifies the algebraic error without deciding whether it arose from ink or copying.
E-Q050-index-map|The α-to-β index conversion differs from the adjacent recurrence; preserve the alternative and use an explicit substitution to compare.
E-Q050-extra-one|An added final argument 1 changes the arity and value of the continuant; it is not harmless notation.
E-Q050-reversal-subscript|The reversal identity requires the same number of vertices on both sides. A shifted subscript cannot follow from path reversal.
E-Q051-final-square-exponent|The visible last square exponent must be retained separately from the computed parity monomial.
E-Q051-shifted-pair-comma|A comma versus paired index affects the intended maximal-matching term; the combinatorial formula supplies a comparison, not a handwriting verdict.
E-Q053-sigma-arity|The σ expression has the wrong apparent number of β arguments under the current continuant definition.
E-Q053-Gram-sign|The full polar determinant is negative the stated monomial times the tail continuant in this orientation, whereas the invariant-hyperplane determinant uses the full continuant.
E-Q057-sign|The determinant of the negative-oriented pairing matrix differs by (−1)^(n+1) from ρ.
E-Q061-interval-arity|The first dual interval already requires L2 rather than L1. The general interval length is j−i+2 with this endpoint convention.
E-Q061-basis-star|The displayed basis and dual basis live in different modules. Star placement cannot be ignored when comparing the matrix maps.
E-Q069-first-exponent|The two proposed readings α1² and α1 differ by an explicit squared residual in the norm. This favors a mathematical correction without resolving the original glyph.
E-Q071-centered-vertices|The centred-vertex formula must preserve s_i−s_0; the written factor −1/ρ fails that requirement.
E-Q071-a_nminus1-first|Expanding the first a_(n−1) coefficient fixes the sign of the 2β term in its common denominator.
E-Q071-a_nminus1-last|The subsequent occurrence changes the sign of σρ inconsistently with the preceding definition.
E-Q071-t-increment|The final dual-vertex increment has a scaling factor inconsistent with the definition −t_i/β−centre.
E-Q073-zeta-arity|The centre tail index n+i versus n−i is constrained by the endpoint ζ_n=1; keep the witness alternative visible.
E-Q073-sigma-endpoint|The last β index in the σ formula runs beyond the defined parameter range.
E-Q078-midpoint-sign|The final sum/difference formula must be recomputed from the centred vertices and cannot be fixed by moving a sign in an earlier canceled expression.
''',ledger='The 28 E-Q items occur collectively under g1591 in from_the_notes/GAP_FROM_NOTES_20261117.tsv; separate rows here prevent their individual observations from disappearing.')

named(83,P83,r'''
Q01|The late cote83 packet develops λ-extension and Azumaya trace constructions; it does not itself define a level-n polygon or a map to M0,5.
Q02|A principal Farey-map identification with X(n) is conditional on a specific level kernel and marked generators. Its modular-curve interpretation is not an arbitrary-ring realization theorem.
Q03|At level five the ordinary icosahedral counts are 60 darts, 12 vertices, 30 edges and 20 faces. The trace cube has eight vertices and six faces and is a different combinatorial object.
Q04|At composite levels the quotient by the single global subgroup {±I} differs from quotienting by every scalar square root of one. Modulo eight the latter already has four scalars.
Q05|Kernel preservation, extension of an action, and a genuine outer action are distinct claims in the proposed Grothendieck–Teichmüller bridge.
Q06|The historical program explicitly includes arbitrary bases. Field models must therefore be accompanied by flatness, bad-characteristic and descent analysis when used in that program.
Q07|The old note introduces its own strict realization definition using an abstract polytope, projective direct summands, incidence equivalence and flag generation. That editorial definition must not be attributed verbatim to Grothendieck.
Q08|Geometric symmetries act on flags on the left, while adjacency operations act on the right. Their commutation does not identify the two actions.
Q09|Direct-summand subspaces persist under base change, but distinct flags can coincide and new containments can appear. A strict geometric realization needs an explicit specialization convention.
Q10|The universal pinned coefficients and a cosine normalization require a parameter dictionary; partial interpretations do not establish the author's intended global category.
Q11|M0,5, X(5), and a generic four-matrix quotient have dimensions two, one and thirteen respectively. A claimed bridge must specify a locus or a map instead of identifying them by terminology.
Q12|The ten boundary divisors of Mbar0,5 are indexed by two-element subsets; disjoint pairs give fifteen crossings, the Petersen incidence graph. This is a precise comparison target, not a construction from the trace cube.
Q13|The four labels in the trace cube naturally exhibit S4; extending to the full five-point S5 geometry remains additional structure.
Q14|Hua's cote83 modernization VI explicitly supplies the determinant graphs on (F5²−0)/±, their complementary icosahedra and the order-240 pair group. The present audit independently checked the finite edge and triangle counts and the six-direction complementary triple partition in finite_controls.py.
Q15|The groups SL2(F5)/±, each icosahedron's full group, the pair group GL2(F5)/± and its antipodal quotient PGL2(F5) have different roles and orders 60, 120, 240 and 120.
Q16|A blanket rejection of the name biicosahedron for PGL2(F5) is too broad: that group is the antipodal quotient of the pair group, although it is not the full group on twelve vertices.
Q17|A bridge to five-point geometry must provide an equivariant map, a specified geometric locus, and compatibility with forgetting and boundary morphisms.
Q18|Finite A5 models do not settle a profinite centralizer or a level-kernel preservation statement.
E01|Flatness of the quotient makes the left arrow of an extension remain injective under tensor constructions. Replacing a kernel by its image defines a different category.
E02|A chosen splitting is auxiliary unless explicitly included as part of the object. Coordinate parameters depend on that choice.
E03|One change-of-splitting calculation is written in the historical source; the analogous second variation and coherence are separate remaining checks.
E04|A unit candidate appears before associativity, commutativity and coherence are proved. Finding the candidate does not finish the monoidal structure.
E05|A shear sends a split parameter β to β+λc. Consequently invertibility of β is not intrinsic for ordinary extension isomorphisms; the invariant condition in the displayed free model is (β,λ)=R, with further qualifications if a splitting is retained.
E06|For invertible line-bundle ends, scalar inverse formulas must be glued. The resulting descent issue is not resolved by one free coordinate chart.
E07|When the structural scalars vanish, the extra kernel map f0 is not recoverable from the map f. A representing construction must retain both maps.
A01|The full reduced-trace pairing on M2 is perfect over every ring; its matrix-unit Gram determinant is −1. Degeneracy of the trace-zero restriction in characteristic two must not be transferred to the full pairing.
A02|The source uses the same symbol for Tr(XY) and the polar form of the determinant. They differ by Tr(X)Tr(Y), including in characteristic two.
A03|Recovering a rank-four Azumaya multiplication from norm and an orientation is a proposed construction requiring precise assumptions; opposite multiplication reverses orientation when two is invertible.
A04|In characteristic two the adjugate preserves the unit, norm and ordinary volume but is an anti-automorphism. Thus those data alone do not reconstruct multiplication.
A05|The sum of the two opposite triple traces has an integral expression in traces, determinants and pair traces, obtained from the polarized degree-two Cayley–Hamilton identity.
A06|The displayed difference τ′−τ on scan186 has the opposite sign from the following normalization. Resolve the convention before using an orientation formula.
A07|The early factor-of-two orientation trial is revised later. It cannot be combined with the later formula as one consistent convention.
A08|The proposed calibration basis has determinant ±2. It is a basis only after inverting two; an integral identity must instead be proved universally and then specialized.
A09|The source itself abandons a trace-only coefficient ansatz after a counterexample and adds determinants. This is a withdrawn attempt, not an outstanding request to finish the same ansatz.
A10|The polar Gram determinant equals (τ−τ′)², and Σ²−det=4ττ′ gives the corrected integral relation. These are polynomial identities, not an invariant-ring presentation.
A11|The attempted triple-trace product is missing −4cc′c″. Hua's modernization already records that correction; the identity triple exposes it immediately, while characteristic two cannot detect the missing term.
A12|An integral relation among invariant functions does not prove generation, that it is the only relation, or that formation of the invariant ring commutes with every base change.
A13|The old note cites field-level invariant-theory results for the three-matrix presentation. Those results do not alone supply an arbitrary-base presentation; the present audit has not promoted that comparison to a theorem.
A14|In characteristic two two triples can have equal short traces but different ordered triple trace. The discriminant coordinate collapses to Σ and loses this distinction.
A15|A characteristic-two algebra T²−ΣT+Π is etale if Σ is a unit. After scaling it is an Artin–Schreier algebra, so characteristic two does not imply inseparability.
A16|Coefficient permutations, reversal, and the action of an actual permutation of matrices are different operations; the last combines the first two according to permutation parity.
A17|For the formal quadratic algebra, reversal fixes a+bτ precisely when 2b=Σb=0. Reversal invariants can therefore enlarge after specialization.
A18|The affine invariant quotient need not separate nonclosed simultaneous-conjugacy orbits. A scalar triple and a nontrivial unipotent degeneration can have the same invariants without being conjugate.
A19|Polynomial invariance under the algebraic group scheme is different from invariance under the finite group of rational points over a finite field.
A20|The missing term −4cc′c″ vanishes on some bad-characteristic fibers. Agreement of tests there does not establish the integral identity.
A21|For the sign-twisted action, an alternating coefficient β must also satisfy a cocycle equation involving the constant coefficient. Alternation alone is insufficient.
A22|In a free quadratic algebra A⊕Aτ, the subalgebra generated by Δ=2τ−Σ is A+2Aτ, with quotient A/2A. This conclusion is conditional on the specified presentation.
C01|Four trace-zero parts lie in a rank-three module, giving a concrete 4-by-4 Gram determinant relation among the shorter invariants.
C02|The raw Gram determinant has an integral content factor. Its primitive relation retains information at two, but neither a monomial count nor one relation proves that the relation ideal is generated by it.
C03|Generically in characteristic different from two, Gram data leave one orientation choice, giving a degree-two field extension. This refutes the proposed generic degree sixteen, without asserting a globally free rank-two invariant algebra.
C04|Characteristic two changes the word lengths needed in generators of the four-matrix invariant ring; a fourfold trace cannot be removed merely from the characteristic-zero picture.
C05|Grouping two matrices and adjoining three quadratic elements gives an integrality bound of eight module generators. It does not show exact degree eight or freeness.
C06|A required pair-trace coefficient disappears from the next displayed coefficient ring, while another is repeated. The algebraic requirement and the unresolved source index must be recorded separately.
C07|The eight cube vertices encode four triples with their two cyclic orientations; its six faces encode cyclic orders of four labels. Reversal remains visible.
C08|The earlier assertion that edge sums depend only on direction is not maintained by the later twelve-parameter calculation; the source does not explicitly announce the retraction.
C09|Over Z/4, two root pairs can have the same sum and product but differ as sets. Over a disconnected base even etale roots can be permuted componentwise, so coefficients alone do not canonically identify the pairs.
C10|The omitted edge-product polynomial can be obtained by substituting a grouped product into the corrected three-matrix identity. This is an editorial research formula, not a formula written by the author on the blank line.
C11|Twenty-eight variables and thirty-two listed equations do not establish an invariant-ring presentation or independence of the equations.
C12|The last six linear relations have one dependence and rank five; the asserted dependence is correct over the integers.
C13|The full relation lattice and the lattice from the first six rows agree rationally but have index two integrally. Their reductions modulo two therefore have different ranks.
C14|The face-to-edge sum map for the octahedral adjacency graph has kernel the constant two-torsion functions. It is not injective over every ring.
C15|The integral linear relations leave a parity obstruction: the all-ones edge assignment satisfies them but cannot be the sum of integer face values around an odd triangle.
C16|The three pair-sum equations are solvable exactly when the total belongs to 2R; all solutions differ by a common element of R[2]. This is the correct arbitrary-ring replacement for informal half-sums.
C17|The chain of equal quantities on scan213 has common value −δ″ under the later definitions. Changing only one term would not repair the discrepancy.
C18|The old note reports the scan211 determinant as 1024 and its Smith invariants. This audit did not rerun that saved calculation; it is routed as an old calculation with an explicit reproduction task, not certified current output.
C19|For the readable block form on scan219, M=2J−3I gives M²=9I and determinant 512. The alternate uncertain first cell gives 384, so neither reading gives 728; retain the handwriting alternative rather than silently choose the algebraically convenient one.
C20|A ratio of two determinants does not prove that the underlying integral lattices or coordinate maps coincide. An explicit coordinate-change map remains necessary.
C21|The final three direction parameters are sums of opposite quantities. They must not be substituted for each of the six individual quantities without the additional sum/difference data.
C22|A concrete four-matrix tuple gives unequal sums on two edges with the same cube direction. This refutes the unqualified direction-only claim.
X01|The Azumaya/projective-line comparison is a genuine antecedent, but local matrix coordinates do not finish global descent classification.
X02|A trace quotient loses the central μ2 lifting gerbe, so it cannot by itself encode a lifting problem retaining that gerbe.
X03|Determinant-one specialization simplifies the corrected triple-trace polynomial, but does not produce a Grothendieck–Teichmüller action.
X04|The letter Δ denotes different objects in the trace calculation and in the profinite register; notation alone provides no comparison map.
X05|Local coherence of a tensor-like operation is additional to the global pentagon and tower compatibility required in a profinite construction.
T01|The duplicate folio labels preserve separate revisions of reused typescripts; they are documentary witnesses rather than duplicate mathematical pages.
T02|The discovery metaphors in the reused text are historical commentary and do not supply a proof chronology for the mathematics on the reverse side.
T03|The discussion of statement inventories is itself revised; a single version cannot stand for every revision state.
T04|Quoted translated correspondence is an embedded witness and not independent verification of its allegations or surrounding account.
T05|The publication narrative has its own internal chronology, which must be compared with independent correspondence before historical assertions are adopted.
T06|Authorship and publication claims in the reused text require documentary corroboration and are outside the mathematical theorem.
T07|The author's metaphor for mathematical purpose belongs to intellectual history, not to the evidence for the algebraic formulas.
T08|The text's qualification of responsibility should be retained when describing the surrounding historical criticism.
T09|A date on a reused printed page does not date the mathematical writing on its reverse.
R01|The rank numeral on scan190 is a handwriting question; the predicted rank is not a license to rewrite the witness.
R02|The third determinant variable has a reading ambiguity that must be separated from the consistent polynomial convention.
R03|Vertex and edge-like subscripts in the scan205 product are unresolved as ink; the intended source and target of the formula constrain but do not decide them.
R04|A prime may resemble an exponent three; preserve the recorded alternative until the scan settles it.
R05|The possible extra coefficient c in the β′ expression changes the equation and must not be removed from the transcription merely to match a later identity.
R06|A double prime may resemble a small four; comparison with the arithmetic is evidential but not a paleographic proof.
R07|The last pair-trace index in the enlarged coefficient ring has competing readings; the omitted-variable issue remains separate.
R08|The final plus/minus conventions affect pair sums. Reconstruct the stated map before comparing determinants or half-sum formulas.
P01|The packet does not contain a title-only cover or an overall page-count declaration; do not infer one from its modern folder name.
P02|The I bis heading and month inscriptions describe revision stages and must be kept distinct from scan numbering.
P03|Authorial folios and later pencil numbering are separate systems and need a concordance.
P04|An explicit two-page count refers to a letter absent from the packet, not to the number of mathematical leaves.
P05|Titles and internal references on reused sheets are documentary context, not titles of the current algebraic section.
P06|Series-volume numbers and recipient counts are not page counts.
''',credit='Hua cote83 modernization, especially I and VI for the finite icosahedral models and XII for the missing triple-product term; source-local status and prior research-note extensions distinguished per row.',ledger='No direct MPL_83_178-222 item locator in the checked global ledger/from_the_notes tables. Topic overlaps include SA01 trace/Azumaya entries, SA04 A1-f4/A1-f5, and Hua 83 findings; no novelty claim follows from a path search.')

short83={
'01':('scans046,048–062',[
'Pair-projection descriptions of triality or n-ality require explicit nonempty and nondegenerate incidence hypotheses; the empty and singleton cases need their own conventions.',
'The six-point set underlying complementary skew icosahedra is distinct from either twelve-vertex oriented cover. Doubling a local F5 generator changes the cover choice and twice doubling gives antipodism.',
'Primary scan054 corrects the edge identification by choosing an orientation. There is no canonical bijection of unoriented edges of the kind suggested in the earlier trial.',
'The cyclic order-four quotient is initially marked provisional and is later represented by the determinant of GL2(F5)/±. Hua VI already provides this precise identification.',
'The square-symmetry group is said to have order eight, so a nearby literal S5 label is inconsistent. The doubt log retains the numeral reading; do not repair the group name silently.',
'The map a↦a⊗a reaches one square class on each nilpotent line over an odd finite field. Two square classes is not an arbitrary-ring theorem.']),
'02':('scans063–078',[
'The source expressly asks whether the modulus must be prime. A formula valid over F5 is not thereby proved over every Z/n.',
'Primitive square-zero elements over a general base carry image-line and determinant-line data; Picard two-torsion affects whether that line has a global generator.',
'The equation u²=1 defines the group scheme μ2, which can differ from the single global pair ±1 on disconnected rings; Q×Q already separates them.',
'A determinant-one matrix of trace one has cube −I in the displayed convention and can have order six; an order-three statement requires the opposite trace or passage to the projective quotient.',
'The projective invariant δ=tr²/det−4 is not generally unchanged by the proposed extra normalizer multiplication; the explicit diagonal matrix supplies a counterexample.',
'A proposed noncommutative product identity fails for opposite upper and lower unipotents; its hypotheses need to constrain the commutator.',
'Two triples can have the same six shorter projective invariants but different δ of their product. Therefore no function of just those six data can give the proposed seventh invariant in general.',
'The elementary square formula δ(D²)=δ(D)²+4δ(D) is valid and supplies a control independent of the failed three-variable claim.',
'Exactly two triangle completions of an edge needs the appropriate unit and μ2 hypotheses over rings; a field count alone is insufficient.']),
'03':('scans079,081–095',[
'The degree-two Cayley–Hamilton relation has zero on its right side; a displayed one is incompatible with the standard trace and determinant normalization.',
'The span of 1,u,v,uv is closed under multiplication by the polarized Cayley–Hamilton relations. Associativity of a universal multiplication table still needs a proof over the universal coefficient ring.',
'For Q=t²−bb′t+b²c′+b′²c−4cc′, the discriminant is δδ′, the ternary norm half-discriminant is −Q, and the trace Gram determinant of rank three is −2Q under these conventions.',
'The cross-ratio expression ρ−2=(λ−1)²/λ and the equation (2t−bb′)²=δδ′ refer to the correct localized or root locus; they are not identities in unrelated free variables.',
'The fourth trace-table entry must contain t²−2cc′. The shorter t²−cc′ changes the determinant from −Q² and invalidates the intended Azumaya criterion.',
'The sum k[u]+k[v] has a common copy of the unit and is not their direct sum; its natural model is an amalgam along that unit.',
'The Borel/subalgebra criterion and the reduced-discriminant convention are posed without a complete arbitrary-base proof in this segment.']),
'04':('scans096–112',[
'A quadratic algebra with zero discriminant need not be the dual numbers over a nonreduced characteristic-two base; a nonzero nilpotent linear coefficient obstructs the proposed translation.',
'The matrices E12 and tE21 generate M2 exactly when t is a unit; their trace parameter is t and their basis determinant detects this unit condition.',
'Normalizing the line ku means the commutator lies in ku, not that it vanishes. A diagonal matrix and E12 separate those conditions.',
'The trace bilinear form and the norm polar form have rank-dependent sign relations. Their Gram determinants must be compared under one fixed convention.',
'The polarized Cayley–Hamilton relation has a negative mixed term in the standard convention. Its reduction modulo the unit line is alternating, which is a different statement.',
'Coincidence of two zero loci does not determine multiplicities or a unit scalar relating their defining polynomials.',
'The source explicitly questions the equivalence between a subalgebra and an isotropic orthogonal line over a nonreduced base; a field proof does not close that gate.',
'Two quadratic subalgebras share the unit. Their sum has expected rank three, not the rank-four direct sum suggested by a literal notation.',
'The diagonal quadratic algebra gives a secant orthogonal binary form, while dual numbers give a tangent double line; an etale qualifier changes the geometric assertion.']),
'05':('scans113–128',[
'The invariant ρ=λ+λ^−1 classifies a pair only after the stated local conjugacy analysis; at ρ=−2 its automorphism behavior changes and a global torsor can remain nontrivial.',
'The existence of a realization Zariski locally is explicitly questioned. Nontrivial square classes prevent a field-root calculation from proving it in general.',
'The five-parameter realization factors into the two indicated trace roots; over a ring with zero divisors a product equal to zero does not select one branch globally.',
'The degenerate-discriminant cases yield different root algebras, including t(t−1) and t²; they must not be merged into a universal dual-number model.',
'The text itself identifies a circular associativity step in the proposed reconstruction; it remains a proof obligation until a universal multiplication proof is supplied.',
'The unit-amalgamated module must embed as a direct summand in the proposed rank-four algebra; mere rank counting does not prove that assertion.',
'The displayed quotient for the second coordinate has numerator 1−t. A repeated numerator equal to the denominator changes the construction.']),
'06':('scans129–144',[
'The coordinate Azumaya criterion is that the half-discriminant be a unit. Hua already formalizes the universal coordinate algebra and this criterion; intrinsic torsor descent is an additional assertion.',
'The proposed star root uses w=b′u+bv−2uv with norm b²c′+b′²c−4cc′. A small numerical specialization distinguishes this from the two erroneous variants.',
'The root algebra has discriminant δδ′. Conjugating one input sends the root to bb′−t, and conjugating both fixes it.',
'The contracted-product quotient has extra hypotheses, including the ideal condition (2,b,b′)=1; it should not be advertised as an etale torsor for all quadratic algebras.',
'The projection is etale when the relevant input cover is etale, whereas the quotient cover is etale exactly when both inputs are. These are different morphisms.',
'The noncommutative twisted algebra and the ordinary commutative tensor product are different constructions despite sharing the same symbol in nearby pages.',
'The degree of the root line bundle has competing readings. The coordinate formula does not resolve its global twist without tracking transition functions.']),
'07':('scans145–161',[
'For two characteristic-two dual-number inputs, the star root −2uv vanishes; the ordinary etale contracted-product interpretation degenerates.',
'The basis 1,u,v,v−2uv has determinant −2 relative to 1,u,v,uv. It is not a basis when two is not a unit.',
'Associativity and coherence of the proposed product are explicitly desired rather than established; the unit candidate does not close those gates.',
'The displayed affine formula for the involution squares to one once its stated evaluation on t equals two; this elementary check does not imply the entire tensor construction.',
'The map f0 remains separate data even if f is constant. Forgetting it changes the universal property.',
'In characteristic two with all distinguished parameters zero, the many-factor formula vanishes for two or more factors and cannot span the proposed universal object by those images alone.',
'The full extension contains its distinguished fixed line, so it cannot be identified with the entire sign-eigenspace. The kernel is the appropriate candidate.',
'Left exactness of the extension after tensor operations needs the flatness hypothesis separately from the multilinear formulas.']),
'08':('scans162–177',[
'A rank-two quadratic norm with a distinguished unit determines a local quadratic-algebra presentation; global line-bundle gluing remains part of the construction.',
'In characteristic two an ambient involution may be the identity. Stability of a quadratic divisor under it does not prove that it induces the canonical algebra conjugation.',
'The parameter ζ changes the constant term with a sign convention; the translation rule must be derived from that convention before comparing charts.',
'The mixed norm coefficient C=b2²c1+b1²c2−4c1c2 has the product discriminant; if ci=xi(bi−xi), then C=s(b1b2−s) for the stated mixed root s.',
'The proposed object Q(A) has not yet been equipped with the involution needed to state the requested star-product isomorphism; that compatibility is initially undefined.',
'The λ-splitting equivalence uses u=λI−πε and its restriction to the kernel. These explicit maps supply the free coordinate comparison, not a blanket global classification.',
'The many-input universal property keeps both f and f0 and relates them on the kernel by λ^(n−1). No leading zero in the written sequence means no injectivity assertion has been established.']),
'09':('scans003–016',[
'Over F4 the trace-one determinant fibers have sizes 20,20,12,12. Hua cote83 I already records the twelve-matrix icosahedron; the present audit reran an original enumeration with determinant t+1.',
'An irreducible trace-one matrix generates F16 and has order fifteen; its projective centralizer is cyclic of order five, acting on the other ten matrices in two five-element orbits.',
'The trace-product classes of sizes 1,1,5,5 distinguish the vertex, its antipode, edges and coedges. Translation U↦U+I is antipodism; this is prior Hua I material.',
'The chosen conjugate v0 has a trace-label discrepancy α versus α′. The final graph may use either complementary convention, but the handwriting must be preserved.',
'The pair partition is 66=6+30+30 and the triple partition is 220=20+20+60+60+60. These count different orbit types and should not be conflated.',
'The polarized adjugate identity is valid for arbitrary two-by-two matrices and supplies the trace calculations; a missing trace-product term changes the determinant formula.']),
'10':('scans019–031',[
'The braid-group calculations involve a central square and several purported generating pairs. Abelianization distinguishes pairs that cannot generate, independently of finite matrix images.',
'The displayed big-cell matrix factorization requires a diagonal entry or 1+αβ to be a unit; the boundary αβ=−1 is a separate chart.',
'The final entry in a cubic matrix product is one, not the displayed two, under the preceding factors.',
'The lower-unipotent parameter transforms by λ′². Replacing it by λ′^−2 fails even for λ′=2 over Q.',
'A conjugation formula must contain the inverse unless the notation denotes an action. Do not repair a product string before checking that convention.',
'Invertibility of a matrix does not imply that the product of its off-diagonal entries is a unit; the identity matrix is a direct negative control.',
'There are exactly two torus character automorphisms only over a connected base. On a disconnected base inversion can be chosen componentwise.',
'Reused leaves from cote79 preserve another revision of the calculations; they are not evidence of missing intervening pages.']),
'11':('scans032–045',[
'Conjugation of the lower unipotent subgroup remains a lower-subgroup statement with the indicated labels; the transporter formula must track source and target.',
'The antidiagonal transporter and the braid-recovery formulas require the specified parameters to be units.',
'The three-coordinate additive construction is an exact-kernel construction; a categorical equivalence additionally requires the morphism comparison.',
'The noncommutative bitorsor analogue is proposed without a completed proof and belongs to the separate nets/torsors work.',
'Pair-projection axioms for a triple do not imply the corresponding condition for four objects; three independent coordinates with their sum give a counterexample.',
'The scalar cross-ratio involutions satisfy the expected S3 relations only on the unit domain for λ and 1−λ. Sufficiency of all twenty-four relations for a quadrality is still a stated verification request.']),
'12':('scans178–192',[
'This batch duplicates the long-note λ-extension and triple-trace questions; its independent locators are retained here and linked to E01–E07 and A01–A22 rather than treated as new theorems.',
'The full trace pairing stays perfect in characteristic two, while the trace-zero restriction can degenerate. The ordinary-volume reconstruction fails there by the adjugate counterexample.',
'The missing term −4cc′c″ in the triple-trace product is already corrected in Hua XII; the invariant-ring presentation over every base is still a separate gate.']),
'13':('scans193–208',[
'The primitive Gram relation, generic degree-two orientation field, and characteristic-two fourfold trace issues are distinct claims; the source proposed rank sixteen and did not prove a presentation.',
'The cube’s final six linear equations have one dependence. Counts of twenty-eight variables and thirty-two equations neither prove independence nor identify the invariant scheme.',
'The old note supplies an edge-product substitution formula from the corrected triple-trace identity; the author leaves that line unfinished.']),
'14':('scans209–222',[
'The scan211 four cofactor values have alternating sum 1024. This audit did not rerun the old Smith-normal-form computation and does not treat its saved output as fresh certification.',
'The readable block form on scan219 gives determinant 512, while the alternate uncertain cell gives 384. The source value 728 is incompatible with either; the scan, not the desired number, must decide the cell.',
'The formulas at scans217 and221 imply a positive pair sum 2(μ+ν) in the stated convention; a negative expanded expression is a separate reading or sign question.',
'The arbitrary-ring half-sum obstruction and the constant two-torsion kernel belong to the integral trace-cube calculation, not to affine-incidence rigidity.'])
}
for batchnum,(loc,claims) in short83.items():
    source,rid=short_source('K83-'+batchnum)
    for claim in claims:add(83,source,'K83-'+batchnum+' '+loc,claim,rid=rid)

# Final primary corrections override earlier provisional working assessments.
add(72,'source/his_text/72/72_scan083.tex','scan083, opening irreducibility proposition',
    'The final primary source explicitly requires ρ≠0 and every βi≠0; the crossed-out sentence on scan081 also has both conditions. The earlier working_cote72 blanket statement that Hua repaired a missing ρ is superseded. Any attribution of an omission must identify the particular different clause rather than the historical source as a whole.',
    'Primary checked; this row supersedes the earlier provisional batch wording.',
    'Hua 68.3 gives the precise field theorem; Grothendieck scan083 already states this condition.',rid='R28,R29')

add(83,'external/ring_notes/hua83.modern.tex','I, lines377–473; VI, lines840–925',
    'The F4 matrix model and the determinant-pair model over F5 are present in Hua’s public modernization of cote83. They are distinct from the universal integral model and F5 direction theorem in the published §66.',
    'Primary literature checked directly in this audit; exact historical credit required.',
    'Hua (2026), cote83 modernization I and VI; Grothendieck cote83 archival pp2–15 and52–60; published Hua §66.',rid='R50,R67,R68')

# Cross-reference source-ordered duplicate records to the canonical audited
# claims, preserving every named item's locator without copying its prose.
canon72={r['source_locator'].split()[0]:r['audit_id'] for r in rows if r['source_path']==P72}
mapped={
'N035.1':'A08','N036.1':'A16','N036.2':'A15','N037.1':'A04','N038.1':'A01','N038.2':'A01','N038.3':'A04','N039.1':'A05','N039.2':'A06','N040.1':'A07','N040.2':'A09','N041.1':'A11','N042.1':'A10','N042.2':'A09','N043.1':'A12','N043.2':'A09',
'N045.1':'A08','N046.1':'E03','N046.2':'E-Q049-full-sketch','N047.1':'E01','N047.2':'E02','N048.1':'A03','N048.2':'A09','N049.1':'E05','N049.2':'E-Q049-arity','N050.1':'E04','N051.1':'E05','N051.2':'E-Q051-final-square-exponent','N052.1':'E06','N052.2':'A14','N053.1':'E10','N053.2':'A14','N053.3':'E-Q053-Gram-sign','N054.1':'A12','N054.2':'A12','N054.3':'A13','N055.1':'A13','N055.2':'A16','N057.1':'E08','N058.1':'IS02','N059.1':'A04','N061.1':'E11','N061.2':'A10','N063.1':'E11','N063.2':'E11','N063.3':'E12','N065.1':'E12','N065.2':'E12','N065.3':'E12','N067.1':'E11','N067.2':'E12','N069.1':'E13','N069.2':'E-Q069-first-exponent','N071.1':'E14','N071.2':'E-Q071-centered-vertices','N071.3':'E-Q071-t-increment','N073.1':'E14','N073.2':'A08','N074.1':'A16','N074.2':'A04','N075.1':'E15','N075.2':'E10','N075.3':'A08','N075.4':'B12.1','N076.1':'A16','N076.2':'A16','N077.1':'IS12','N077.2':'A08','N078.1':'E15','N078.2':'E15',
'F01':'A08','F02':'A09','F03':'E03','F04':'E01','F05':'A09','F06':'E12','F07':'E11','F08':'E11','F09':'A08','F10':'IS05','F11':'A10'}
for key,target in mapped.items():
    hits=metadata['sources'][P72]['locators']['header'].get(key,[])
    targetrow=next(r for r in rows if r['audit_id']==canon72[target])
    add(72,P72,key+' (line '+','.join(hits)+')',
        'Source-ordered recurrence of the audited observation: '+targetrow['claim'],
        'Cross-reference '+targetrow['audit_id']+'; retains this separate source locator and its documentary state.',
        targetrow['prior_credit'],'The from_the_notes tables group many N/F items; this row preserves the exact item.',rid='R01')

for i,target in enumerate(['E01','E03','E04','E04','A11','A08','A09','A08','A09','A12','C01','C03','C05','C10'],1):
    key=f'S{i:02d}'
    hits=metadata['sources'][P83]['locators']['table'].get(key,[])
    targets=[r for r in rows if r['source_path']==P83 and r['source_locator'].split()[0]==target]
    add(83,P83,key+' (line '+','.join(hits)+')',
        'Explicit authorial check/question, withdrawal, or unfinished formula associated with '+target+': '+targets[0]['claim'],
        'Preserve the historical question status; see the named analytical row for its exact mathematical resolution or remaining gate.',rid='R50')

# Additional source-definition and old-proof exposure records, separate from
# the new independent adjoint work owned by root.
add(72,P72,'definition table BD1–BD10, lines239–257',
    'The projective definition requires a module, hyperplane, strict pseudo-reflections, flag conditions and chosen pinning maps. A line-incidence sign and a D0/L0 normalization conflict must be resolved; a coordinate normal form does not establish an arbitrary-base categorical equivalence.',
    'Historical definition comparison retained; do not identify the strong pinned functor with the weak point-line-plane incidence axioms.',rid='R01')
add(72,P72,'old bridge section, lines328–647',
    'The old note contains finite adjoint examples and marked Farey-map calculations. They were read as part of the mandated whole-note audit. They are prior work, not a current independent proof, and their proof details were not transmitted to root during its new adjoint independence gate.',
    'Exposure recorded; no new adjoint proof audit inspected and no legacy script rerun.',
    'Old first-reading note, independently dated before the current manuscript task.',rid='R01')
add(72,P72,'IS proof and finite computation appendix, lines2053–2289',
    'The old appendix proves the two-flag classification and gives a saved enumeration of field examples. The proof was read and assessed; the old enumeration was not rerun in this audit.',
    'Do not describe saved finite output as a current check; field classification has Hua 68.2 prior credit.',rid='R01')

named(72,P72,r'''
N043.2|For the specified zero coefficient, an invertible parameter section forces the other coefficient to vanish; D(t(1+ρt)) supplies a smooth surjective fppf cover with such a section. Over F2 with ρ=1 it need not have an F2 point, so this construction does not prove Zariski-local section existence on the original base.
N046.2|The question mark under the final diagonal coefficient is retained separately from the readable matrix entry. A calculation with the literal matrix cannot resolve whether that question mark proposes another entry.
N048.2|The question-marked centre pairing is evaluated later on the same sheet. Its final relation follows from pairing with each basis vector; record the local resolution instead of leaving the whole calculation open.
N054.2|The historical fixed-locus statement has a characteristic-two identity exception. In that case the projective map fixes the entire ambient space, not merely the designated hyperplane.
N055.2|The source abandons one attempted geometric reconstruction and later reformulates it. A canceled orthogonality argument is not part of the proof of the later projective equivalence.
N059.1|The universal chain-pairing table supplies the coordinate model. Its formal construction does not prove equivalence with every weak geometric incidence realization.
N063.3|An orthogonality attempt for one dual vector is canceled and a new numerator vector is introduced. Their labels and endpoint conditions cannot be merged.
N065.1|The dual cumulative-vertex pairing has a triangular zero region and diagonal ones. An uncertain endpoint label must be kept separate from that computed table.
N074.1|The literal condition Li⊂H(i+1) forces a′(i+1)(ai)=0, contradicting the unit normalization 1. Scan076 gives the nonincidence version; the contradiction is mathematical even before choosing an ink correction.
N074.2|Pinning consists of specified evaluation and tensor maps, beginning with a basis of a rank-one line and propagated through unit pairings. It is not merely the existence of an unlabelled orbit point.
N075.2|The author deletes affine and inserts projectively in the smoothness assertion. The homogeneous closure therefore needs the additional radius/discriminant unit condition; the affine and projective loci must be stated separately.
N075.3|The marginal question asks whether one orthogonality condition implies the others and is attached to revisions of the chosen line. Its exact implication is not established by a normalized coordinate example.
N075.4|The displayed pin line D0 may be isotropic; the note exhibits a split rank-three example where its quadratic form vanishes identically. Thus that line has no section of quadratic value one. The earlier correction to L0 and scan076's explicit isotropic warning are essential.
N076.2|Rescaling a norm-one vector acts through μ2, whereas tensoring the entire module by a line bundle changes its projective lift. These are distinct ambiguities and require distinct descent data.
N080–081|The exact invariant-space count, its endpoint exceptions and the characteristic-two bound are separate consequences of the two-flag list. Primary scan081 states both the maximum criterion and a minimum criterion with an uncertain strict boundary index; the old note's F2 example tests the latter literal version.
O01|Identifying an intended level marking requires its dedicated source dossier; the coordinate parameters in cote72 alone do not name a canonical congruence kernel.
O02|The characteristic-two endpoint must be compared with the continuing source proposition and the precise formal theorem, rather than a truncated draft statement.
O03|The linear, projective and group-scheme centralizer statements have different formalization scopes; record what Hua's theorem actually proves before giving credit for the extensions.
O04|The source's discriminant notation changes before the next definition. Compare the actual bilinear matrices and parity normalizations instead of treating a repeated symbol as the same invariant.
''',ledger='Source-ordered items already grouped in the from_the_notes tables; explicit supplementary rows retain observations not exhausted by the broader canonical cross-references.')

for key,claim in [
('BD.1','The local realization data are marked rank-one operators, direction lines, fixed hyperplanes and a pin; their coordinate maps preserve base change under the stated freeness hypotheses.'),
('BD.2','On the finite-centre locus, translation and projection give an explicit equivariant coordinate isomorphism with inverse addition; this explains removal of the extra affine coordinate.'),
('BD.3','The source line-in-hyperplane condition contradicts the displayed unit pairing and must be reconciled with the later nonincidence condition before the definition is quoted.'),
('BD.4','The projective-category equivalence includes tensor-line ambiguity and descent; the split conic calculation does not prove its arbitrary-base form.'),
('BD.5','An earlier invariant-conic uniqueness claim is doubted, while the later finite-centre formulation has explicit hypotheses. Preserve that progression rather than erase the early doubt.'),
('BD.6','The old first-reading note constructs a marked modular comparison for an explicit parameter specialization; its existence does not identify that specialization with an unspecified historical level family.'),
('BD.7','The old note computes a composite-level central kernel. It is prior work and has not been used as a new independent adjoint proof in this audit.'),
('BD.8','The old note distinguishes a labelled primitive-column vertex set, a nilpotent-vector image and a projective-conic image. Their fibers belong to the separate old bridge calculation, not a new verification here.'),
('BD.9','The historical group law and pinned-line torsor are relevant to the centralizer theorem; the old notes status labels predate Hua’s current precise theorems and must be updated by direct comparison.'),
('BD.10','Saved finite enumerations in the old note have specified levels and input matrices; none was rerun by this audit. Only the original F4/F5 controls in this directory are current executions.')]:
    hit=metadata['sources'][P72]['locators']['bold'].get(key,[])
    add(72,P72,key+' (line '+','.join(hit)+')',claim,
        'Separate historical/definition observation; no new adjoint proof claim.',rid='R01')

ledger=metadata['ledger_topic_candidates']
matched=[]
for r in ledger:
    eid=r.get('eid','')
    if (eid.startswith('E:RESEARCH_SA04:') or
        (eid.startswith('E:hua-findings:') and any(':'+c+'-' in eid for c in ('70','72','78','83'))) or
        any(k in eid for k in ('regular_polyhedra','polygon_period'))):
        matched.append({k:r.get(k,'') for k in ('eid','kind','statement_at','also_at','proof_at','date')})
(OUT/'ledger_topic_candidates.json').write_text(json.dumps(matched,ensure_ascii=False,indent=2)+'\n')

# Cote83's late algebra must not drift into the affine-incidence paper merely
# because a prose paragraph happens not to contain a routing keyword.
for r in rows:
    if r['cote']!='83':continue
    key=r['source_locator'].split()[0]
    if r['source_path']==P83:
        if re.match(r'^[EACXRS]\d',key):
            r['series_route']='other series: Azumaya algebras / invariant theory / tensor constructions'
        elif re.match(r'^[TP]\d',key):
            r['series_route']='historical apparatus; not a mathematical theorem'
        elif key in {'Q01','Q02','Q04','Q05','Q11','Q12','Q13','Q17','Q18'}:
            r['series_route']='other series: triangulations / modular maps / profinite comparison'
    elif any('/K83-'+str(i).zfill(2)+'/' in r['source_path'] for i in list(range(3,9))+[12,13,14]):
        r['series_route']='other series: Azumaya algebras / invariant theory / tensor constructions'
    elif any('/K83-'+str(i).zfill(2)+'/' in r['source_path'] for i in [10,11]):
        r['series_route']='other series: elementary matrix operations / nets / cross-ratios'

fields=list(rows[0])
with (OUT/'claim_inventory.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
(OUT/'claim_inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')

counts={c:sum(r['cote']==c for r in rows) for c in ('70','72','78','83')}
summary={'created_utc':metadata['inventory_reference_utc'],'checker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
         'effort_setting':'not separately exposed','inventory_rows':len(rows),'rows_by_cote':counts,
         'read_files':len(man),'read_words':sum(m['actual_words'] for m in man),
         'all_manifests_report_full_read':all('full' in m['read_status'] for m in man),
         'legacy_scripts_executed':False,'original_current_control':'finite_controls.py (F4 and F5 only)',
         'ledger_comparison':'Exact source-item locators plus named topic candidates; a missing path is not a novelty claim.',
         'independence':'Targeted historical/math audit; no claim to being an uninvolved referee. New adjoint proof audit was not inspected.'}
(OUT/'inventory_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,indent=2))
