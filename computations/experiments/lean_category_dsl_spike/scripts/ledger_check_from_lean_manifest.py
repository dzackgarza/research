#!/usr/bin/env python3
"""Stage 9: recompute authored 179 ledger rows from the Lean seed manifest.

Does not trust mapping.yaml status strings. Rebuilds the constructibility sketch
from ``Spec/seed_manifest.json``'s embedded seed payload and evaluates every
public authored row.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

SPIKE = Path(__file__).resolve().parents[1]
STUBS = SPIKE.parent / "sage_category_tree_stubs"
MANIFEST = SPIKE / "NormalizedCategoryGraph/Spec/seed_manifest.json"

sys.path.insert(0, str(STUBS))

from sage_category_tree_stubs.authored_mapping import (  # noqa: E402
    evaluate_all_public,
)
from sage_category_tree_stubs.constructibility import build_sketch  # noqa: E402
from sage_category_tree_stubs.semantic_seed import SemanticSeed  # noqa: E402


def sketch_from_lean_manifest(manifest: dict) -> dict:
    seed_blob = manifest["seed"]
    seed = SemanticSeed(
        entities=tuple(seed_blob["entities"]),
        classifiers=tuple(seed_blob["classifiers"]),
        arrows=tuple(seed_blob["arrows"]),
    )
    return build_sketch(seed)


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    # Sanity: Lean export must carry the seed payload
    if "seed" not in manifest:
        print("Lean manifest missing seed payload", file=sys.stderr)
        return 1
    sketch = sketch_from_lean_manifest(manifest)
    rows = evaluate_all_public(sketch=sketch)
    statuses = Counter()
    bad = []
    for req, result in rows:
        name = getattr(result.status, "name", None) or str(result.status)
        statuses[name] += 1
        if name not in {"CONSTRUCTIBLE", "EXACT_BASE"}:
            bad.append((getattr(req, "source_sage_name", req), name))
    print(dict(statuses))
    print(f"total={len(rows)} bad={len(bad)}")
    for b in bad[:30]:
        print(" ", b)
    if len(rows) != 179:
        print(f"expected 179 public rows, got {len(rows)}", file=sys.stderr)
        return 1
    if bad:
        return 1
    if statuses.get("MISSING_SEED", 0):
        return 1
    print("OK: 179/179 EXACT_BASE|CONSTRUCTIBLE from Lean seed manifest")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
