from pathlib import Path
import csv,json
HERE=Path(__file__).resolve().parent
folder=Path('source/notes/reading_passes/from_the_notes')
metadata=json.loads((HERE/'VOL_IV_B_COMBINATORIAL_papers_SOURCE_LOCATORS.json').read_text())
rows=json.loads((HERE/'supplemental_rows.json').read_text())
rows=[r for r in rows if not r['id'].startswith('TABLE:')]
assess={
'Q401':('The real-locus difference has a sign issue, not a component-count failure.','Conjugation minus identity sends x+iy to -2iy. Reversing subtraction changes the sign, while lattice membership and the two-component count remain unchanged. See N03:E18,E24.'),
'Q402':('An incomplete convolution draft is not by itself a false assertion.','Keep the historical drafting status. The actual level-set issue is treated with all hypotheses in N01:R15–R19.'),
'Q403':('The overwritten set/selector symbol needs a type-aware reading.','The proof needs epsilon(x) in E(y), hence epsilon(y) at most epsilon(x). This requirement does not decide the written E/epsilon. See N01:G21–G24.'),
'Q404':('The game convention permits neutral terminals as well as infinite neutral plays.','Disjoint terminal winner sets need not exhaust all terminal positions. The safety-game partition must retain that convention; see N01:G10–G11,G26–G27.'),
'Q405':('The determinant diagram remains a set of independent arrow and object reading issues.','The invariant mathematical assertion is complement independence under a block shear. See N04:D02–D03. No guessed diagram is entered as a primary-text correction.'),
'Q877':('Distinguishing bank sewing from slit-tip sewing is an editorial mathematical distinction.','The heading does not allege a specific false sentence. The separate local models and regularity gates are analyzed in N03:S07–S11.'),
'Q878':('The fundamental-group comparison is posed as a question in the primary source.','The graph theorem proves the fixed-component fiber homotopy equivalence. It does not settle the full varying groupoid or special-Teichmueller presentation; see N03:B06–B12.'),
'Q879':('The exponential marginal-slip heading has a wrong or uninformative scan locator.','The full long-note context identifies exp(1)=0 versus log(1)=0 at scan036, rather than scan048. See N04:E01. This resolves the earlier table inability to locate the truncated heading without inventing a change to the games page.'),
'Q1589':('The invariant-metric sentence is explicitly marked for verification.','For a nontrivial rotation about the given pole pair, invariant Hermitian forms are diagonal and hence invariant under the full circle. Their positive diagonal-entry ratio parametrizes the equatorial orbit. This supplies the elementary argument in N02:N33.'),
'Q1590':('The invariant-metric passage belongs to scan033, not the nearby flat-metric scan029.','Retain the corrected locator and the doubtful connective independently. The mathematical verification is N02:N33; no fault is inferred from the verification flag.'),
'Q1591':('A verification marker is not an assertion that the associated claim is false.','The exact rotation-invariance claim is checked in N02:N33. This repeated marker is cross-linked rather than counted as an additional theorem.'),
'Q1592':('Terminal initiative conventions were revised between game drafts.','The inserted restriction to nonterminals makes payoff base cases independent. See N01:G01 and N04:G01; neither convention is called an error solely because it differs from another draft.'),
'Q1593':('The return-to-start case is handled by the written revision.','The two cases separate absence and existence of a compatible return path. The row should not be used to accuse an omitted return case; see N01:G04.'),
'Q1594':('The finite-group construction only refutes level-set closure when the cardinality condition is absent.','The full construction S={translates of (delta+1)^n} on Z/3 is convolution and translation closed and lacks the full-set indicator. With the every-cardinality and peak hypotheses, the level-set claim follows by equal-size maximal intersections. See N01:R15–R16; do not transfer the counterexample to the stronger statement.'),
'Q1595':('A globally locally nilpotent ring derivation need not satisfy the sheaf-local hypothesis.','Differentiation on Q[t] fails local nilpotence on t^{-1}, so it does not refute the stalkwise statement. Polynomial units prove the reduction claim under the actual local hypothesis. See N04:E11 and N24:R44.3.'),
'Q1596':('The literal bound on all differential operators is false on a reduced polynomial algebra.','Q[t] has zero nilradical and nonzero operators (d/dt)^m of arbitrary order. A bound for automorphisms that are differential operators is a different claim and can use the difference ideal in N04:E13. The full counterexample is now given, unlike the earlier truncated table entry.')}

for name in ['PC00_SORT_SORTED_CLAIMS.tsv','PC00_SORT_LINK_PLACES.tsv']:
    p=folder/name
    if True:
        for row in metadata['tables'][name]['records']:
            n=row['record_number']
            if row.get('cote','').strip() not in ['66','67','68']:
                continue
            ident=row['id']
            if name.startswith('PC00_SORT_SORTED'):
                claim,assessment=assess[ident]
            else:
                originalscan=ident.rsplit('scan',1)[-1]
                if originalscan=='068':
                    claim='The full-shadow bijection concludes on scan069; own-length independence is separately proposed on scan068.'
                    assessment='Primary scans068–069 were checked directly. The full-radius target fails by finite H(e_i), while individual cap independence fails by cap-germ rigidity. Injectivity survives and the realized target is K. This adds a proof-backed answer to the earlier table reformulation.'
                else:
                    claim='The cited surgery construction leads to the global-isomorphism question on scan078, rather than itself asserting an isomorphism.'
                    assessment='Primary scans074–082 were read directly, including the question at078:4–6 and the withdrawal of the reciprocal-scaling heuristic at080. The fixed-component canonical map is proved a diffeomorphism to K_Gamma with arbitrary phases, and its inclusion into the full tensor/radius fiber is a homotopy equivalence. The full varying groupoid is not claimed equivalent. This updates the earlier unverified-table status; source scan'+originalscan+' remains a distinct construction or follow-up.'
            rows.append({'id':'TABLE:'+ident,'source_path':str(p),
                         'locator':f'CSV record {n}; id {ident}; primary cote{row["cote"]} scan{row["scan"]}',
                         'area':'claims-table reconciliation','claim':claim,
                         'disposition':'individually reconciled against full notes and relevant primary text',
                         'original_assessment':assessment,
                         'check_role':'targeted notes audit; own judgment, not a quotation',
                         'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','human_or_formal_check':'none'})
(HERE/'supplemental_rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Table rows:',sum(r['id'].startswith('TABLE:') for r in rows))
