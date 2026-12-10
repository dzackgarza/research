"""Attach inspected target correspondences to the book's rendered block identities."""

import json
from pathlib import Path


REVIEWED = Path(__file__).resolve().parents[1] / "writing/.assets/book-evidence/reviewed.jsonl"


def book_target_annotations(endpoints, paths):
    """Yield each independent record using the current, rendered book endpoint."""
    for line in REVIEWED.read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        block_id = record["id"]
        if block_id not in paths:
            raise ValueError(f"Missing rendered page for {block_id}")
        record["subject"] = [endpoints[block_id]]
        yield record
