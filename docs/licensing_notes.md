# Licensing Notes

This repository uses a conservative first release policy.

The relabeled outputs are derived from SemCor in the Raganato 2017 WSD Unified
Evaluation Framework and use WordNet 3.0 sense keys. The WordNet 3.0 license
permits copying, modification, and distribution under notice-preservation
conditions, and the required Princeton notice is included in `NOTICE`.

SemCor is historically distributed with WordNet and includes Brown Corpus text.
To avoid making the dataset release depend on a broad redistribution
interpretation for upstream corpus text, this repository does not commit the
unchanged `semcor.data.xml` file or prebuilt drop-in zip archives. Users who
already have the Raganato/SemCor training files can reconstruct a full drop-in
training directory with `scripts/reconstruct_dropin.py`.

The dataset files under `data/` are marked research-only in `LICENSE` pending
final review of upstream redistribution rights. The code and documentation are
Apache-2.0.

