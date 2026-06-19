#!/usr/bin/env python3
"""Reconstruct a Raganato SemCor drop-in folder from a released label file."""

from __future__ import annotations

import argparse
import gzip
import shutil
import sys
import zipfile
from pathlib import Path


def count_lines(path: Path) -> int:
    with path.open("rt", encoding="utf-8") as handle:
        return sum(1 for _ in handle)


def copy_gold_key(dataset_dir: Path, output_semcor_dir: Path) -> Path:
    source = dataset_dir / "semcor.gold.key.txt.gz"
    if not source.exists():
        raise FileNotFoundError(f"missing released gold key: {source}")

    target = output_semcor_dir / "semcor.gold.key.txt"
    with gzip.open(source, "rt", encoding="utf-8") as src:
        with target.open("wt", encoding="utf-8", newline="\n") as dst:
            shutil.copyfileobj(src, dst)
    return target


def make_zip(output_dir: Path, dataset_name: str) -> Path:
    archive = output_dir / f"WSD_Training_Corpora_{dataset_name}_Dropin.zip"
    semcor_dir = output_dir / "SemCor"
    entries = [
        (semcor_dir / "semcor.data.xml", "WSD_Training_Corpora/SemCor/semcor.data.xml"),
        (semcor_dir / "semcor.gold.key.txt", "WSD_Training_Corpora/SemCor/semcor.gold.key.txt"),
    ]
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for source, arcname in entries:
            info = zipfile.ZipInfo(arcname)
            info.date_time = (1980, 1, 1, 0, 0, 0)
            info.compress_type = zipfile.ZIP_DEFLATED
            with source.open("rb") as handle:
                zf.writestr(info, handle.read())
    return archive


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a SemCor XML + relabeled gold-key drop-in directory."
    )
    parser.add_argument(
        "--dataset",
        required=True,
        type=Path,
        help="Dataset folder, e.g. data/semcor-gpt55-low-p003-v1.",
    )
    parser.add_argument(
        "--semcor-xml",
        required=True,
        type=Path,
        help="Path to an existing upstream SemCor semcor.data.xml.",
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        type=Path,
        help="Output directory to create.",
    )
    parser.add_argument(
        "--zip",
        action="store_true",
        help="Also write a deterministic WSD_Training_Corpora_*_Dropin.zip.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    dataset_dir = args.dataset.resolve()
    semcor_xml = args.semcor_xml.resolve()
    output_dir = args.output_dir.resolve()
    output_semcor_dir = output_dir / "SemCor"

    if not dataset_dir.exists():
        print(f"error: dataset folder does not exist: {dataset_dir}", file=sys.stderr)
        return 2
    if not semcor_xml.exists():
        print(f"error: SemCor XML does not exist: {semcor_xml}", file=sys.stderr)
        return 2

    output_semcor_dir.mkdir(parents=True, exist_ok=True)
    target_xml = output_semcor_dir / "semcor.data.xml"
    shutil.copy2(semcor_xml, target_xml)
    target_gold = copy_gold_key(dataset_dir, output_semcor_dir)

    gold_rows = count_lines(target_gold)
    if gold_rows != 226_036:
        print(f"error: expected 226036 gold rows, found {gold_rows}", file=sys.stderr)
        return 1

    print(f"wrote {target_xml}")
    print(f"wrote {target_gold}")
    print(f"gold rows: {gold_rows}")

    if args.zip:
        archive = make_zip(output_dir, dataset_dir.name)
        print(f"wrote {archive}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

