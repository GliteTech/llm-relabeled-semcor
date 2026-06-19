#!/usr/bin/env python3
"""Compare a released relabeled gold key against original SemCor gold."""

from __future__ import annotations

import argparse
import gzip
from pathlib import Path


def read_gold(path: Path) -> list[tuple[str, list[str]]]:
    opener = gzip.open if path.suffix == ".gz" else open
    rows: list[tuple[str, list[str]]] = []
    with opener(path, "rt", encoding="utf-8") as handle:
        for line in handle:
            parts = line.strip().split()
            if not parts:
                continue
            rows.append((parts[0], parts[1:]))
    return rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compare released SemCor relabels to original SemCor gold."
    )
    parser.add_argument("--original-gold", required=True, type=Path)
    parser.add_argument("--relabeled-gold", required=True, type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    original = read_gold(args.original_gold)
    relabeled = read_gold(args.relabeled_gold)
    if len(original) != len(relabeled):
        raise SystemExit(
            f"row-count mismatch: original={len(original)} relabeled={len(relabeled)}"
        )

    changed = 0
    disagreement = 0
    for (orig_id, orig_keys), (rel_id, rel_keys) in zip(original, relabeled, strict=True):
        if orig_id != rel_id:
            raise SystemExit(f"instance-order mismatch: {orig_id} != {rel_id}")
        if orig_keys != rel_keys:
            changed += 1
        if not set(orig_keys).intersection(rel_keys):
            disagreement += 1

    print(f"rows: {len(original)}")
    print(f"changed_rows: {changed}")
    print(f"disagreement_rows: {disagreement}")
    print(f"disagreement_rate: {disagreement / len(original):.6f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

