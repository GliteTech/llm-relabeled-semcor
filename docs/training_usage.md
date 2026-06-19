# Training Usage

The safest use is to reconstruct a full SemCor folder locally:

```bash
python scripts/reconstruct_dropin.py \
  --dataset data/semcor-gpt55-low-p003-v1 \
  --semcor-xml /path/to/WSD_Training_Corpora/SemCor/semcor.data.xml \
  --output-dir build/semcor-gpt55-low-p003-v1
```

Use the resulting XML and gold key wherever a supervised WSD trainer expects
the original SemCor files. The XML is copied from your local upstream source;
the gold key is the released replacement label file.

For a clean experiment, keep model code, random seeds, hyperparameters, and
evaluation fixed. Change only the gold-key path.

