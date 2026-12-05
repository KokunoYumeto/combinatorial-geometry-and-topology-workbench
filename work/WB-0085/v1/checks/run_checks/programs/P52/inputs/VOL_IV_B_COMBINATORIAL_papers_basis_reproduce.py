#!/usr/bin/env python3
"""Replay the delivered checker in a newly created empty directory."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


root = Path(__file__).resolve().parent
prefix = "VOL_IV_B_COMBINATORIAL_papers_basis_"
checker = root / (prefix + "finite_check.py")
requirements = root / (prefix + "requirements.txt")
original = root / (prefix + "finite_results.json")
subprocess.run([sys.executable, "-I", str(checker), "--output", str(original)], check=True)
replay = Path(tempfile.mkdtemp(prefix=prefix + "empty_replay_", dir=root))
assert not list(replay.iterdir())
for path in (checker, requirements):
    shutil.copy2(path, replay / path.name)
initial_contents = sorted(path.name for path in replay.iterdir())
completed = subprocess.run([sys.executable, "-I", checker.name], cwd=replay,
                           capture_output=True, check=True, text=True)
replayed = replay / (prefix + "finite_results.json")
replayed.write_text(completed.stdout, encoding="utf-8")
assert json.loads(completed.stdout)["status"] == "PASS"
assert original.read_bytes() == replayed.read_bytes()
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
report = {
    "status": "PASS", "python": sys.version.split()[0],
    "empty_replay_directory": replay.name,
    "initial_contents": initial_contents,
    "execution": [sys.executable, "-I", checker.name],
    "network_used": False,
    "project_imports_used": False,
    "checker_sha256": sha(checker),
    "original_result_sha256": sha(original),
    "replayed_result_sha256": sha(replayed),
    "byte_identical": True,
}
report_path = root / (prefix + "replay_report.json")
report_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2, sort_keys=True))
