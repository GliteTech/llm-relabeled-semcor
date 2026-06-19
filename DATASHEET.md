# Datasheet

## Motivation

SemCor is the standard training corpus for supervised English WSD. These
datasets test whether replacing legacy SemCor sense labels with labels produced
by strong LLMs improves downstream supervised WSD when all other training
conditions are held fixed.

## Composition

Both released datasets contain 226,036 rows aligned to the SemCor instances in
the Raganato 2017 WSD Unified Evaluation Framework. The release includes label
files and provenance records, not the unchanged SemCor XML.

The detailed JSONL rows contain instance identifiers, lemma, POS, target text,
original SemCor gold sense keys, WordNet candidate sense keys, model-selected
sense key, chosen candidate index, raw answer, validity flag, retry count,
failure reason, and token counts.

## Collection Process

Each SemCor instance was rendered with the lexEn p003 prompt: five previous
sentences, the target sentence with the target marked, one following sentence,
and numbered WordNet candidate senses with definitions, synonyms, and examples.
The relabeler returned a numbered candidate index. The index was mapped back to
a WordNet 3.0 sense key and validated against the candidate set.

## Recommended Uses

Use these datasets as drop-in SemCor training label replacements for controlled
supervised WSD retraining experiments. The intended comparison changes only
`semcor.gold.key.txt` while keeping the original `semcor.data.xml`, model
architecture, hyperparameters, and evaluation fixed.

## Out-of-Scope Uses

Do not treat these labels as human-adjudicated corrections. Do not interpret
the disagreement rate against SemCor as an error rate without additional human
adjudication.

## Maintenance

Version 1.0.0 is a static release. Future releases may add human-adjudicated
samples, consensus labels, Hugging Face packaging, or Zenodo DOI metadata.

