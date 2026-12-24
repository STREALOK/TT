# SPDX-License-Identifier: AGPL-3.0-only
"""Check the bundled samples in a clean checkout. Uses Python 3.12+."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1] / "templates"
DICTIONARY = ROOT / "dictionary"
TRACKER = ROOT / "issue-error-tracking"


def run(script, *args):
    return subprocess.check_output([sys.executable, "-X", "utf8", str(script), *args],
                                   encoding="utf-8", cwd=ROOT)


def main():
    checker = DICTIONARY / "check_dictionary.py"
    output = run(checker) + run(checker, "--only", "optional/TT-COLLECTED.md")
    if output != (DICTIONARY / "EXPECTED-OUTPUT.txt").read_text(encoding="utf-8"):
        sys.exit("Dictionary examples differ from EXPECTED-OUTPUT.txt")
    manifest = TRACKER / "PACKAGE-MANIFEST.json"
    entries = json.loads(manifest.read_text(encoding="utf-8"))["files"]
    # Only check the packaged public files. Never scan a user's additional ledgers.
    names = set()
    for entry in entries:
        name = entry["path"]
        file = (TRACKER / name).resolve()
        if (not file.is_relative_to(TRACKER.resolve()) or name in names
                or file == manifest or not file.is_file()):
            sys.exit("Invalid or duplicate package path")
        names.add(name)
        data = file.read_bytes()
        if len(data) != entry["bytes"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
            sys.exit(f"Package file differs from manifest: {name}")
    required = {"README.md", "SCHEMA.md", "track.py", "test_track.py", "LICENSE", "ledger.jsonl",
                "optional/example.jsonl", "ISSUE-POLICY.md", "FEIL-OG-SAKSPOLITIKK-NO.md"}
    if not required <= names or (TRACKER / "ledger.jsonl").stat().st_size:
        sys.exit("Missing package entry or nonempty starter ledger")
    result = json.loads(run(TRACKER / "track.py", "matrix", "issue-error-tracking/optional/example.jsonl"))
    if (result["issues"]["by_side_and_status"] != {"workflow": {"open": 1}}
            or result["trials"]["current"] != {"synthetic-fixture": {"pass": 1}}
            or result["errors"]["records"] != 1):
        sys.exit("Fictional ledger differs from the walkthrough")
    print(f"Both dictionary examples, {len(entries)} package files and the walkthrough agree.")


if __name__ == "__main__":
    main()
