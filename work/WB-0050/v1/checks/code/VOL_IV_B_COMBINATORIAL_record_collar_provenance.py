#!/usr/bin/env python3
"""Record exact collar source identities and bounded current dispositions."""
from pathlib import Path
import csv

ROOT=Path(__file__).resolve().parents[2]
AUD=ROOT/'deliverables/audits/inventory'
FIELDS='item_id source_run source_file kind statement_short series paper printed_label merged_into same_as state recorded_checks your_check check_outcome credited_to notes'.split()
def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows,fields):
    with p.open('w') as f:
        w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
inv={r['item_id']:r for r in read(ROOT/'deliverables/VOL_IV_B_COMBINATORIAL_inventory.tsv')}
eq='IVB-COLLAR-EQUATIONS-INDEPENDENT-001'
shape='IVB-COLLAR-SHAPE-INDEPENDENT-001'
explicit='IVB-COLLAR-EXPLICIT-INDEPENDENT-001'
review='IVB-COLLAR-ROOT-COMPARISON-001'
targets=[
 ('E:RESEARCH_SA22:A2-collar',eq,'Normal-width specialization: positive conformal factor and strict new-boundary length bound.','Exact normal-width theorem independently re-proved as a consequence of the general curvature-sign comparison.'),
 ('E:RESEARCH_SA22:A2-collar-general',eq,'Exact curvature PDE, outward-normal boundary condition, uniqueness, area/length expressions and positive-curvature comparison.','All stated general-equation and positivity clauses independently re-proved.'),
 ('E:RESEARCH_SA22:A2-collar-shape',shape,'First variation and high-frequency sign-changing example on pants.','Independently re-proved and strengthened to every compact connected negative-Euler-characteristic hyperbolic surface with nonempty geodesic boundary.'),
 ('E:RESEARCH_SA22:A2-collar-explicit',explicit,'Analytic cuts on 2pi-boundary pants, n=10000, epsilon=10^-14; source negative bound -9991/20 times epsilon.','Exact nonlinear supersolution independently gives the stronger strict bound -2999 times epsilon at the specified boundary point; area forces positivity elsewhere.'),
 ('E:RESEARCH_SA22_run2:A:collar',eq,'General PDE and constant-width positivity; source curvature is measured inward.','Independently re-proved after converting the source inward curvature k to the outward component -k. This is a convention conversion, not a sign correction.'),
 ('E:RESEARCH_SA22_run2:C:A2e-nonmonotonicity',shape,'Every-surface analytic collars with arbitrarily small fixed-finite-Cm perturbations and incomparable metrics.','The full every-surface assertion independently re-proved by a cutoff boundary-layer estimate; fixed frequency is chosen before epsilon.'),
 ('E:POLISH_TOPOLOGY_PERIODS:thm:collar-shape',eq+' ; '+shape+' ; '+explicit,'Aggregate collar theorem, with component source identities retained.','All general, first-variation, every-surface and fixed-example clauses independently re-proved in the two frozen audits; current manuscript production is a separate step.'),
 ('E:DOSSIER_STRATIFIED_FORMS_TEACHING:SA22-120',eq+' ; '+shape+' ; '+explicit,'Original request to compare the two geodesic-boundary hyperbolic metrics and obtain useful formulas, especially on pants.','Answered by an exact nonlinear boundary problem, shape derivative, a positive-curvature regime and explicit failure of universal order. No closed-form solution for every arbitrary collar is asserted.'),
 ('Q:d14-mp-sa22-110',eq+' ; '+shape+' ; '+explicit,'Question-index identity for the same original collar comparison problem.','Substantially resolved at the stated PDE/variation/comparison/counterexample scope; the vague request for useful explicit parameters is not inflated into a general closed-form formula.'),
]
out=[];cross=[]
for item,events,scope,outcome in targets:
    old=inv[item]
    state='proved and independently re-proved; collar manuscript queued'
    if item.startswith('Q:') or item.endswith(':SA22-120'):
        state='question answered at explicit scoped comparison; general closed-form request not asserted'
    r={k:'' for k in FIELDS}
    r.update(item_id=item,state=state,your_check=events+' ; '+review,
        check_outcome=outcome,
        notes=old['notes']+' Current collar scope: '+scope+' '+outcome+
        ' Historical metadata remain separate in audits/inventory/COLLAR_HISTORICAL_CHECKS.tsv. '+
        'Blindness and frozen hashes: audits/inventory/COLLAR_INDEPENDENCE_LOG.tsv; after-freeze root review requested no mathematical correction.')
    out.append(r)
    cross.append({'item_id':item,'source_run':old['source_run'],'source_file':old['source_file'],
        'source_statement':old['statement_short'],'exact_scope':scope,'current_disposition':state,
        'current_events':r['your_check'],'current_outcome':outcome,
        'recorded_historical_checks':old['recorded_checks'],'credit_as_recorded':old['credited_to']})
write(AUD/'COLLAR_SOURCE_DISPOSITIONS.tsv',out,FIELDS)
write(AUD/'COLLAR_PROVENANCE.tsv',cross,list(cross[0]))

f=AUD/'INDEPENDENT_COLLAR_EXPLICIT.md'
extra={k:'' for k in FIELDS}
extra.update(item_id='E:VOL_IV_B_COMBINATORIAL:COLLAR-explicit-2999',
    source_run='CURRENT_VOLUME_AUDIT',source_file='deliverables/audits/inventory/INDEPENDENT_COLLAR_EXPLICIT.md:1-'+str(len(f.read_text().splitlines())),
    kind='supporting quantitative refinement',
    statement_short='For the fixed pants collar example n=10000 and epsilon=10^-14, the conformal exponent at s=pi/n satisfies u<-2999 epsilon, strengthening the inherited -9991/20 epsilon upper bound.',
    series=inv['E:RESEARCH_SA22:A2-collar-explicit']['series'],
    state='independently derived supporting bound; paper placement pending',
    recorded_checks='New current-run quantitative strengthening; not claimed as a historical check or independent novelty result.',
    your_check=explicit+' ; IVB-COLLAR-BOUNDS-COMPUTATION-001 ; '+review,
    check_outcome='Complete exact supersolution proof and rational/symbolic computation passed; root full post-freeze comparison passed without mathematical correction.',
    credited_to='GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime), 2026-11-30; independent derivation by worker /root/inventory, comparison by /root',
    notes='Refines E:RESEARCH_SA22:A2-collar-explicit at exactly its fixed parameters. It is not marked same_as because the numerical conclusion is stronger. Frozen proof bytes are retained; later code portability change is separately recorded.')
write(AUD/'COLLAR_ADDITIONAL_ITEMS.tsv',[extra],FIELDS)
print({'collar_source_and_question_links':len(cross),'new_supporting_bound':1})
