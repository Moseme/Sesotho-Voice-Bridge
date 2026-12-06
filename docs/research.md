# Research notes

Research snapshot: 6 December 2026. Re-check availability, dataset versions, and licences before use.

## Candidate resources to investigate

### Mozilla Common Voice — Southern Sotho

The Common Voice catalogue has listed a Southern Sotho (`st`) speech dataset. Its listed download size is small (approximately 4.75 MB in the catalogue snapshot reviewed). Before selecting it, inspect the actual release, clip count, validated hours, speaker distribution, transcription quality, and licence.

### South African government parallel corpora

The Hugging Face dataset `sello-ralethe/SA-Parallel-Corpora` describes English and several South African languages, including Sesotho. The dataset has multiple configurations. Do not treat the total row count across all configurations as the Sesotho pair count. Confirm the exact language configuration, alignment quality, source documents, and licence terms.

### SeSoDa

The 2025 paper *A Compact Context-Rich Sesotho-English Dataset for LoRA Fine-Tuning of SLMs* describes a compact set of 1,966 prompt-completion examples. This may help with terminology and language understanding, but it is not automatically a general-purpose sentence-aligned translation corpus.

### NLLB-200

The `facebook/nllb-200-distilled-600M` model card lists Southern Sesotho (`sot_Latn`) and English (`eng_Latn`). Its stated CC-BY-NC-4.0 licence and research-use limitations must be considered. Do not deploy it commercially or present it as certified translation.

## Research checklist

- [ ] Verify exact dataset configurations and counts.
- [ ] Read each dataset's licence and source-document terms.
- [ ] Check whether language varieties match Lesotho Southern Sesotho.
- [ ] Build a small, carefully reviewed validation set.
- [ ] Compare model outputs with fluent Sesotho speakers.
- [ ] Document dialect, spelling, and cultural-context limitations.
