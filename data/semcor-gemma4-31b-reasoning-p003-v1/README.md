# SemCor-Gemma-4-31B

SemCor-Gemma-4-31B is the SemCor training label file relabeled by Gemma 4 31B in
reasoning mode with the lexEn p003 prompt.

## Summary

| Metric | Value |
| --- | ---: |
| Total SemCor instances | 226,036 |
| Valid Gemma labels | 224,905 |
| Invalid-after-retries fallbacks | 1,131 |
| Agreement with original SemCor | 175,774 |
| Disagreement with original SemCor | 49,131 |
| Disagreement rate | 21.85% |
| Active compute cost | $155.46 |
| Real vast.ai rental | $190.25 |

The replacement `semcor.gold.key.txt.gz` contains one label for every SemCor instance.
Invalid Gemma outputs fall back to the original SemCor label.

## Files

* `semcor.gold.key.txt.gz`: replacement Raganato gold key.
* `detailed/*.jsonl.gz`: detailed relabel records.
* `invalid_fallbacks.jsonl`: fallback rows.
* `disagreement_stats.json`: aggregate comparison to original SemCor.
* `metadata.json`: release metadata.
* `LICENSE.semcor.txt`: WordNet 1.6 / Semantic Concordance 1.6 license.
* `README.semcor3.0`: official SemCor 3.0 mapping notice and UNT disclaimer.

From the repository root, combine this gold key with your local copy of original
`semcor.data.xml`:

```bash
python scripts/reconstruct_dropin.py \
  --dataset data/semcor-gemma4-31b-reasoning-p003-v1 \
  --semcor-xml /path/to/original/SemCor/semcor.data.xml \
  --output-dir build/semcor-gemma4-31b-reasoning-p003-v1
```

Keep both notice files with every redistributed or reconstructed copy.
