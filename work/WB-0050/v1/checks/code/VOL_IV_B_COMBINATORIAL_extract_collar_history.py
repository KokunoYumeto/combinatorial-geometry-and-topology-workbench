#!/usr/bin/env python3
"""Exact historical collar metadata export; no proof-status promotion."""
from pathlib import Path
import csv,re,json

ROOT=Path(__file__).resolve().parents[2]
AUD=ROOT/'deliverables/audits/inventory'

def read(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def write(p,rows,fields):
    with p.open('w') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)

target=re.compile(r'(?:A2-collar(?:-general|-shape|-explicit)?(?:$|[;|\s])|A:collar(?:$|[;|\s])|C:A2e-nonmonotonicity(?:$|[;|\s])|thm:collar-shape(?:$|[;|\s]))')
historical=read(AUD/'HISTORICAL_CHECKS.tsv')
selected=[r for r in historical if target.search(r['statement_id'])]
write(AUD/'COLLAR_HISTORICAL_LEDGER_CHECKS.tsv',selected,list(historical[0]))

sources=[
 'source/returns/RESEARCH_SA22/RESEARCH_SA22/CHECK_EVENTS.tsv',
 'source/returns/RESEARCH_SA22_run2/RESEARCH_SA22/CHECK_EVENTS.tsv',
 'source/returns/POLISH_TOPOLOGY_PERIODS/CHECK_EVENTS.tsv',
 'source/notes/sweep3/SA22/INTAKE_RESEARCH_SA22_20261120_CHECK_EVENTS.tsv',
 'source/notes/sweep3/SA22/INTAKE_RESEARCH_SA22_20261121_full_CHECK_EVENTS.tsv',
 'source/notes/sweep3/SA22/INTAKE_RESEARCH_SA22_run2_20261121_full_CHECK_EVENTS.tsv',
]
sources += [str(p.relative_to(ROOT)) for p in sorted((ROOT/'source/intakes/POLISH_TOPOLOGY_PERIODS').glob('*CHECK_EVENTS.tsv'))]
paper4={r['check_id']:r for r in read(ROOT/'source/returns/POLISH_TOPOLOGY_PERIODS/notes/paper04_checks.tsv')}
records=[]
for source in sources:
    path=ROOT/source
    with path.open() as f:
        reader=csv.DictReader(f,delimiter='\t')
        for row in reader:
            last_line=reader.line_num
            stmt=row.get('statement_id',row.get('item_id',''))
            if not target.search(stmt):continue
            who=row.get('who',row.get('model',''))
            effort=row.get('effort','')
            if not effort:
                patterns=[r'at effort ([A-Za-z0-9_-]+)',r'(inherited effort not separately exposed)',
                          r'(inherited reasoning effort)',r'(effort not separately exposed)',
                          r'(effort not exposed by runtime)']
                for pat in patterns:
                    m=re.search(pat,who,re.I)
                    if m:effort=m.group(1);break
            if not effort:effort='not separately stated in this record'
            event=row.get('event_id',row.get('check_id',''))
            if not event:
                m=re.search(r'\[Original event ID: ([^\]]+)\]',row.get('outcome',''))
                if m:event=m.group(1)
            note=paper4.get(event,{}) if 'POLISH_TOPOLOGY_PERIODS' in source else {}
            records.append({'source_table':source,'source_line':str(last_line),
                'original_event_id':event or '(no separate event ID in source row)',
                'statement_ids_as_recorded':stmt,
                'date_as_recorded':row.get('date',row.get('date_utc','')),
                'who_or_model_as_recorded':who,'effort_as_recorded':effort,
                'run_as_recorded':row.get('run',''),
                'check_type_as_recorded':row.get('type',''),
                'scope_as_recorded':row.get('scope',row.get('type','')),
                'scope_limit_as_recorded':note.get('scope_limit',''),
                'outcome_as_recorded':row.get('outcome',''),
                'evidence_as_recorded':row.get('evidence',note.get('evidence','')),
                'event_alias_of_as_recorded':row.get('event_alias_of',''),
                'raw_source_record_json':json.dumps(row,ensure_ascii=False),
                'present_run_status':'historical metadata extracted; no new proof check inferred'})
write(AUD/'COLLAR_HISTORICAL_CHECKS.tsv',records,list(records[0]))
print({'exact_source_check_rows':len(records),'ledger_target_check_rows':len(selected),
       'source_tables':len({r['source_table'] for r in records})})
