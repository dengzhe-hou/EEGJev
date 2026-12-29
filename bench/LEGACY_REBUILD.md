# Rebuild the remaining twelve sources locally

The converter generates local metadata for twelve sources from the specified UniEQA snapshot and provider recordings. Together with the seven-source package, it assembles nineteen sources and seven tracks. Seventeen sources contribute scored test tasks. BCI IV and inner speech are helper sources without final test tasks.

Only project-authored conversion and question-generation code and minimal project configurations are distributed. UniEQA segment tables, labels, row indexes, option tables, provider waveforms and cross-source person mappings are not redistributed. Researchers obtain those inputs themselves and keep generated metadata local under the applicable upstream and UniEQA terms.

Use [UniEQA revision f6626a91a8165799ee3256c15a074719c96b0272](https://huggingface.co/datasets/DoYangTan/EQA_DATASET/tree/f6626a91a8165799ee3256c15a074719c96b0272). Download `Unified_EQA` and its `subject_splits.json`. Retain the original folder and PKL names. Download the following provider releases under their respective access terms.

| Source | Required provider release |
| --- | --- |
| asym | [OpenNeuro ds007172 v1.0.0](https://openneuro.org/datasets/ds007172/versions/1.0.0) |
| chbmit | [CHB-MIT v1.0.0](https://physionet.org/content/chbmit/1.0.0/) |
| dementia | [OpenNeuro ds004504 v1.0.9](https://openneuro.org/datasets/ds004504/versions/1.0.9), including provider derivatives |
| exo | [OpenNeuro ds007788 v1.0.1](https://openneuro.org/datasets/ds007788/versions/1.0.1) |
| gal | [Figshare collection 988376](https://doi.org/10.6084/m9.figshare.c.988376.v2), WS and AllLifts MAT files |
| is | [OpenNeuro ds006033 v1.0.2](https://openneuro.org/datasets/ds006033/versions/1.0.2) |
| mom | [OpenNeuro ds006768 v1.1.0](https://openneuro.org/datasets/ds006768/versions/1.1.0) |
| photo | [OpenNeuro ds006036 v1.0.7](https://openneuro.org/datasets/ds006036/versions/1.0.7) |
| sleep | [Sleep-EDF Expanded v1.0.0](https://physionet.org/content/sleep-edfx/1.0.0/), PSG and hypnograms |
| surprise | [OpenNeuro ds006394 v1.0.5](https://openneuro.org/datasets/ds006394/versions/1.0.5) |
| vrnf | [OpenNeuro ds006839 v1.0.0](https://openneuro.org/datasets/ds006839/versions/1.0.0) |
| bciciv | [BCI Competition IV dataset 1](https://www.bbci.de/competition/iv/#dataset1), official 1000 Hz calibration MAT package. Visit the official page and agree to its access terms yourself |


Photo must use ds006036 v1.0.7. Its file numbers do not identify the same people as identical numbers in dementia ds004504. Photo v1.1.0 renumbered participants and cannot replace v1.0.7 for this reconstruction. Resting EEG comparisons support the v1.1.0 numbering and indicate that dementia and photo share participants across splits, although no participant registry was available. Within photo, two test files share raw EEG with training files. The full benchmark therefore must not be described as participant isolated. No cross-source person mapping is distributed.

Use the public EEGJev repository with `bench/tools/build_legacy_v13.py` and `bench/legacy_specs/` in place. The dependencies are NumPy 2.4.3, SciPy 1.17.1 and MNE 1.11.0. Use Python 3.11 or newer on Linux or WSL. Set numerical-library threads to one.

Start by creating `roots.json` with a `roots` object containing all nineteen provider download roots. Replace every example path with the directory of the corresponding release. Paths are relative to `roots.json` or absolute. Preserve provider subdirectories and BrainVision EEG/VMRK and EEGLAB FDT companions. Use the [seven-source building guide](BUILDING.md) for the other seven provider releases and directory layouts.

```json
{
  "roots": {
    "asym": "downloads/asym",
    "bciciv": "downloads/bciciv",
    "chbmit": "downloads/chbmit",
    "cogbci": "downloads/cogbci",
    "dementia": "downloads/dementia",
    "deprest": "downloads/deprest",
    "dortmund": "downloads/dortmund",
    "erpcore": "downloads/erpcore",
    "exo": "downloads/exo",
    "gal": "downloads/gal",
    "hbn": "downloads/hbn",
    "is": "downloads/is",
    "lemon": "downloads/lemon",
    "mom": "downloads/mom",
    "photo": "downloads/photo",
    "sleep": "downloads/sleep",
    "surprise": "downloads/surprise",
    "vrnf": "downloads/vrnf",
    "vwm": "downloads/vwm"
  }
}
```

Sign in on the [Hugging Face dataset page](https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench) and check the terms box for automatic access. Authenticate the same account in the CLI and download the package. The converter reads the downloaded package directly and uses symbolic links, so retain the bundle and the original inputs.

```sh
python -m pip install -r bench/requirements-build.txt
python -m pip install -U huggingface_hub
hf auth login
hf download dengzhe-hou/EEGJev-Bench --repo-type dataset --local-dir bundle
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python -B bench/tools/build_legacy_v13.py \
  --unieqa downloads/EQA_DATASET/Unified_EQA \
  --subject-splits downloads/EQA_DATASET/Unified_EQA/subject_splits.json \
  --raw-config roots.json \
  --seven-source bundle \
  --out local-v13
python -I -B bench/tools/benchmark_v13.py inspect --root local-v13
python -I -B bench/tools/rebuild_v13.py \
  --metadata-root local-v13 --raw-config local-v13/raw.json \
  --out local-v13-eeg --partition all
python -I -B bench/tools/benchmark_v13.py inspect --root local-v13-eeg
```

The converter writes `local-v13/raw.json` with all supplied roots and the generated recording recipes. It also points the inner-speech root to locally prepared BrainVision headers. Pass this file directly to `rebuild_v13.py`. The benchmark inspection and scoring CLI takes `--root` pointing to the metadata or rebuilt corpus and does not have a `--raw-config` argument. For model evaluation, use the rebuilt corpus so that EEG caches are available.

The output contains `frozen_v13`, `metadata`, `new_tracks` and `recordings.jsonl`. D1h is a test-only rephrasing track. The full thirty-eight-attribute phrasing table and nineteen-source scoring exclusions are included. Question IDs depend on line order. The converter preserves UniEQA subject-list order and historical candidate partitions before the final project splits. Project former and intermediate subject memberships are configuration, not person correspondences across sources. CHB pre-seizure windows retain their backward order. The nine legacy sources with T1 each use the fixed pairing seed advanced to their original position in the random stream, independently of the seven-source package's ordering.

BCI IV labels use the official `mrk.y` sign and `nfo.classes` order. VRNF applies the two-rest eye-state rule and removes the contradictory person's eye-state questions. Photo uses provider flash markers. GAL joins AllLifts run and lift fields to WS data and applies the silk/sandpaper correction. Exo rounds the native sampling frequency to 100 Hz and derives durations from events. Except for dementia, native-file discovery skips `derivatives/`. Dementia uses the provider-preprocessed derivatives specified above.

Sleep uses supplied epoch anchors and per-window native flat, dead-channel and boundary checks. For people in the original UniEQA test partition, an epoch whose first two seconds are constant in both EEG leads is excluded. This physical rule reproduces the historical selection without a filename-specific exclusion. T2 uses full sleep hypnograms. Its historical training inventory excludes former UniEQA and project test people even when the final core split later places them in training. The fixed T2 random stream advances before waveform rejection.

Some inner-speech segments are an upstream subset that cannot be joined by event order alone. Native location compares two canonical waveform channels at provider event candidates with correlation at least 0.95, then searches complete recordings for any remaining unmatched rest. The supplied headers retain pre-BIDS companion names. The converter creates corrected header and marker copies in `prepared_native/is` and links original EEG samples read-only. Provider downloads are unchanged. Keep generated locators and receipts local.

An empty-directory run on one CPU under a 48 GiB hard memory limit took about 35 minutes. The minimum memory requirement has not been measured. The eleven UniEQA source inputs occupied 46.95 GiB. Referenced legacy native waveforms and companions occupied 64.78 GiB, excluding full provider releases, event/support metadata and the other seven sources' native recordings. Nineteen-source indexes occupied about 3.42 GiB logically. Full float32 waveform materialization adds approximately 74.09 GiB before headers and filesystem overhead. Only representative waveforms were materialized in the numerical check.

All seventeen scored sources matched the frozen question IDs, inputs, question text, option order and answers on validation and test on every applicable track, with 100.000000% row agreement. The public inspect, score-core and score-new commands replayed 440 test tasks and 1,661,933 questions with ground truth. All seven primary scores were 1 and D3 mean bin distance was 0. These are reconstruction and scoring-interface checks, not model results.

The seven-source package omits auxiliary continuous values and exact event annotations. Agreement concerns the supplied question IDs, EEG input positions, wording, options and scored answers, rather than restoring those omitted auxiliary labels.

The 223 corrected training windows comprise 165 Exo, 10 MOM and 48 Surprise windows. Their segment-relative offsets remain unchanged. Their native-recording absolute positions retain the accurate waveform locations instead of the historical frozen positions. Independent comparison with the UniEQA waveform segments gave correlation 1.0 at six decimal places. Validation and test are unaffected. These windows are 223 of 804,188 training windows across nineteen sources (0.027730%), or 223 of 387,716 training windows in the twelve locally reconstructed sources (0.057516%). The denominator counts the train split only and excludes validation. Questions referencing these training windows consequently use the corrected signals even when their text, options, answers and IDs remain identical.

The GitHub `bench/` code is covered by the repository's MIT license. That license does not grant rights to the twelve sources' locally generated metadata or provider recordings, which remain subject to their upstream and UniEQA terms. The Hugging Face package retains its separate layers. MITNC-1.1 covers the project's main-layer metadata for cogbci, deprest, dortmund, lemon and vwm and the assembly script. HBN and ERP CORE adaptations use CC BY-SA 4.0 separately. Provider signal licenses remain applicable. See the [source terms](https://huggingface.co/datasets/dengzhe-hou/EEGJev-Bench/blob/main/SOURCES_AND_LICENSES.md).
