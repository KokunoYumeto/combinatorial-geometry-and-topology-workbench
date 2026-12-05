"""Serialize this agent's original judgments; source headings supply locators only."""
from pathlib import Path
import csv, json, re, hashlib

HERE = Path(__file__).resolve().parent
metadata = json.loads((HERE / 'VOL_IV_B_COMBINATORIAL_papers_SOURCE_LOCATORS.json').read_text())
manifest = json.loads((HERE / 'reading_manifest.json').read_text())
sources = {r['id']: Path('source') / r['path_in_zip'] for r in manifest}
rows = []

for data in sorted(HERE.glob('inventory_*.txt')):
    source_id = data.stem.split('_', 1)[1]
    source = sources[source_id]
    for raw in data.read_text().splitlines():
        if not raw.strip() or raw.startswith('#'):
            continue
        entry, area, claim, disposition, assessment = raw.split('|', 4)
        line = metadata['locators'][source_id][entry]
        rows.append(dict(id=f'{source_id}:{entry}', source_path=str(source),
                         locator=f'{entry}; line {line}', area=area,
                         claim=claim, disposition=disposition,
                         original_assessment=assessment,
                         check_role='targeted notes audit; own judgment, not a quotation',
                         model='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed', human_or_formal_check='none'))

extra = HERE / 'supplemental_rows.json'
if extra.exists():
    rows.extend(json.loads(extra.read_text()))
    for row in rows:
        row['source_path'] = row['source_path'].replace('historical/', '')
        row['model'] = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed'

fields = ['id','source_path','locator','area','claim','disposition',
          'original_assessment','check_role','model','human_or_formal_check']
assert len({r['id'] for r in rows}) == len(rows)
with (HERE / 'original_inventory.tsv').open('w', newline='') as f:
    writer=csv.DictWriter(f, fieldnames=fields, delimiter='\t')
    writer.writeheader(); writer.writerows(rows)
(HERE / 'original_inventory.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')

for item in manifest:
    item['sha256_at_inventory_freeze'] = metadata['source_hashes'][item['id']]
    item['inventory_rows'] = sum(r['id'].startswith(item['id'] + ':') for r in rows)
(HERE / 'reading_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

counts = {}
for row in rows:
    counts[row['disposition']] = counts.get(row['disposition'], 0)+1
print(json.dumps({'inventory_rows':len(rows),'source_files':len(manifest),
                  'words_read':sum(r['actual_words'] for r in manifest),
                  'dispositions':counts},ensure_ascii=False,indent=2))
