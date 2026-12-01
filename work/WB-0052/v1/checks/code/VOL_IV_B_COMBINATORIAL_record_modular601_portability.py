#!/usr/bin/env python3
"""Record the separate package-path rerun without changing frozen evidence."""
from pathlib import Path
import argparse, csv, hashlib, json

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--checked-utc', required=True)
args = p.parse_args()
ROOT = Path(__file__).resolve().parents[1]
AUD = ROOT / 'audits/inventory'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
log = list(csv.DictReader((AUD/'MODULAR601_INDEPENDENCE_LOG.tsv').open(), delimiter='\t'))
original = {r['artifact'].removeprefix('deliverables/'): r['sha256'] for r in log}
unchanged = {}
for name in ['INDEPENDENT_MODULAR601.md', 'INDEPENDENT_MODULAR601_RESULT.json',
             'INDEPENDENT_MODULAR601_TYPING_ADDENDUM.md', 'INDEPENDENT_MODULAR601_TYPING_RESULT.json']:
    rel = 'audits/inventory/' + name
    assert sha(ROOT/rel) == original[rel], rel
    unchanged[rel] = sha(ROOT/rel)
programs = {}
for script, oldresult, newresult in [
    ('VOL_IV_B_COMBINATORIAL_independent_modular601.py', 'INDEPENDENT_MODULAR601_RESULT.json', 'INDEPENDENT_MODULAR601_PORTABILITY_RESULT.json'),
    ('VOL_IV_B_COMBINATORIAL_modular601_typing.py', 'INDEPENDENT_MODULAR601_TYPING_RESULT.json', 'INDEPENDENT_MODULAR601_TYPING_PORTABILITY_RESULT.json')]:
    path = ROOT/'code'/script
    assert (AUD/oldresult).read_bytes() == (AUD/newresult).read_bytes()
    programs['code/'+script] = dict(original_frozen_sha256=original['code/'+script],
        package_version_sha256=sha(path), separate_rerun='audits/inventory/'+newresult,
        unchanged_result_sha256=sha(AUD/newresult))
record = dict(checked_utc=args.checked_utc,
    checker='GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime), /root/inventory, 2026-11-30',
    scope='Package-relative default paths, optional --output argument and output-parent creation only. Mathematical logic unchanged. Both certificates rerun into separate files with byte-identical results; original frozen proofs and original result files verified unchanged.',
    frozen_evidence_unchanged=unchanged, programs=programs)
recordpath = AUD/'MODULAR601_PORTABILITY_POSTFREEZE.json'
recordpath.write_text(json.dumps(record, indent=2)+'\n')
eventfile = AUD/'CHECK_EVENTS.tsv'
with eventfile.open() as f:
    rd = csv.DictReader(f, delimiter='\t'); fields=rd.fieldnames; events=list(rd)
event = dict(check_id='IVB-MODULAR601-PORTABILITY-POSTFREEZE-001',
    statement_id='E:RESEARCH_SA04:A2-nontrivial', date='2026-11-30',
    who=record['checker'], type='post-freeze packaging rerun', scope=record['scope'],
    outcome='PASS at '+args.checked_utc+'; no independent-proof event or historical freeze metadata altered.',
    proof_record='audits/inventory/MODULAR601_PORTABILITY_POSTFREEZE.json')
events = [r for r in events if r['check_id'] != event['check_id']] + [event]
with eventfile.open('w', newline='') as f:
    wr = csv.DictWriter(f, fields, delimiter='\t'); wr.writeheader(); wr.writerows(events)
print(json.dumps(record, indent=2))
