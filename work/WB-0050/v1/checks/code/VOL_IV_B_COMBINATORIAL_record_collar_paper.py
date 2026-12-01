"""Record the complete collar paper; retain all earlier scoped events."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

root=Path(__file__).resolve().parents[1]
audit=root/'audits/conformal'; paper=root/'papers/collar_metrics'
name='VOL_IV_B_COMBINATORIAL_collar_metrics'
who='GPT-6 Astra (OpenAI); reasoning effort not exposed by runtime; current run 2026-11-30'
date='2026-11-30'

def read(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))

def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
        w.writeheader();w.writerows(rows)

sa='E:RESEARCH_SA22:'; run2='E:RESEARCH_SA22_run2:'
pp='E:POLISH_TOPOLOGY_PERIODS:thm:collar-shape'
groth='E:DOSSIER_STRATIFIED_FORMS_TEACHING:SA22-120'
new='E:VOL_IV_B_COMBINATORIAL:COLLAR-explicit-2999'
mapping=[
('thm-collar-nonorder',[sa+'A2-collar-shape',run2+'C:A2e-nonmonotonicity',pp,groth],
 'passed exact shape derivative, all-surface high-frequency construction by exact mode and energy/Fourier proofs, arbitrarily small fixed-finite-Cm analytic cuts and both metric signs',
 'Grothendieck cote67 scans020–021 poses comparison question; same-model proofs19/23Nov2026; current independent reconstruction; no false monotonicity claim attributed to Grothendieck'),
('thm-collar-explicit',[sa+'A2-collar-explicit',pp,new],
 'passed fixed 2pi-boundary pants, frequency10000 and epsilon10^-14, exact nonlinear supersolution with strict u<−2999epsilon and positive values elsewhere',
 'Earlier fixed example19/23Nov2026; current independent supersolution strengthens its bound −9991/20 to −2999 at identical parameters; no separate priority claim'),
('prop-collar-equation',[sa+'A2-collar-general',run2+'A:collar',pp],
 'passed signed curvature equations, uniqueness, area and boundary-length identities',
 'Classical conformal curvature formulas; Rupflin Lemma2.1 p3120 supplies uniformization; source inward convention converted explicitly'),
('prop-collar-positive',[sa+'A2-collar',sa+'A2-collar-general',run2+'A:collar',pp],
 'passed negative-part test, strict interior and boundary positivity, constant-width length comparison including unchanged boundary',
 'Short elliptic comparison consequence of classical uniformization; original same-model source19Nov2026; no independent priority claim'),
('lem-collar-graph',[sa+'A2-collar-shape',pp],
 'passed outward graph normal, exact graph curvature and cubic remainder for a fixed smooth displacement',
 'Direct calculation in Fermi coordinates; supporting lemma, not a main novelty claim'),
('prop-collar-variation',[sa+'A2-collar-shape',run2+'C:A2e-nonmonotonicity',pp],
 'passed fixed-domain pullback, coercive Holder Neumann inverse, no compatibility condition and identification-independent derivative',
 'Rupflin Lemma2.9(ii), equation2.22, pp3126–3127 supplies linear estimate; same-model source19Nov2026 and current independent reproof')]

tex=(paper/(name+'.tex')).read_text()
labels=re.findall(r'\\begin\{(?:mainthm|lemma|proposition)\}[^\n]*?\\label\{([^}]+)\}',tex)
assert len(labels)==6 and set(labels)=={x[0] for x in mapping}
events=[];cross=[]
checks={}
for i,(label,ids,outcome,credit) in enumerate(mapping,1):
    eid=f'COL-{i:03d}'
    extra=['COL-008' if label=='thm-collar-explicit' else 'COL-007','COL-009','COL-011','COL-012','COL-013']
    if label in ['thm-collar-explicit','thm-collar-nonorder','lem-collar-graph']:extra.append('COL-010')
    checks[label]=' ; '.join([eid]+extra)
    events.append(dict(event_id=eid,statement_id=' ; '.join(ids),date=date,who=who,type='targeted proof check',outcome=outcome,evidence='audits/conformal/VOL_IV_B_COMBINATORIAL_collar_paper_audit.md'))
    cross.append(dict(paper='collar_metrics',paper_label=label,ledger_ids=' ; '.join(ids),check=checks[label],stacks='none',credit=credit))

extra=[
 ('COL-007',[sa+'A2-collar',sa+'A2-collar-general',sa+'A2-collar-shape',run2+'A:collar',run2+'C:A2e-nonmonotonicity',pp], 'independent re-proof',
  'passed separate same-model statement-only reconstruction of equations, strict comparison, derivative and every-surface analytic nonorder; frozen before proof exposure', 'audits/inventory/INDEPENDENT_COLLAR_GENERAL.md'),
 ('COL-008',[sa+'A2-collar-explicit',pp,new], 'independent re-proof',
  'passed separate same-model statement-only fixed nonlinear example, with stronger −2999epsilon bound; frozen before proof exposure', 'audits/inventory/INDEPENDENT_COLLAR_EXPLICIT.md'),
 ('COL-009',[x for _,ids,_,_ in mapping for x in ids], 'targeted proof check',
  'root read both complete independent proofs after freeze; no mathematical correction requested; source-informed status explicit', 'audits/conformal/VOL_IV_B_COMBINATORIAL_collar_root_review.md'),
 ('COL-010',[sa+'A2-collar-explicit',pp,new], 'computation or formal certificate',
  'passed fresh exact SymPy mode/cutoff identities and rational budgets; portable program rerun; not a proof-assistant certificate or numerical PDE solve', 'audits/inventory/INDEPENDENT_COLLAR_BOUNDS.json'),
 ('COL-011',[x for _,ids,_,_ in mapping for x in ids], 'targeted proof check',
  'passed complete 560-line expert reading by another prior-exposed worker; every sign and budget rederived; no substantive correction', 'audits/surface/VOL_IV_B_COMBINATORIAL_collar_full_expert_check.md'),
 ('COL-012',[x for _,ids,_,_ in mapping for x in ids], 'targeted proof check',
  'passed complete11-page newcomer reading and visual inspection; final editorial removal affected only pages2–3, both rechecked; zero box/reference/build warnings', 'audits/conformal/VOL_IV_B_COMBINATORIAL_collar_paper_audit.md'),
 ('COL-013',[x for _,ids,_,_ in mapping for x in ids], 'used and rechecked in this run',
  'opened and matched Grothendieck scans020–021 with doubts/audits; Rupflin primary TeX Lemmas2.1/2.9(ii); McMullen Th2.18 pp22–24; HMP primary TeX and journal Th3.8; distinct hypotheses preserved', 'LITERATURE.md')]
for eid,ids,typ,outcome,evidence in extra:
    events.append(dict(event_id=eid,statement_id=' ; '.join(dict.fromkeys(ids)),date=date,who=who,type=typ,outcome=outcome,evidence=evidence))

dispositions=[]
for item in dict.fromkeys(x for _,ids,_,_ in mapping for x in ids):
    rows=[r for r in mapping if item in r[1]]
    labs=' ; '.join(r[0] for r in rows)
    scope='Component assertions consolidated; older and stronger numerical bounds distinguished; historical check scopes preserved separately.'
    state='printed and checked'
    if item==groth:
        state='question answered at explicit scoped comparison; general closed-form request not asserted'
        scope='Exact PDE, shape derivative, valid monotonic regime and counterexample answer metric comparison; no general closed-form disk-parameter formula claimed.'
    dispositions.append(dict(item_id=item,paper='collar_metrics',printed_label=labs,state=state,merged_into=' ; '.join('collar_metrics:'+r[0] for r in rows),your_check=' ; '.join(dict.fromkeys(c for r in rows for c in checks[r[0]].split(' ; '))),check_outcome=' | '.join(r[2] for r in rows),credited_to=' | '.join(dict.fromkeys(r[3] for r in rows)),notes=scope))
qrow=next(r for r in dispositions if r['item_id']==groth).copy();qrow['item_id']='Q:d14-mp-sa22-110';dispositions.append(qrow)

for filename,rows,key,value in [('CROSSWALK.tsv',cross,'paper','collar_metrics'),('CHECK_EVENTS.tsv',events,'event_id','COL-'),('DISPOSITIONS.tsv',dispositions,'paper','collar_metrics')]:
    p=audit/filename; old=read(p) if p.exists() else []
    old=[r for r in old if not (r.get(key,'').startswith(value) if key=='event_id' else r.get(key)==value)]
    write(p,old+rows)

write(audit/'VOL_IV_B_COMBINATORIAL_collar_questions.tsv',[dict(question_id='Q:d14-mp-sa22-110',source_id=groth,paper='collar_metrics',printed_labels='thm-collar-nonorder ; thm-collar-explicit ; prop-collar-equation ; prop-collar-positive',state='answered at stated comparison scope',current_gate='General closed-form formula in arbitrary proposed disk parameters is not established; this residual is not part of a proved theorem',obstruction='The nonlinear Neumann problem gives an exact characterization and local response, not a closed-form solution for arbitrary collar geometry',source_locator='Grothendieck cote67 scans020–021',checks='COL-001 ; COL-002 ; COL-003 ; COL-004 ; COL-007 ; COL-008 ; COL-013')])
manifest=dict(paper='collar_metrics',date=date,completed_utc=datetime.now(timezone.utc).isoformat(),pages=11,statements=6,current_events=len(events),visual_pages_checked=list(range(1,12)),final_changed_pages_rechecked=[2,3],expert_reading='complete',newcomer_reading='complete',overfull_boxes=0,underfull_boxes=0,warnings=0,unresolved_references=0,files={p.name:dict(bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [paper/(name+'.tex'),paper/(name+'.pdf'),paper/'VOL_IV_B_COMBINATORIAL_collar_references.bib']})
(audit/'VOL_IV_B_COMBINATORIAL_collar_build_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(dict(crosswalk_rows=len(cross),current_events=len(events),disposition_rows=len(dispositions),pdf_sha256=manifest['files'][name+'.pdf']['sha256'],completed_utc=manifest['completed_utc'])))
