#!/usr/bin/env python3
"""Reproduce the finite proof from its one delivered, self-contained input."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent
fresh = root / 'empty_folder_rerun'
if fresh.exists():
    raise SystemExit('Refusing to reuse an existing directory: empty_folder_rerun')
fresh.mkdir()
before = sorted(p.name for p in fresh.iterdir())
assert before == []
shutil.copyfile(root/'ring_reproof.py', fresh/'ring_reproof.py')
inputs = sorted(p.name for p in fresh.iterdir())
assert inputs == ['ring_reproof.py']
command = [sys.executable, '-I', '-S', 'ring_reproof.py']
run = subprocess.run(command, cwd=fresh, capture_output=True, timeout=60)
(fresh/'stdout.json').write_bytes(run.stdout)
(fresh/'stderr.txt').write_bytes(run.stderr)
assert run.returncode == 0, run.stderr.decode(errors='replace')
assert run.stderr == b''
files = ['ring_incidence_certificates.json', 'ring_finite_witnesses.json',
         'ring_reproof_results.json']
comparisons = []
for name in files:
    expected, actual = (root/name).read_bytes(), (fresh/name).read_bytes()
    assert actual == expected, name
    comparisons.append({'file': name, 'bytes': len(actual), 'byte_identical': True,
                        'sha256': hashlib.sha256(actual).hexdigest()})
assert run.stdout == (root/'ring_reproof_results.json').read_bytes()
manifest = {
    'model': 'GPT-6 Astra Pro', 'reasoning_effort': 'not separately exposed',
    'human_check': False, 'classification': 'independent statement-only reproof',
    'utc_completed': datetime.now(timezone.utc).isoformat(),
    'python': sys.version, 'platform': platform.platform(),
    'empty_directory_before_copy': before, 'delivered_inputs_copied': inputs,
    'input_sha256': hashlib.sha256((fresh/'ring_reproof.py').read_bytes()).hexdigest(),
    'command': command, 'isolated_mode': True, 'site_packages_disabled': True,
    'returncode': run.returncode, 'stderr_empty': True,
    'stdout_identical_to_results': True, 'output_comparisons': comparisons,
    'source_exposure': {
        'statement_file': str(root.parent/'rings'/'MAIN_STATEMENTS_ONLY.md'),
        'statement_sha256': hashlib.sha256((root/'STATEMENT_INPUT.md').read_bytes()).hexdigest(),
        'ring_proofs_read': [], 'prior_ring_audits_read': [],
        'prior_ring_programs_read': [], 'external_literature_used': [],
        'excluded_claims': ['all-odd adjoint theorem', 'polygon parameter functor'],
        'historical_primary_scans': 'not read for this independent reproof'
    }
}
(root/'REPLAY_AND_EXPOSURE.json').write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
print(json.dumps(manifest, indent=2, sort_keys=True))
