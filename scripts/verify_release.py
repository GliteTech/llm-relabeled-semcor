#!/usr/bin/env python3
"""Verify the public release tree."""

from __future__ import annotations

import gzip
import hashlib
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

DATASETS = {
    "data/semcor-gpt55-low-p003-v1": {
        "label_field": "gpt55_label",
        "valid": 226_032,
        "invalid": 4,
    },
    "data/semcor-gemma4-31b-reasoning-p003-v1": {
        "label_field": "gemma_label",
        "valid": 224_905,
        "invalid": 1_131,
    },
}

EXPECTED_ROWS = 226_036
FORBIDDEN_NAMES = {"semcor.data.xml"}
FORBIDDEN_SUFFIXES = {".zip"}
FORBIDDEN_JSON_KEYS = {"context", "marked_context", "sentence_text", "sentences"}
NOTICE_FILES = ("LICENSE.semcor.txt", "README.semcor3.0")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def count_gzip_lines(path: Path) -> int:
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        return sum(1 for _ in handle)


def iter_jsonl_gz(path: Path):
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON: {exc}") from exc


def read_checksums(path: Path) -> list[tuple[str, Path]]:
    entries: list[tuple[str, Path]] = []
    with path.open("rt", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(maxsplit=1)
            if len(parts) != 2:
                raise ValueError(f"{path}: invalid checksum line: {raw!r}")
            digest, rel = parts
            entries.append((digest, path.parent / rel))
    return entries


def verify_checksums(errors: list[str]) -> None:
    for checksum_file in sorted(ROOT.rglob("checksums.sha256")):
        rel_parts = checksum_file.relative_to(ROOT).parts
        if rel_parts[0] in {".git", "build"}:
            continue
        for expected, target in read_checksums(checksum_file):
            if not target.exists():
                errors.append(f"missing checksum target: {target}")
                continue
            actual = sha256(target)
            if actual != expected:
                errors.append(
                    f"checksum mismatch for {target}: expected {expected}, got {actual}"
                )


def verify_no_upstream_text_files(errors: list[str]) -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(ROOT).parts
        if rel_parts[0] in {".git", "build"}:
            continue
        if path.name in FORBIDDEN_NAMES:
            errors.append(f"forbidden upstream XML committed: {path}")
        if path.suffix in FORBIDDEN_SUFFIXES:
            errors.append(f"forbidden generated archive committed: {path}")
        if "WSD_Training_Corpora" in path.parts:
            errors.append(f"forbidden upstream corpus folder committed: {path}")


def verify_dataset(
    rel_path: str, spec: dict[str, int | str], errors: list[str]
) -> None:
    dataset_dir = ROOT / rel_path
    if not dataset_dir.exists():
        errors.append(f"missing dataset directory: {dataset_dir}")
        return

    canonical_notices = {
        "LICENSE.semcor.txt": ROOT / "LICENSES" / "SEMCOR-1.6.txt",
        "README.semcor3.0": ROOT / "LICENSES" / "SEMCOR-3.0-MAPPING-NOTICE.txt",
    }
    for name in NOTICE_FILES:
        notice = dataset_dir / name
        canonical = canonical_notices[name]
        if not canonical.is_file():
            errors.append(f"missing canonical SemCor notice: {canonical}")
            continue
        if not notice.is_file():
            errors.append(f"missing SemCor notice: {notice}")
        elif notice.read_bytes() != canonical.read_bytes():
            errors.append(f"SemCor notice differs from canonical copy: {notice}")

    gold_path = dataset_dir / "semcor.gold.key.txt.gz"
    if not gold_path.exists():
        errors.append(f"missing gold key: {gold_path}")
    else:
        rows = count_gzip_lines(gold_path)
        if rows != EXPECTED_ROWS:
            errors.append(f"{gold_path}: expected {EXPECTED_ROWS} rows, found {rows}")

    invalid_path = dataset_dir / "invalid_fallbacks.jsonl"
    if not invalid_path.exists():
        errors.append(f"missing invalid fallback queue: {invalid_path}")
    else:
        with invalid_path.open("rt", encoding="utf-8") as handle:
            invalid_rows = sum(1 for _ in handle)
        if invalid_rows != spec["invalid"]:
            errors.append(
                f"{invalid_path}: expected {spec['invalid']} rows, found {invalid_rows}"
            )

    detailed_paths = sorted((dataset_dir / "detailed").glob("*.jsonl.gz"))
    if len(detailed_paths) != 10:
        errors.append(
            f"{dataset_dir}: expected 10 detailed parts, found {len(detailed_paths)}"
        )

    label_field = str(spec["label_field"])
    total = 0
    valid = 0
    invalid = 0
    for part in detailed_paths:
        for obj in iter_jsonl_gz(part):
            total += 1
            if FORBIDDEN_JSON_KEYS.intersection(obj):
                errors.append(f"{part}: contains forbidden context-like keys")
                break
            if label_field not in obj:
                errors.append(f"{part}: missing label field {label_field}")
                break
            if obj.get("is_valid") is True:
                valid += 1
            else:
                invalid += 1

    if total != EXPECTED_ROWS:
        errors.append(
            f"{dataset_dir}: expected {EXPECTED_ROWS} detailed rows, found {total}"
        )
    if valid != spec["valid"]:
        errors.append(
            f"{dataset_dir}: expected {spec['valid']} valid rows, found {valid}"
        )
    if invalid != spec["invalid"]:
        errors.append(
            f"{dataset_dir}: expected {spec['invalid']} invalid rows, found {invalid}"
        )


def main() -> int:
    errors: list[str] = []
    verify_no_upstream_text_files(errors)
    verify_checksums(errors)
    for rel_path, spec in DATASETS.items():
        verify_dataset(rel_path, spec, errors)

    if errors:
        print("release verification failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("release verification passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
