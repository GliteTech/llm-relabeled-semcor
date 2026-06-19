# Data Format

## Replacement Gold Key

`semcor.gold.key.txt.gz` is a gzip-compressed Raganato gold-key file. Each
decompressed line has:

```text
<instance_id> <wordnet_sense_key>
```

The instance IDs and row order match original SemCor in the Raganato 2017 WSD
Unified Evaluation Framework.

## Detailed JSONL

The detailed files are gzip-compressed JSON Lines. Common fields:

* `instance_id`, `document_id`, `sentence_id`
* `lemma`, `pos`, `target_text`
* `gold_sense_keys`
* `candidate_sense_keys`
* `chosen_index`
* `raw_answer`
* `is_valid`, `attempts`, `failure_reason`
* `input_tokens`, `output_tokens`

GPT-5.5 rows use `gpt55_label`; Gemma rows use `gemma_label`.
Gemma rows may also include `reasoning`.

