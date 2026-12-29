# Reproduce the seven-source release

This release covers 7 of the paper's 17 scored sources, built directly from provider data. It contains 234 scored tasks across seven tracks, counting D1h separately, and 1,331,330 eligible test questions (80.1% of 1,661,933). For the remaining twelve of the original nineteen sources, use [the local reconstruction guide](LEGACY_REBUILD.md) and [the conversion script](tools/build_legacy_v13.py). Researchers obtain the specified upstream and UniEQA inputs themselves and keep generated metadata local. Train, validation and test include answers. Report results as the seven-source subset. The full paper averages use a different set of sources.
## Question types

| Track | Decision | Tasks | Sources |
|---|---|---|---|
| D1 | One attribute | 57 | 7 |
| D1h | Same task with held-out wording | 57 | 7 |
| D2 | Two attributes of one window | 38 | 5 |
| D3 | Ordered category | 16 | 4 |
| D4 | Answer or refuse | 15 | 4 |
| T1 | Which window matches the label | 47 | 7 |
| T2 | Which half contains the event | 4 | 3 |

## Evaluation protocol

Each source uses participant-disjoint splits. Short windows last 1, 2 or 4 seconds. Long windows last 8, 16 or 30 seconds.

- **Inputs and coverage.** Score each question using its offered options in the supplied order. For D1 through D4, every offered answer must have at least 10 windows on each evaluation split. Each scored T1 or T2 task has at least 10 pairs or event groups on validation and on test.
- **D1, D1h, D2 and D3.** Use balanced accuracy over answer labels within each task. D2 also reports joint accuracy for getting both answers correct, balanced across observed answer combinations. D3 also reports mean absolute bin distance.
- **D4.** Group rows by source, attribute, window length, and unordered set of options. For each group containing answerable and refusal rows, average the refusal rate on refusal rows and the answer rate on answerable rows. Average these group scores within each task.
- **T1 and T2.** Use accuracy. Average linked views of each pair or event first, then average over participants, tasks, and sources.
- **Aggregation.** Weight tasks equally within each source and then weight contributing sources equally. For paired model comparisons, report the shared task coverage.

The [19-source catalog](sources_v13.json) documents the original paper. Use the [seven-source catalog](sources_v13_7src.json) for the [automatically approved metadata release](https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench).

For a synthetic CPU check, install the build dependencies and run [the linked demo](examples/rebuild_linked_demo.py) from the repository root with `python -I -B bench/examples/rebuild_linked_demo.py`. It needs no provider files.

## Download and rebuild

Use Python 3.11 or later from the [EEGJev repository](https://github.com/dengzhe-hou/EEGJev) root. Sign in on the [dataset page](https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench), acknowledge the terms for automatic access, then log in with the same account. Use Linux or WSL on Windows. The assembler creates symbolic links, so keep bundle in place and use a fresh metadata directory.

~~~sh
python -m pip install -U huggingface_hub
hf auth login
hf download dengzhe-hou/EEGJev-Bench --repo-type dataset --local-dir bundle
python -m pip install -r bench/requirements-build.txt
python bundle/assemble.py metadata
~~~

Download signals separately using the table below. Place each source under metadata/native/SOURCE/ as specified by metadata/recordings.jsonl. Preserve .set and .fdt companions and filename case. Keep nested subject directories when unpacking COG-BCI. For ERP CORE put the contents of ERP_CORE_BIDS_Raw_Files directly under erpcore/. For the four OpenNeuro releases use the specified version roots. For LEMON extract the participant archives directly under lemon/ so the first directory is sub-*. The public INDI prefix is s3://fcp-indi/data/Projects/INDI/MPI-LEMON/EEG_MPILMBB_LEMON/EEG_Preprocessed_BIDS_ID/EEG_Preprocessed/. Where included, objects.json covers training and validation only. Use recordings.jsonl for all splits.

The flag --test-model-scoring-authorized confirms your decision locally. You do not need to request permission from the maintainers.

~~~sh
python -I -B bench/tools/rebuild_v13.py --metadata-root metadata --raw-config metadata/raw.json --out corpus --partition all
python -I -B bench/tools/benchmark_v13.py inspect --root corpus
~~~

Train includes validation. D1h is a test-only rephrasing of D1. Keep row order. Use BenchmarkV13.core_questions or new_questions to obtain question_id for each eligible item. Supply one JSON line per prediction in predictions/TRACK.jsonl with question_id and zero-based prediction_index. D4 refusals use JSON null. Separate prediction files from the included answers. Fix model settings on validation before testing.

~~~sh
for t in D1 D1h D2 D3 D4 T1 T2; do
  case "$t" in T*) cmd=score-new ;; *) cmd=score-core ;; esac
  python -I -B bench/tools/benchmark_v13.py "$cmd" --track "$t" --split test --test-model-scoring-authorized --root corpus --predictions "predictions/$t.jsonl" --out "scores/$t.json"
done
~~~

D1, D1h, D2 and D3 report balanced accuracy. D2 adds joint scoring, D3 adds accuracy and bin distance, and D4 scores matched answer and refusal groups. T1 links four views per pair and T2 links two per event. Use the supplied task registry for source-balanced aggregation.

## Source terms

[MITNC-1.1](https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench/blob/main/LICENSE) (LicenseRef-MITNC-1.1) covers the project's own metadata, questions, phrasings, splits and indexes for the five main-layer sources (cogbci, deprest, dortmund, lemon and vwm) and the assembly script assemble.py. The complete text is in LICENSE at the dataset repository root and in tier_permissive/LICENSE. This license does not restrict anyone from independently obtaining and using the original EEG recordings under provider terms.

The hbn and erpcore adaptations in tier_sharealike_cc_by_sa_4/ are licensed separately under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). MITNC-1.1 and its exclusions do not apply to those adaptations. The same source-specific terms apply to entries in the combined template table. Retain credits, identify changes and share adaptations of those two sources alike. The providers retain their own signal licenses. See the [source citations](https://github.com/dengzhe-hou/EEGJev/blob/main/paper/v1.3/dataset-citations.bib).

| Source | Official release | Credit | Provider terms | Metadata layer |
|---|---|---|---|---|
| cogbci | [Zenodo 7413650 v4](https://zenodo.org/records/7413650) | Hinss et al. (COG-BCI v4) | CC BY 4.0 | main |
| deprest | [ds003478 v1.1.0](https://openneuro.org/datasets/ds003478/versions/1.1.0) | James F. Cavanagh | CC0 | main |
| dortmund | [ds005385 v1.0.3](https://openneuro.org/datasets/ds005385/versions/1.0.3) | Wascher et al. (Dortmund Vital Study) | CC0 | main |
| erpcore | [OSF 9f5w7 including ses-N2pc](https://osf.io/9f5w7/) | Kappenman, Farrens, Zhang, Stewart and Luck (ERP CORE) | OSF CC BY 4.0 | share alike |
| hbn | [ds005505 v1.0.1](https://openneuro.org/datasets/ds005505/versions/1.0.1) | Shirazi et al., Child Mind Institute and HBN-EEG R1 contributors | CC BY-SA 4.0 | share alike |
| lemon | [INDI MPI-LEMON preprocessed BIDS ID](https://fcon_1000.projects.nitrc.org/indi/retro/MPI_LEMON/downloads/download_EEG.html) | Babayan et al. (2019), FCP-INDI | PDDL 1.0 | main |
| vwm | [ds003655 v1.0.0](https://openneuro.org/datasets/ds003655/versions/1.0.0) | Pavlov and Kotchoubey | CC0 | main |

For ERP CORE, download the OSF 9f5w7 BIDS raw files including ses-N2pc. The [project](https://erpinfo.org/erp-core) and the N2pc distribution specify BY-SA, which we use for the adapted indexes. HBN uses the public R1 task, eye state, contrast and age groups. Provider filenames include public subject codes and may permit linkage. No clinical phenotype tables are needed.
