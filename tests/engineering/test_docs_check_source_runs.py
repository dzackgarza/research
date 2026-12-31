"""The source gate must run to its own report, not die of a NameError.

``scripts/docs_check.py --source`` is the focused gate that acceptance records in this
repository quote.  One revision of the script moved its citation scan out of the block
that defines ``log``, so every ``--source`` run raised

    NameError: name 'log' is not defined

before any check ran: the gate was dark, not red, and a page could quote "docs_check
--source passes" without the script ever reaching its checks.

The test does not require the gate to pass.  The shared bibliography baseline makes
``--source`` exit nonzero on a clean checkout, and a checkout without the copied
``.book/.assets/references.bib`` exits earlier still.  It requires only that the script
reach one of those outcomes instead of raising.

Run: python3 tests/engineering/test_docs_check_source_runs.py
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "docs_check.py"


def main() -> int:
    assert SCRIPT.is_file(), f"missing {SCRIPT}"
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--source"],
        capture_output=True,
        text=True,
        timeout=600,
        cwd=ROOT,
    )
    out = proc.stdout + proc.stderr
    assert "Traceback (most recent call last)" not in out, out[-3000:]
    assert "NameError" not in out, out[-3000:]
    assert proc.returncode in (0, 1), (proc.returncode, out[-3000:])
    assert "docs-check" in out or proc.returncode == 0, out[-3000:]
    print("docs_check.py --source ran to its own report (exit %d)" % proc.returncode)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
