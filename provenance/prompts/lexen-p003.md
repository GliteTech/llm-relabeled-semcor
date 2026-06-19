# lexEn p003 Prompt

The relabeling prompt asks the model to return a 1-based numbered candidate
index, not a WordNet sense key.

Template:

```text
Which numbered sense of "{target_lemma}" (marked with <t></t>) is used in the context below? Return only the number of the correct sense.

Context: {context}

Senses:
{candidate_senses}
```

Candidate rendering:

```text
1. definition=... | synonyms=... | examples=...
2. definition=... | synonyms=... | examples=...
```

Fixed settings:

* context window: five previous sentences, target sentence, one following sentence
* candidate order: WordNet frequency order as enumerated by the loader
* candidate fields: definition, up to six synonyms, up to two examples
* omitted fields: POS and WordNet id
* output mode: plain sense index

