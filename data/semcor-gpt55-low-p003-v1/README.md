# SemCor-GPT-5.5

SemCor-GPT-5.5 is the SemCor training label file relabeled by `gpt-5.5-2026-04-23` at
low reasoning effort with the lexEn p003 prompt.

## Summary

| Metric | Value |
| --- | ---: |
| Total SemCor instances | 226,036 |
| Valid GPT-5.5 labels | 226,032 |
| Invalid-after-retries fallbacks | 4 |
| Agreement with original SemCor | 177,895 |
| Disagreement with original SemCor | 48,137 |
| Disagreement rate | 21.30% |
| Relabeling cost | $865.86 |

The replacement `semcor.gold.key.txt.gz` contains one label for every SemCor instance.
Four invalid GPT-5.5 outputs fall back to the original SemCor label.

## Files

* `semcor.gold.key.txt.gz`: replacement Raganato gold key.
* `detailed/*.jsonl.gz`: detailed relabel records.
* `invalid_fallbacks.jsonl`: the four fallback rows.
* `disagreement_stats.json`: aggregate comparison to original SemCor.
* `metadata.json`: release metadata.
* `LICENSE.semcor.txt`: WordNet 1.6 / Semantic Concordance 1.6 license.
* `README.semcor3.0`: official SemCor 3.0 mapping notice and UNT disclaimer.

From the repository root, combine this gold key with your local copy of original
`semcor.data.xml`:

```bash
python scripts/reconstruct_dropin.py \
  --dataset data/semcor-gpt55-low-p003-v1 \
  --semcor-xml /path/to/original/SemCor/semcor.data.xml \
  --output-dir build/semcor-gpt55-low-p003-v1
```

Keep both notice files with every redistributed or reconstructed copy.
