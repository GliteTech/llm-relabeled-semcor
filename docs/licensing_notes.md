# Licensing Notes

The relabeled outputs are derived from SemCor in the Raganato 2017 WSD Unified
Evaluation Framework and use WordNet 3.0 sense keys. SemCor 3.0 was mapped from SemCor
1.6 and is distributed under the WordNet 1.6 / Semantic Concordance 1.6 license,
together with a separate mapping notice from the University of North Texas.

SemCor is historically distributed with WordNet and includes Brown Corpus text. To avoid
making the dataset release depend on a broad redistribution interpretation for upstream
corpus text, this repository does not commit the unchanged `semcor.data.xml` file or
prebuilt drop-in zip archives. Users who already have the Raganato/SemCor training files
can reconstruct a full drop-in training directory with `scripts/reconstruct_dropin.py`.

The SemCor-derived dataset files, including Glite-generated labels and provenance, are
distributed under that WordNet license. Complete verbatim copies are in
`LICENSES/SEMCOR-1.6.txt` and `LICENSES/SEMCOR-3.0-MAPPING-NOTICE.txt`, and physical
copies accompany each dataset directory. Preserve both notices with every redistributed
or reconstructed copy. Code and documentation are Apache-2.0.
