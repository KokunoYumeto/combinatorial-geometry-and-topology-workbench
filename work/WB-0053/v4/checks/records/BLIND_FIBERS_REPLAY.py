from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import shutil
import subprocess
import sys
import tempfile

records = Path(__file__).resolve().parent
proof = records / 'BLIND_FIBERS_REPROOF.md'
original = records / 'BLIND_FIBERS_LINEAR_ALGEBRA_ORIGINAL.py'
program = records / 'BLIND_FIBERS_LINEAR_ALGEBRA_CHECK.py'
original_stdout = records / 'BLIND_FIBERS_LINEAR_ALGEBRA_ORIGINAL.stdout'
frozen_receipt = records / 'BLIND_FIBERS_REPROOF_RECEIPT.json'

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

assert digest(proof) == '0cd126d3b96181cab32ae648d8032b608ef37e6213193f83d60a3e4130a6be2e'
assert digest(frozen_receipt) == '0b0f34e13dcc58a56a405446b35dfa9274f843dc383f0ce9ca35705d357416eb'
fresh = Path(tempfile.mkdtemp(prefix='paper5_fibers_final_replay_'))
assert list(fresh.iterdir()) == []
manifest = []
for path in (program, proof):
    target = fresh / path.name
    shutil.copyfile(path, target)
    manifest.append({'filename': path.name, 'sha256': digest(target), 'bytes': target.stat().st_size})
started = datetime.now(timezone.utc).isoformat()
result = subprocess.run([sys.executable, program.name], cwd=fresh, text=True, capture_output=True)
ended = datetime.now(timezone.utc).isoformat()
(records / 'BLIND_FIBERS_LINEAR_ALGEBRA_REPLAY.stdout').write_text(result.stdout)
(records / 'BLIND_FIBERS_LINEAR_ALGEBRA_REPLAY.stderr').write_text(result.stderr)
receipt = {
    'schema': 'blind-reproof-program-supplement/v1',
    'original_source': {'filename': original.name, 'sha256': digest(original), 'provenance': 'Exact Python body copied from the actually executed tool call whose output chunk ID was 6bdff3; historical execution completed 2026-12-07T03:12:44.196954+00:00.'},
    'original_stdout': {'filename': original_stdout.name, 'sha256': digest(original_stdout), 'provenance': 'Exact historical stdout preserved from that tool result.'},
    'portable_program': {'filename': program.name, 'sha256': digest(program), 'change_from_original': 'Only the two input-location lines are changed: the frozen proof is loaded next to this finalized program, with no absolute workspace dependency.'},
    'runner': {'filename': Path(__file__).name, 'sha256': digest(Path(__file__))},
    'fresh_replay': {'started_at_utc': started, 'ended_at_utc': ended, 'directory': str(fresh), 'initial_directory_empty': True, 'copied_inputs': manifest, 'command': [sys.executable, program.name], 'cwd': str(fresh), 'network_used': False, 'dependencies': 'Python standard library only', 'exit_code': result.returncode, 'stdout_filename': 'BLIND_FIBERS_LINEAR_ALGEBRA_REPLAY.stdout', 'stderr_filename': 'BLIND_FIBERS_LINEAR_ALGEBRA_REPLAY.stderr'},
    'frozen_proof_unchanged': digest(proof) == '0cd126d3b96181cab32ae648d8032b608ef37e6213193f83d60a3e4130a6be2e',
    'frozen_receipt_unchanged': digest(frozen_receipt) == '0b0f34e13dcc58a56a405446b35dfa9274f843dc383f0ce9ca35705d357416eb',
    'role': 'Supplementary exact finite-dimensional algebra verification; the mathematical proof covers arbitrary graph cardinalities.'
}
(records / 'BLIND_FIBERS_PROGRAM_SUPPLEMENT_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(result.stdout, end='')
print(json.dumps({'supplement_receipt': 'BLIND_FIBERS_PROGRAM_SUPPLEMENT_RECEIPT.json', 'fresh_directory': str(fresh), 'exit_code': result.returncode}))
raise SystemExit(result.returncode)
