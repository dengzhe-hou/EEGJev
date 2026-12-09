# Task-level test scores and participant coverage

This table was moved here from the paper supplement to keep the supplement short. The numbers are unchanged.

Each score is a percentage on the frozen test split. People by answer gives the number of distinct participants with each reference answer, and n is the total. A participant may contribute to several answers. D1h rephrases D1 items. D2 joint counts the observed combinations of the two reference answers. The two reference scores give uniform choice and the training prior. Each model uses its available items, and a dash marks an unavailable entry. Ord. is the ordinary classifier, and L0 to L2 are the three LEAF settings. T1 and T2 baseline scores use rules that combine D1 outputs.

The same rows are in [task-level-test-scores.csv](source-data/task-level-test-scores.csv), where unavailable entries are empty.

## D1 (109 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym-emotion-1s | angry (3), fearful (3), happy (mouth closed) (3), happy (mouth open) (3) | 3 | 25.0 / 25.0 | 25.8 | 27.4 | 26.0 | 25.4 | 28.8 | 23.6 | 24.6 | 25.0 | 25.0 |
| asym-eyes-1s | eyes closed (3), eyes open (3) | 3 | 50.0 / 50.0 | 73.4 | 80.2 | 78.1 | 79.9 | 75.9 | 43.2 | 51.0 | 51.0 | 50.5 |
| asym-eyes-2s | eyes closed (3), eyes open (3) | 3 | 50.0 / 50.0 | 82.8 | 86.1 | 87.3 | 84.9 | 79.3 | 40.6 | 51.6 | 53.6 | 53.6 |
| asym-eyes-4s | eyes closed (3), eyes open (3) | 3 | 50.0 / 50.0 | 91.3 | 83.0 | 93.8 | 91.5 | 85.8 | 34.9 | 56.8 | 56.2 | 55.7 |
| asym-face gender-1s | female face (3), male face (3) | 3 | 50.0 / 50.0 | 78.3 | 80.4 | 72.5 | 77.3 | 65.9 | 54.7 | 50.4 | 50.5 | 49.1 |
| asym-face race-1s | black face (3), white face (3) | 3 | 50.0 / 50.0 | 48.8 | 64.3 | 59.5 | 60.9 | 50.6 | 47.6 | 50.3 | 48.6 | 49.5 |
| asym-response hand-1s | left hand (3), right hand (3) | 3 | 50.0 / 50.0 | 49.8 | 62.7 | 55.3 | 59.6 | 47.7 | 50.1 | 48.6 | 50.2 | 50.5 |
| asym-task-1s | emotions (3), faces (3), houses (3), rest (3), words (3) | 3 | 20.0 / 20.0 | 66.1 | 65.1 | 67.0 | 67.7 | 36.2 | 20.8 | 23.4 | 23.2 | 22.2 |
| asym-word category-1s | animal word (3), non-animal word (3) | 3 | 50.0 / 50.0 | 73.8 | 80.9 | 65.6 | 73.1 | 58.5 | 58.9 | 54.3 | 48.8 | 48.4 |
| chbmit-seizure presence-1s | pre-seizure period (2), seizure (2) | 2 | 50.0 / 50.0 | 51.3 | 52.5 | 54.2 | – | 52.5 | 43.8 | – | – | – |
| chbmit-seizure presence-2s | pre-seizure period (2), seizure (2) | 2 | 50.0 / 50.0 | 53.7 | 55.4 | 52.9 | – | 52.3 | 44.2 | – | – | – |
| chbmit-seizure presence-4s | pre-seizure period (2), seizure (2) | 2 | 50.0 / 50.0 | 53.5 | 63.3 | 55.0 | – | 53.9 | 39.0 | – | – | – |
| cogbci-congruency-1s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / 50.0 | 53.1 | 60.5 | 59.3 | 54.2 | 56.2 | 50.8 | 49.9 | 50.1 | 50.3 |
| cogbci-congruency-2s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / 50.0 | 51.5 | 62.9 | 58.2 | 57.2 | 56.5 | 48.9 | 50.5 | 49.3 | 49.5 |
| cogbci-eyes-1s | eyes closed (4), eyes open (4) | 4 | 50.0 / 50.0 | 82.3 | 81.9 | 86.5 | 73.8 | 82.0 | 42.7 | 53.4 | 54.7 | 55.2 |
| cogbci-eyes-2s | eyes closed (4), eyes open (4) | 4 | 50.0 / 50.0 | 85.0 | 83.8 | 87.1 | 78.2 | 82.1 | 48.7 | 53.4 | 53.9 | 55.2 |
| cogbci-eyes-4s | eyes closed (4), eyes open (4) | 4 | 50.0 / 50.0 | 88.5 | 83.2 | 90.3 | 81.4 | 87.8 | 40.1 | 50.8 | 50.8 | 52.1 |
| cogbci-matb level-1s | difficult (4), easy (4), medium (4) | 4 | 33.3 / 33.3 | 36.5 | 44.1 | 37.5 | 44.6 | 33.9 | 33.0 | 33.3 | 33.3 | 32.3 |
| cogbci-matb level-2s | difficult (4), easy (4), medium (4) | 4 | 33.3 / 33.3 | 35.2 | 46.8 | 43.9 | 43.2 | 32.3 | 35.8 | 33.3 | 34.0 | 30.6 |
| cogbci-matb level-4s | difficult (4), easy (4), medium (4) | 4 | 33.3 / 33.3 | 35.5 | 51.6 | 50.5 | 52.7 | 34.6 | 37.5 | 33.3 | 34.7 | 33.0 |
| cogbci-nback load-1s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / 33.3 | 43.2 | 40.5 | 44.0 | 38.9 | 39.8 | 32.2 | 36.4 | 35.6 | 36.5 |
| cogbci-nback load-2s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / 33.3 | 42.4 | 44.4 | 42.4 | 39.2 | 40.8 | 32.7 | 35.5 | 34.3 | 34.5 |
| cogbci-nback target-1s | non-target digit (4), target digit (4) | 4 | 50.0 / 50.0 | 77.7 | 81.0 | 79.7 | 76.2 | 65.3 | 53.1 | 50.6 | 48.7 | 48.7 |
| cogbci-nback target-2s | non-target digit (4), target digit (4) | 4 | 50.0 / 50.0 | 78.3 | 80.6 | 78.2 | 74.1 | 70.2 | 53.1 | 51.0 | 48.1 | 47.8 |
| cogbci-response outcome-1s | correct response (4), incorrect response (4) | 4 | 50.0 / 50.0 | 50.4 | 50.0 | 50.4 | 50.0 | 51.5 | 45.9 | 52.3 | 53.2 | 53.2 |
| cogbci-response outcome-2s | correct response (4), incorrect response (4) | 4 | 50.0 / 50.0 | 50.2 | 50.0 | 51.7 | 50.0 | 49.6 | 50.5 | 51.1 | 50.2 | 50.6 |
| cogbci-task-1s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), resting state (4) | 4 | 20.0 / 20.0 | 79.4 | 61.0 | 71.8 | 71.4 | 44.5 | 17.4 | 20.2 | 21.5 | 21.8 |
| cogbci-task-2s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), resting state (4) | 4 | 20.0 / 20.0 | 81.5 | 66.1 | 74.3 | 75.7 | 55.9 | 20.2 | 16.6 | 16.7 | 16.3 |
| cogbci-task-4s | MATB task (4), psychomotor vigilance task (4), resting state (4) | 4 | 33.3 / 33.3 | 93.3 | 90.8 | 94.0 | 91.9 | 87.0 | 33.4 | 29.4 | 33.3 | 32.0 |
| dementia-diagnosis-1s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 47.5 | 54.6 | 40.1 | 50.5 | 44.5 | 37.5 | 29.6 | 31.2 | 31.7 |
| dementia-diagnosis-2s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 42.6 | 55.2 | 40.8 | 49.1 | 45.0 | 43.5 | 31.7 | 30.2 | 29.1 |
| dementia-diagnosis-4s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 47.0 | 59.1 | 39.4 | 51.7 | 42.9 | 46.6 | 32.4 | 28.9 | 28.0 |
| dementia-gender-1s | female (7), male (3) | 10 | 50.0 / 50.0 | 46.7 | 48.9 | 53.4 | 45.5 | 47.2 | 52.0 | 52.5 | 49.3 | 49.6 |
| dementia-gender-2s | female (7), male (3) | 10 | 50.0 / 50.0 | 44.9 | 45.1 | 52.7 | 36.6 | 44.1 | 57.9 | 45.6 | 42.7 | 43.3 |
| dementia-gender-4s | female (7), male (3) | 10 | 50.0 / 50.0 | 42.4 | 45.8 | 53.5 | 40.9 | 44.6 | 59.1 | 38.9 | 46.6 | 43.0 |
| deprest-eyes-1s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 88.3 | 90.3 | 89.2 | 84.7 | 81.9 | 43.4 | – | – | – |
| deprest-eyes-2s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 91.2 | 90.7 | 91.7 | 89.1 | 81.9 | 41.9 | – | – | – |
| deprest-eyes-4s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 91.4 | 91.7 | 91.8 | 91.1 | 90.1 | 39.2 | – | – | – |
| deprest-gender-1s | female (12), male (6) | 18 | 50.0 / 50.0 | 58.9 | 59.1 | 63.0 | 67.9 | 56.3 | 50.3 | – | – | – |
| deprest-gender-2s | female (12), male (6) | 18 | 50.0 / 50.0 | 60.0 | 62.0 | 61.9 | 69.5 | 56.3 | 51.5 | – | – | – |
| deprest-gender-4s | female (12), male (6) | 18 | 50.0 / 50.0 | 58.1 | 61.7 | 60.5 | 64.9 | 56.7 | 52.3 | – | – | – |
| dortmund-eyes-1s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 82.3 | 85.2 | 82.7 | 83.4 | 79.0 | 47.3 | 51.9 | 51.2 | 51.2 |
| dortmund-eyes-2s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 85.8 | 88.0 | 86.6 | 87.3 | 81.5 | 49.1 | 52.3 | 52.4 | 52.5 |
| dortmund-eyes-4s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 88.7 | 88.9 | 89.5 | 90.6 | 89.1 | 43.7 | 54.5 | 53.8 | 53.9 |
| dortmund-gender-1s | female (55), male (36) | 91 | 50.0 / 50.0 | 65.0 | 77.7 | 64.0 | 70.1 | 62.3 | 46.0 | 53.5 | 53.1 | 53.1 |
| dortmund-gender-2s | female (55), male (36) | 91 | 50.0 / 50.0 | 66.8 | 76.8 | 67.7 | 73.3 | 65.5 | 46.4 | 51.1 | 50.4 | 50.2 |
| dortmund-gender-4s | female (55), male (36) | 91 | 50.0 / 50.0 | 65.8 | 77.0 | 67.8 | 76.0 | 67.6 | 48.3 | 49.8 | 49.7 | 49.9 |
| dortmund-session part-1s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 70.2 | 74.0 | 68.0 | 72.4 | 59.5 | 47.0 | 50.7 | 50.7 | 50.7 |
| dortmund-session part-2s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 72.9 | 75.6 | 70.7 | 77.5 | 61.0 | 48.6 | 51.1 | 50.2 | 49.9 |
| dortmund-session part-4s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 76.5 | 76.0 | 74.9 | 85.2 | 68.2 | 49.4 | 52.5 | 51.8 | 51.5 |
| erpcore-arrow direction-1s | left (6), right (6) | 6 | 50.0 / 50.0 | 50.6 | 67.3 | 65.0 | 58.9 | 50.2 | 49.2 | 50.0 | 49.6 | 50.2 |
| erpcore-congruency-1s | congruent arrows (6), incongruent arrows (6) | 6 | 50.0 / 50.0 | 56.2 | 70.4 | 69.2 | 67.4 | 61.2 | 46.1 | 49.0 | 49.3 | 49.0 |
| erpcore-gender-1s | female (5), male (1) | 6 | 50.0 / 50.0 | 59.8 | 76.5 | 61.3 | 74.2 | 68.8 | 41.2 | 52.0 | 52.2 | 52.1 |
| erpcore-oddball target-1s | non-target letter (6), target letter (6) | 6 | 50.0 / 50.0 | 59.7 | 59.4 | 66.4 | 51.2 | 55.9 | 46.4 | 52.1 | 51.6 | 52.2 |
| erpcore-response outcome-1s | correct response (6), incorrect response (6) | 6 | 50.0 / 50.0 | 63.4 | 59.0 | 58.6 | 52.4 | 55.6 | 43.2 | 45.5 | 45.3 | 45.7 |
| erpcore-scrambling-1s | intact image (6), scrambled image (6) | 6 | 50.0 / 50.0 | 68.2 | 73.3 | 72.7 | 70.5 | 59.5 | 55.9 | 50.5 | 50.3 | 50.4 |
| erpcore-search side-1s | left (6), right (6) | 6 | 50.0 / 50.0 | 50.4 | 67.9 | 60.6 | 56.8 | 52.3 | 51.0 | 50.9 | 51.6 | 51.7 |
| erpcore-stimulus category-1s | car (6), face (6) | 6 | 50.0 / 50.0 | 54.6 | 64.0 | 60.1 | 60.0 | 51.3 | 51.3 | 49.5 | 49.8 | 49.8 |
| erpcore-task-1s | face and car perception task (6), flanker task (6), letter oddball task (6), visual search task (6), word pair judgment task (6) | 6 | 20.0 / 20.0 | 58.6 | 58.8 | 55.0 | 58.0 | 30.8 | 19.4 | 20.2 | 20.8 | 20.8 |
| erpcore-word relation-1s | related word pair (6), unrelated word pair (6) | 6 | 50.0 / 50.0 | 59.2 | 67.7 | 67.4 | 64.3 | 54.8 | 50.1 | 49.5 | 47.2 | 46.9 |
| exo-state-1s | standing (1), walking (1) | 1 | 50.0 / 50.0 | 72.0 | 58.3 | 72.6 | 67.7 | 62.0 | 55.9 | 48.1 | 46.3 | 46.8 |
| exo-state-2s | standing (1), walking (1) | 1 | 50.0 / 50.0 | 76.8 | 61.3 | 78.8 | 73.5 | 66.6 | 51.7 | 53.1 | 50.1 | 51.1 |
| exo-state-4s | standing (1), walking (1) | 1 | 50.0 / 50.0 | 80.5 | 61.0 | 82.1 | 79.9 | 72.2 | 54.4 | 50.8 | 47.0 | 48.9 |
| exo-transition-1s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / 50.0 | 90.9 | 87.5 | 92.7 | 88.5 | 72.2 | 56.6 | 43.5 | 48.0 | 49.0 |
| exo-transition-2s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / 50.0 | 92.8 | 90.4 | 95.9 | 91.8 | 73.2 | 56.3 | 44.5 | 48.7 | 50.0 |
| exo-transition-4s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / 50.0 | 93.4 | 97.1 | 98.7 | 92.4 | 80.4 | 49.3 | 49.0 | 50.0 | 49.3 |
| gal-friction-1s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 30.1 | 33.0 | 32.5 | 33.3 | 29.0 | 37.2 | 33.3 | 33.1 | 33.1 |
| gal-friction-2s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 32.3 | 32.7 | 37.6 | 33.3 | 30.8 | 34.9 | 32.9 | 32.7 | 32.7 |
| gal-friction-4s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 31.0 | 32.2 | 36.8 | 33.3 | 31.5 | 36.6 | 31.9 | 32.3 | 32.1 |
| gal-weight-1s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 46.2 | 50.4 | 50.8 | 48.7 | 49.0 | 47.9 | 52.0 | 53.1 | 52.4 |
| gal-weight-2s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 49.7 | 55.3 | 55.8 | 50.0 | 51.5 | 51.4 | 54.9 | 57.1 | 57.8 |
| gal-weight-4s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 49.7 | 56.0 | 53.7 | 49.9 | 50.1 | 52.8 | 58.1 | 61.0 | 53.9 |
| hbn-eyes-1s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 71.4 | 68.1 | 69.6 | – | – | 46.8 | – | – | – |
| hbn-eyes-2s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 73.1 | 68.9 | 73.3 | – | – | 47.4 | – | – | – |
| hbn-eyes-4s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 75.4 | 62.5 | 69.4 | – | – | 48.7 | – | – | – |
| hbn-foreground contrast-1s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / 25.0 | 26.8 | 28.3 | 29.3 | – | – | 24.0 | – | – | – |
| hbn-foreground contrast-2s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / 25.0 | 26.9 | 26.1 | 26.9 | – | – | 26.9 | – | – | – |
| hbn-task-1s | contrast change detection (14), movie watching (18), resting state (18), surround suppression (13) | 19 | 25.0 / 25.0 | 56.4 | 47.4 | 54.6 | – | – | 26.0 | – | – | – |
| hbn-task-2s | contrast change detection (14), movie watching (18), resting state (18), surround suppression (13) | 19 | 25.0 / 25.0 | 60.5 | 48.0 | 58.2 | – | – | 25.0 | – | – | – |
| lemon-eyes-1s | eyes closed (30), eyes open (30) | 30 | 50.0 / 50.0 | 73.7 | 76.0 | 72.1 | 73.1 | 68.1 | 46.4 | 50.3 | 50.4 | 50.1 |
| lemon-eyes-2s | eyes closed (30), eyes open (30) | 30 | 50.0 / 50.0 | 76.5 | 77.9 | 74.4 | 75.5 | 67.7 | 42.8 | 51.8 | 53.1 | 53.0 |
| lemon-eyes-4s | eyes closed (30), eyes open (30) | 30 | 50.0 / 50.0 | 78.5 | 80.2 | 76.2 | 79.4 | 71.0 | 42.2 | 54.3 | 56.1 | 55.7 |
| mom-task relevance-1s | task-irrelevant (2), task-relevant (2) | 2 | 50.0 / 50.0 | 76.1 | 77.1 | 75.3 | 76.5 | 72.2 | 50.7 | – | – | – |
| mom-task relevance-2s | task-irrelevant (2), task-relevant (2) | 2 | 50.0 / 50.0 | 95.2 | 96.0 | 95.7 | 94.7 | 93.4 | 46.0 | – | – | – |
| mom-trial type-2s | distractor (2), event (2), target (2) | 2 | 33.3 / 33.3 | 74.7 | 72.9 | 74.4 | 71.9 | 65.8 | 33.0 | – | – | – |
| photo-eyes-1s | eyes closed (10), eyes open (8) | 10 | 50.0 / 50.0 | 61.8 | 54.4 | 56.1 | 55.5 | 52.5 | 54.3 | 47.1 | 47.1 | 46.0 |
| photo-eyes-2s | eyes closed (10), eyes open (8) | 10 | 50.0 / 50.0 | 62.9 | 57.6 | 60.6 | 50.9 | 54.0 | 45.7 | 48.2 | 47.0 | 44.4 |
| photo-state-1s | photic stimulation (10), resting state (10) | 10 | 50.0 / 50.0 | 67.2 | 68.0 | 59.5 | 50.0 | 54.7 | 46.4 | 51.4 | 51.6 | 51.3 |
| photo-state-2s | photic stimulation (10), resting state (10) | 10 | 50.0 / 50.0 | 67.0 | 85.3 | 61.0 | 51.9 | 50.6 | 54.9 | 46.2 | 47.1 | 45.5 |
| photo-state-4s | photic stimulation (10), resting state (10) | 10 | 50.0 / 50.0 | 72.8 | 86.1 | 73.1 | 60.2 | 51.9 | 51.5 | 50.1 | 48.5 | 48.0 |
| sleep-sleep stage-1s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / 20.0 | 64.8 | 67.3 | 62.6 | – | – | 20.3 | – | – | – |
| sleep-sleep stage-2s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / 20.0 | 68.5 | 70.0 | 66.0 | – | – | 38.0 | – | – | – |
| sleep-sleep stage-4s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / 20.0 | 71.8 | 71.1 | 68.1 | – | – | 45.5 | – | – | – |
| surprise-task variant-1s | SiB task (1), SiD task (2) | 2 | 50.0 / 50.0 | 66.8 | 46.6 | 55.1 | 50.0 | 50.2 | 50.7 | 49.9 | 49.7 | 49.7 |
| surprise-trial type-1s | dummy probe (2), dummy surprise (2), probe (2), surprise (2) | 2 | 25.0 / 25.0 | 32.4 | 33.1 | 34.6 | 28.6 | 27.6 | 24.3 | 24.8 | 24.4 | 24.4 |
| vrnf-eyes-1s | eyes closed (2), eyes open (2) | 2 | 50.0 / 50.0 | 78.1 | 78.1 | 78.1 | 76.0 | 71.9 | 50.0 | 50.0 | 50.0 | 50.0 |
| vrnf-eyes-2s | eyes closed (2), eyes open (2) | 2 | 50.0 / 50.0 | 75.0 | 74.0 | 74.0 | 75.0 | 81.2 | 40.6 | 50.0 | 50.0 | 50.0 |
| vrnf-eyes-4s | eyes closed (2), eyes open (2) | 2 | 50.0 / 50.0 | 67.7 | 76.0 | 70.8 | 85.4 | 86.5 | 37.5 | 50.0 | 50.0 | 50.0 |
| vrnf-state-1s | neurofeedback task (2), resting state (2) | 2 | 50.0 / 50.0 | 67.0 | 62.0 | 62.0 | 61.4 | 60.3 | 51.1 | 47.1 | 47.4 | 49.7 |
| vrnf-state-2s | neurofeedback task (2), resting state (2) | 2 | 50.0 / 50.0 | 66.6 | 62.0 | 64.9 | 64.5 | 60.9 | 52.9 | 48.2 | 48.4 | 49.0 |
| vrnf-state-4s | neurofeedback task (2), resting state (2) | 2 | 50.0 / 50.0 | 60.6 | 55.4 | 58.2 | 57.8 | 58.6 | 50.8 | 45.3 | 47.4 | 47.9 |
| vrnf-valence-1s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / 33.3 | 26.6 | 34.4 | 32.1 | 31.8 | 34.0 | 29.7 | 32.3 | 33.3 | 32.8 |
| vrnf-valence-2s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / 33.3 | 31.9 | 35.1 | 29.0 | 31.9 | 33.9 | 32.3 | 32.8 | 32.8 | 33.3 |
| vrnf-valence-4s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / 33.3 | 32.8 | 35.2 | 37.7 | 32.3 | 37.1 | 33.3 | 33.3 | 33.9 | 34.9 |
| vwm-gender-1s | female (12), male (11) | 23 | 50.0 / 50.0 | 71.7 | 59.5 | 68.7 | 73.3 | 66.8 | 52.2 | 48.9 | 47.1 | 48.0 |
| vwm-gender-2s | female (12), male (11) | 23 | 50.0 / 50.0 | 74.4 | 62.9 | 71.6 | 76.5 | 66.1 | 48.4 | 41.4 | 42.9 | 43.8 |
| vwm-gender-4s | female (12), male (11) | 23 | 50.0 / 50.0 | 68.6 | 57.2 | 73.5 | 73.7 | 69.7 | 48.5 | 47.6 | 50.5 | 52.4 |
| vwm-trial phase-1s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / 33.3 | 72.5 | 76.0 | 72.7 | 71.9 | 56.1 | 32.7 | 32.7 | 32.3 | 32.0 |
| vwm-trial phase-2s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / 33.3 | 76.2 | 79.4 | 77.3 | 76.3 | 59.6 | 34.8 | 32.5 | 33.1 | 32.2 |

## D1h (109 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym-emotion-1s | angry (3), fearful (3), happy (mouth closed) (3), happy (mouth open) (3) | 3 | 25.0 / – | 25.2 | – | 26.0 | – | 26.2 | 21.9 | 24.6 | 25.0 | 24.6 |
| asym-eyes-1s | eyes closed (3), eyes open (3) | 3 | 50.0 / – | 60.1 | – | 78.1 | – | 69.1 | 37.5 | 51.0 | 51.3 | 50.8 |
| asym-eyes-2s | eyes closed (3), eyes open (3) | 3 | 50.0 / – | 72.9 | – | 87.3 | – | 74.4 | 41.4 | 51.6 | 52.6 | 53.4 |
| asym-eyes-4s | eyes closed (3), eyes open (3) | 3 | 50.0 / – | 82.0 | – | 93.8 | – | 71.9 | 35.2 | 56.8 | 54.7 | 55.2 |
| asym-face gender-1s | female face (3), male face (3) | 3 | 50.0 / – | 78.3 | – | 72.5 | – | 63.0 | 51.5 | 50.4 | 49.8 | 49.0 |
| asym-face race-1s | black face (3), white face (3) | 3 | 50.0 / – | 49.9 | – | 59.5 | – | 51.0 | 48.5 | 50.3 | 50.8 | 50.0 |
| asym-response hand-1s | left hand (3), right hand (3) | 3 | 50.0 / – | 48.8 | – | 55.3 | – | 47.8 | 50.2 | 48.6 | 50.2 | 50.8 |
| asym-task-1s | emotions (3), faces (3), houses (3), rest (3), words (3) | 3 | 20.0 / – | 66.0 | – | 67.0 | – | 35.0 | 22.1 | 23.4 | 23.2 | 22.1 |
| asym-word category-1s | animal word (3), non-animal word (3) | 3 | 50.0 / – | 69.3 | – | 65.6 | – | 61.6 | 55.7 | 54.3 | 49.0 | 49.5 |
| chbmit-seizure presence-1s | pre-seizure period (2), seizure (2) | 2 | 50.0 / – | 51.4 | – | 54.2 | – | 51.1 | 41.3 | – | – | – |
| chbmit-seizure presence-2s | pre-seizure period (2), seizure (2) | 2 | 50.0 / – | 53.4 | – | 52.9 | – | 51.2 | 40.5 | – | – | – |
| chbmit-seizure presence-4s | pre-seizure period (2), seizure (2) | 2 | 50.0 / – | 53.7 | – | 55.0 | – | 54.9 | 37.6 | – | – | – |
| cogbci-congruency-1s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / – | 52.7 | – | 59.3 | – | 55.1 | 50.7 | 49.9 | 50.0 | 50.2 |
| cogbci-congruency-2s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / – | 51.3 | – | 58.2 | – | 53.9 | 48.2 | 50.5 | 48.8 | 48.8 |
| cogbci-eyes-1s | eyes closed (4), eyes open (4) | 4 | 50.0 / – | 67.2 | – | 86.5 | – | 75.3 | 40.2 | 53.4 | 54.7 | 54.6 |
| cogbci-eyes-2s | eyes closed (4), eyes open (4) | 4 | 50.0 / – | 70.7 | – | 87.1 | – | 74.5 | 47.7 | 53.4 | 53.8 | 54.6 |
| cogbci-eyes-4s | eyes closed (4), eyes open (4) | 4 | 50.0 / – | 82.1 | – | 90.3 | – | 77.2 | 37.0 | 50.8 | 52.3 | 52.0 |
| cogbci-matb level-1s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 35.7 | – | 37.5 | – | 35.0 | 36.1 | 33.3 | 33.3 | 32.8 |
| cogbci-matb level-2s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 35.5 | – | 43.9 | – | 34.2 | 37.1 | 33.3 | 32.3 | 30.6 |
| cogbci-matb level-4s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 35.0 | – | 50.5 | – | 33.3 | 36.8 | 33.3 | 34.4 | 33.0 |
| cogbci-nback load-1s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / – | 41.4 | – | 44.0 | – | 39.5 | 31.7 | 36.4 | 35.3 | 36.5 |
| cogbci-nback load-2s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / – | 40.1 | – | 42.4 | – | 39.0 | 32.9 | 35.5 | 33.6 | 34.5 |
| cogbci-nback target-1s | non-target digit (4), target digit (4) | 4 | 50.0 / – | 78.0 | – | 79.7 | – | 73.0 | 53.0 | 50.6 | 48.5 | 48.5 |
| cogbci-nback target-2s | non-target digit (4), target digit (4) | 4 | 50.0 / – | 78.7 | – | 78.2 | – | 65.5 | 53.3 | 51.0 | 48.3 | 48.4 |
| cogbci-response outcome-1s | correct response (4), incorrect response (4) | 4 | 50.0 / – | 48.9 | – | 50.4 | – | 48.8 | 47.9 | 52.3 | 52.6 | 52.8 |
| cogbci-response outcome-2s | correct response (4), incorrect response (4) | 4 | 50.0 / – | 50.2 | – | 51.7 | – | 51.8 | 51.1 | 51.1 | 50.3 | 50.8 |
| cogbci-task-1s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), resting state (4) | 4 | 20.0 / – | 79.1 | – | 71.8 | – | 44.3 | 16.6 | 20.2 | 21.1 | 21.6 |
| cogbci-task-2s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), resting state (4) | 4 | 20.0 / – | 81.4 | – | 74.3 | – | 48.1 | 19.9 | 16.6 | 17.0 | 16.6 |
| cogbci-task-4s | MATB task (4), psychomotor vigilance task (4), resting state (4) | 4 | 33.3 / – | 93.2 | – | 94.0 | – | 55.0 | 33.5 | 29.4 | 32.7 | 32.2 |
| dementia-diagnosis-1s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / – | 47.4 | – | 40.1 | – | 44.7 | 35.5 | 29.6 | 30.6 | 31.4 |
| dementia-diagnosis-2s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / – | 42.3 | – | 40.8 | – | 46.4 | 42.3 | 31.7 | 31.2 | 30.4 |
| dementia-diagnosis-4s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / – | 47.1 | – | 39.4 | – | 45.9 | 46.8 | 32.4 | 28.4 | 27.3 |
| dementia-gender-1s | female (7), male (3) | 10 | 50.0 / – | 50.8 | – | 53.4 | – | 48.2 | 50.4 | 52.5 | 49.8 | 51.6 |
| dementia-gender-2s | female (7), male (3) | 10 | 50.0 / – | 45.4 | – | 52.7 | – | 46.4 | 56.2 | 45.6 | 43.7 | 43.1 |
| dementia-gender-4s | female (7), male (3) | 10 | 50.0 / – | 46.6 | – | 53.5 | – | 50.8 | 58.6 | 38.9 | 46.0 | 41.4 |
| deprest-eyes-1s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 87.7 | – | 89.2 | – | 73.7 | 45.0 | – | – | – |
| deprest-eyes-2s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 88.2 | – | 91.7 | – | 71.3 | 42.7 | – | – | – |
| deprest-eyes-4s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 88.5 | – | 91.8 | – | 71.6 | 38.1 | – | – | – |
| deprest-gender-1s | female (12), male (6) | 18 | 50.0 / – | 58.5 | – | 63.0 | – | 54.6 | 47.0 | – | – | – |
| deprest-gender-2s | female (12), male (6) | 18 | 50.0 / – | 59.7 | – | 61.9 | – | 54.9 | 50.4 | – | – | – |
| deprest-gender-4s | female (12), male (6) | 18 | 50.0 / – | 58.2 | – | 60.5 | – | 54.5 | 49.8 | – | – | – |
| dortmund-eyes-1s | eyes closed (91), eyes open (91) | 91 | 50.0 / – | 75.2 | – | 82.7 | – | 71.6 | 46.0 | 51.9 | 51.0 | 51.3 |
| dortmund-eyes-2s | eyes closed (91), eyes open (91) | 91 | 50.0 / – | 80.8 | – | 86.6 | – | 74.4 | 48.6 | 52.3 | 52.1 | 52.2 |
| dortmund-eyes-4s | eyes closed (91), eyes open (91) | 91 | 50.0 / – | 86.2 | – | 89.5 | – | 76.5 | 43.7 | 54.5 | 53.9 | 53.9 |
| dortmund-gender-1s | female (55), male (36) | 91 | 50.0 / – | 62.5 | – | 64.0 | – | 55.4 | 46.6 | 53.5 | 53.0 | 52.9 |
| dortmund-gender-2s | female (55), male (36) | 91 | 50.0 / – | 65.2 | – | 67.7 | – | 60.3 | 46.0 | 51.1 | 50.3 | 50.4 |
| dortmund-gender-4s | female (55), male (36) | 91 | 50.0 / – | 65.2 | – | 67.8 | – | 55.2 | 48.1 | 49.8 | 49.5 | 49.7 |
| dortmund-session part-1s | beginning of the session (91), end of the session (91) | 91 | 50.0 / – | 70.1 | – | 68.0 | – | 59.0 | 46.7 | 50.7 | 50.5 | 50.5 |
| dortmund-session part-2s | beginning of the session (91), end of the session (91) | 91 | 50.0 / – | 72.8 | – | 70.7 | – | 59.3 | 48.4 | 51.1 | 49.9 | 49.8 |
| dortmund-session part-4s | beginning of the session (91), end of the session (91) | 91 | 50.0 / – | 76.5 | – | 74.9 | – | 60.7 | 49.4 | 52.5 | 51.8 | 51.4 |
| erpcore-arrow direction-1s | left (6), right (6) | 6 | 50.0 / – | 50.2 | – | 65.0 | – | 52.2 | 49.3 | 50.0 | 49.6 | 50.1 |
| erpcore-congruency-1s | congruent arrows (6), incongruent arrows (6) | 6 | 50.0 / – | 57.1 | – | 69.2 | – | 61.2 | 45.7 | 49.0 | 49.2 | 49.1 |
| erpcore-gender-1s | female (5), male (1) | 6 | 50.0 / – | 58.9 | – | 61.3 | – | 58.1 | 44.5 | 52.0 | 52.3 | 51.9 |
| erpcore-oddball target-1s | non-target letter (6), target letter (6) | 6 | 50.0 / – | 54.3 | – | 66.4 | – | 55.8 | 46.7 | 52.1 | 51.6 | 51.5 |
| erpcore-response outcome-1s | correct response (6), incorrect response (6) | 6 | 50.0 / – | 63.1 | – | 58.6 | – | 55.6 | 43.2 | 45.5 | 45.4 | 45.0 |
| erpcore-scrambling-1s | intact image (6), scrambled image (6) | 6 | 50.0 / – | 61.6 | – | 72.7 | – | 57.2 | 56.3 | 50.5 | 50.4 | 50.9 |
| erpcore-search side-1s | left (6), right (6) | 6 | 50.0 / – | 50.1 | – | 60.6 | – | 51.4 | 50.6 | 50.9 | 51.8 | 51.6 |
| erpcore-stimulus category-1s | car (6), face (6) | 6 | 50.0 / – | 53.9 | – | 60.1 | – | 51.8 | 51.6 | 49.5 | 50.1 | 50.0 |
| erpcore-task-1s | face and car perception task (6), flanker task (6), letter oddball task (6), visual search task (6), word pair judgment task (6) | 6 | 20.0 / – | 56.6 | – | 55.0 | – | 39.2 | 20.0 | 20.2 | 20.9 | 20.9 |
| erpcore-word relation-1s | related word pair (6), unrelated word pair (6) | 6 | 50.0 / – | 56.9 | – | 67.4 | – | 54.1 | 50.6 | 49.5 | 48.3 | 47.5 |
| exo-state-1s | standing (1), walking (1) | 1 | 50.0 / – | 71.7 | – | 72.6 | – | 54.5 | 54.8 | 48.1 | 45.9 | 46.8 |
| exo-state-2s | standing (1), walking (1) | 1 | 50.0 / – | 77.2 | – | 78.8 | – | 59.9 | 52.0 | 53.1 | 50.0 | 50.5 |
| exo-state-4s | standing (1), walking (1) | 1 | 50.0 / – | 80.3 | – | 82.1 | – | 58.0 | 53.1 | 50.8 | 48.4 | 49.5 |
| exo-transition-1s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / – | 71.5 | – | 92.7 | – | 63.5 | 53.4 | 43.5 | 48.3 | 49.2 |
| exo-transition-2s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / – | 75.7 | – | 95.9 | – | 76.6 | 57.9 | 44.5 | 48.5 | 49.1 |
| exo-transition-4s | stop-to-walk transition (1), walk-to-stop transition (1) | 1 | 50.0 / – | 80.9 | – | 98.7 | – | 71.8 | 50.4 | 49.0 | 49.3 | 48.5 |
| gal-friction-1s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / – | 32.1 | – | 32.5 | – | 30.7 | 27.9 | 33.3 | 33.1 | 33.1 |
| gal-friction-2s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / – | 33.5 | – | 37.6 | – | 31.6 | 36.8 | 32.9 | 32.6 | 32.6 |
| gal-friction-4s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / – | 32.7 | – | 36.8 | – | 30.0 | 34.4 | 31.9 | 32.1 | 32.1 |
| gal-weight-1s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / – | 46.5 | – | 50.8 | – | 50.3 | 49.7 | 52.0 | 56.5 | 54.1 |
| gal-weight-2s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / – | 51.8 | – | 55.8 | – | 50.8 | 52.6 | 54.9 | 59.5 | 56.7 |
| gal-weight-4s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / – | 49.8 | – | 53.7 | – | 47.2 | 51.6 | 58.1 | 51.9 | 51.3 |
| hbn-eyes-1s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 64.3 | – | 69.6 | – | – | 46.6 | – | – | – |
| hbn-eyes-2s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 68.1 | – | 73.3 | – | – | 47.8 | – | – | – |
| hbn-eyes-4s | eyes closed (18), eyes open (18) | 18 | 50.0 / – | 73.4 | – | 69.4 | – | – | 49.9 | – | – | – |
| hbn-foreground contrast-1s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / – | 26.6 | – | 29.3 | – | – | 24.3 | – | – | – |
| hbn-foreground contrast-2s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / – | 26.4 | – | 26.9 | – | – | 25.9 | – | – | – |
| hbn-task-1s | contrast change detection (14), movie watching (18), resting state (18), surround suppression (13) | 19 | 25.0 / – | 56.2 | – | 54.6 | – | – | 25.6 | – | – | – |
| hbn-task-2s | contrast change detection (14), movie watching (18), resting state (18), surround suppression (13) | 19 | 25.0 / – | 60.4 | – | 58.2 | – | – | 25.4 | – | – | – |
| lemon-eyes-1s | eyes closed (30), eyes open (30) | 30 | 50.0 / – | 67.7 | – | 72.1 | – | 62.7 | 45.9 | 50.3 | 50.4 | 50.0 |
| lemon-eyes-2s | eyes closed (30), eyes open (30) | 30 | 50.0 / – | 70.5 | – | 74.4 | – | 61.0 | 43.2 | 51.8 | 52.9 | 52.5 |
| lemon-eyes-4s | eyes closed (30), eyes open (30) | 30 | 50.0 / – | 75.3 | – | 76.2 | – | 60.2 | 42.1 | 54.3 | 55.7 | 55.0 |
| mom-task relevance-1s | task-irrelevant (2), task-relevant (2) | 2 | 50.0 / – | 75.9 | – | 75.3 | – | 71.9 | 51.5 | – | – | – |
| mom-task relevance-2s | task-irrelevant (2), task-relevant (2) | 2 | 50.0 / – | 95.2 | – | 95.7 | – | 93.5 | 45.0 | – | – | – |
| mom-trial type-2s | distractor (2), event (2), target (2) | 2 | 33.3 / – | 66.4 | – | 74.4 | – | 63.3 | 32.7 | – | – | – |
| photo-eyes-1s | eyes closed (10), eyes open (8) | 10 | 50.0 / – | 58.8 | – | 56.1 | – | 50.7 | 50.4 | 47.1 | 46.5 | 46.1 |
| photo-eyes-2s | eyes closed (10), eyes open (8) | 10 | 50.0 / – | 58.0 | – | 60.6 | – | 49.4 | 45.7 | 48.2 | 43.9 | 44.8 |
| photo-state-1s | photic stimulation (10), resting state (10) | 10 | 50.0 / – | 68.4 | – | 59.5 | – | 51.0 | 47.1 | 51.4 | 50.9 | 50.9 |
| photo-state-2s | photic stimulation (10), resting state (10) | 10 | 50.0 / – | 66.1 | – | 61.0 | – | 51.3 | 53.0 | 46.2 | 48.8 | 48.8 |
| photo-state-4s | photic stimulation (10), resting state (10) | 10 | 50.0 / – | 72.3 | – | 73.1 | – | 49.8 | 51.0 | 50.1 | 47.7 | 47.8 |
| sleep-sleep stage-1s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / – | 63.9 | – | 62.6 | – | – | 20.7 | – | – | – |
| sleep-sleep stage-2s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / – | 67.1 | – | 66.0 | – | – | 31.9 | – | – | – |
| sleep-sleep stage-4s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3) | 3 | 20.0 / – | 70.3 | – | 68.1 | – | – | 43.0 | – | – | – |
| surprise-task variant-1s | SiB task (1), SiD task (2) | 2 | 50.0 / – | 64.3 | – | 55.1 | – | 51.4 | 50.1 | 49.9 | 49.8 | 49.8 |
| surprise-trial type-1s | dummy probe (2), dummy surprise (2), probe (2), surprise (2) | 2 | 25.0 / – | 30.2 | – | 34.6 | – | 28.0 | 24.4 | 24.8 | 25.0 | 24.1 |
| vrnf-eyes-1s | eyes closed (2), eyes open (2) | 2 | 50.0 / – | 66.7 | – | 78.1 | – | 68.2 | 42.2 | 50.0 | 50.0 | 50.0 |
| vrnf-eyes-2s | eyes closed (2), eyes open (2) | 2 | 50.0 / – | 74.0 | – | 74.0 | – | 65.6 | 35.9 | 50.0 | 50.0 | 50.0 |
| vrnf-eyes-4s | eyes closed (2), eyes open (2) | 2 | 50.0 / – | 68.8 | – | 70.8 | – | 66.7 | 39.1 | 50.0 | 50.0 | 50.0 |
| vrnf-state-1s | neurofeedback task (2), resting state (2) | 2 | 50.0 / – | 65.6 | – | 62.0 | – | 56.7 | 54.9 | 47.1 | 43.4 | 46.6 |
| vrnf-state-2s | neurofeedback task (2), resting state (2) | 2 | 50.0 / – | 63.6 | – | 64.9 | – | 59.5 | 50.0 | 48.2 | 48.7 | 49.2 |
| vrnf-state-4s | neurofeedback task (2), resting state (2) | 2 | 50.0 / – | 60.3 | – | 58.2 | – | 53.1 | 50.3 | 45.3 | 46.7 | 47.9 |
| vrnf-valence-1s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / – | 25.6 | – | 32.1 | – | 33.2 | 31.5 | 32.3 | 33.3 | 32.8 |
| vrnf-valence-2s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / – | 30.4 | – | 29.0 | – | 32.9 | 31.0 | 32.8 | 33.1 | 33.3 |
| vrnf-valence-4s | control feedback (2), negative feedback (2), positive feedback (2) | 2 | 33.3 / – | 32.7 | – | 37.7 | – | 36.8 | 32.5 | 33.3 | 33.6 | 34.4 |
| vwm-gender-1s | female (12), male (11) | 23 | 50.0 / – | 71.0 | – | 68.7 | – | 60.9 | 52.2 | 48.9 | 48.4 | 48.8 |
| vwm-gender-2s | female (12), male (11) | 23 | 50.0 / – | 73.3 | – | 71.6 | – | 62.3 | 50.4 | 41.4 | 43.4 | 44.1 |
| vwm-gender-4s | female (12), male (11) | 23 | 50.0 / – | 66.1 | – | 73.5 | – | 57.7 | 46.2 | 47.6 | 50.7 | 52.7 |
| vwm-trial phase-1s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / – | 72.5 | – | 72.7 | – | 57.0 | 32.8 | 32.7 | 32.7 | 32.0 |
| vwm-trial phase-2s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / – | 76.2 | – | 77.3 | – | 58.1 | 34.0 | 32.5 | 33.3 | 32.3 |

## D2 (100 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym-emotion-1s | angry (3), fearful (3), happy (mouth closed) (3), happy (mouth open) (3) | 3 | 25.0 / 25.0 | 25.0 | 27.4 | 26.8 | 22.0 | 27.9 | 26.6 | 25.5 | 24.7 | 23.8 |
| asym-face gender-1s | female face (3), male face (3) | 3 | 50.0 / 50.0 | 80.0 | 80.4 | 72.8 | 78.2 | 64.7 | 55.2 | 50.2 | 50.9 | 49.2 |
| asym-face race-1s | black face (3), white face (3) | 3 | 50.0 / 50.0 | 49.4 | 64.0 | 58.5 | 61.9 | 50.4 | 46.9 | 46.9 | 47.2 | 46.3 |
| asym-response hand-1s | left hand (3), right hand (3) | 3 | 50.0 / 50.0 | 49.4 | 62.8 | 55.8 | 59.6 | 47.9 | 49.5 | 48.6 | 50.3 | 51.0 |
| asym-word category-1s | animal word (3), non-animal word (3) | 3 | 50.0 / 50.0 | 72.6 | 81.0 | 65.2 | 74.2 | 58.7 | 58.8 | 51.3 | 49.0 | 46.2 |
| cogbci-congruency-1s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / 50.0 | 52.6 | 60.5 | 59.3 | 54.2 | 55.9 | 50.7 | 50.0 | 49.6 | 49.8 |
| cogbci-congruency-2s | congruent arrows (4), incongruent arrows (4) | 4 | 50.0 / 50.0 | 51.6 | 62.9 | 58.1 | 57.1 | 55.8 | 48.5 | 50.5 | 49.2 | 49.4 |
| cogbci-nback load-1s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / 33.3 | 43.1 | 40.5 | 44.0 | 38.9 | 39.8 | 31.9 | 36.4 | 35.4 | 36.4 |
| cogbci-nback load-2s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / 33.3 | 42.5 | 44.4 | 42.4 | 39.2 | 40.7 | 32.6 | 35.5 | 34.2 | 34.6 |
| cogbci-nback target-1s | non-target digit (4), target digit (4) | 4 | 50.0 / 50.0 | 77.7 | 81.0 | 79.7 | 76.2 | 65.0 | 53.2 | 50.6 | 48.5 | 48.5 |
| cogbci-nback target-2s | non-target digit (4), target digit (4) | 4 | 50.0 / 50.0 | 78.3 | 80.6 | 78.2 | 74.1 | 70.2 | 53.1 | 51.0 | 48.5 | 48.5 |
| cogbci-response outcome-1s | correct response (4), incorrect response (4) | 4 | 50.0 / 50.0 | 50.5 | 50.0 | 50.4 | 50.0 | 50.3 | 46.5 | 52.3 | 53.1 | 53.0 |
| cogbci-response outcome-2s | correct response (4), incorrect response (4) | 4 | 50.0 / 50.0 | 50.2 | 50.0 | 51.7 | 50.0 | 49.7 | 50.8 | 51.1 | 49.7 | 50.6 |
| dementia-diagnosis-1s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 47.5 | 54.6 | 40.1 | 50.5 | 44.6 | 37.5 | 29.6 | 31.1 | 31.7 |
| dementia-diagnosis-2s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 42.6 | 55.2 | 40.8 | 49.1 | 44.9 | 43.3 | 31.7 | 30.5 | 29.3 |
| dementia-diagnosis-4s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2) | 10 | 33.3 / 33.3 | 47.0 | 59.1 | 39.4 | 51.7 | 42.9 | 47.1 | 32.4 | 28.9 | 27.7 |
| dementia-gender-1s | female (7), male (3) | 10 | 50.0 / 50.0 | 46.9 | 48.9 | 53.4 | 45.5 | 46.5 | 51.9 | 52.5 | 49.6 | 49.9 |
| dementia-gender-2s | female (7), male (3) | 10 | 50.0 / 50.0 | 44.9 | 45.1 | 52.7 | 36.6 | 44.1 | 57.1 | 45.6 | 43.9 | 43.4 |
| dementia-gender-4s | female (7), male (3) | 10 | 50.0 / 50.0 | 42.3 | 45.8 | 53.5 | 40.9 | 44.7 | 59.8 | 38.9 | 46.6 | 42.5 |
| deprest-eyes-1s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 88.2 | 90.3 | 89.2 | 84.7 | 82.1 | 42.8 | – | – | – |
| deprest-eyes-2s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 91.2 | 90.7 | 91.7 | 89.1 | 81.9 | 41.7 | – | – | – |
| deprest-eyes-4s | eyes closed (18), eyes open (18) | 18 | 50.0 / 50.0 | 91.4 | 91.7 | 91.8 | 91.1 | 90.1 | 38.4 | – | – | – |
| deprest-gender-1s | female (12), male (6) | 18 | 50.0 / 50.0 | 58.8 | 59.1 | 63.0 | 67.9 | 56.6 | 50.1 | – | – | – |
| deprest-gender-2s | female (12), male (6) | 18 | 50.0 / 50.0 | 60.0 | 62.0 | 61.9 | 69.5 | 56.3 | 51.0 | – | – | – |
| deprest-gender-4s | female (12), male (6) | 18 | 50.0 / 50.0 | 58.2 | 61.7 | 60.5 | 64.9 | 56.8 | 52.5 | – | – | – |
| dortmund-eyes-1s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 82.8 | 85.4 | 82.9 | 83.7 | 79.0 | 47.4 | 51.9 | 51.4 | 51.4 |
| dortmund-eyes-2s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 86.3 | 88.1 | 87.1 | 87.3 | 81.6 | 49.0 | 52.8 | 53.2 | 52.9 |
| dortmund-eyes-4s | eyes closed (91), eyes open (91) | 91 | 50.0 / 50.0 | 88.4 | 89.3 | 89.2 | 90.8 | 88.8 | 44.0 | 54.4 | 54.1 | 54.0 |
| dortmund-gender-1s | female (55), male (36) | 91 | 50.0 / 50.0 | 64.9 | 77.5 | 64.0 | 69.9 | 62.5 | 45.8 | 52.5 | 52.3 | 52.3 |
| dortmund-gender-2s | female (55), male (36) | 91 | 50.0 / 50.0 | 66.2 | 76.3 | 67.4 | 72.9 | 64.9 | 46.5 | 50.9 | 50.8 | 50.7 |
| dortmund-gender-4s | female (55), male (36) | 91 | 50.0 / 50.0 | 65.3 | 76.8 | 67.2 | 75.6 | 67.9 | 47.8 | 50.6 | 50.4 | 50.5 |
| dortmund-session part-1s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 70.5 | 74.1 | 67.8 | 72.2 | 59.9 | 46.8 | 50.4 | 50.4 | 50.2 |
| dortmund-session part-2s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 73.9 | 76.3 | 71.9 | 78.6 | 61.4 | 47.9 | 50.9 | 50.3 | 49.8 |
| dortmund-session part-4s | beginning of the session (91), end of the session (91) | 91 | 50.0 / 50.0 | 76.4 | 75.6 | 74.7 | 85.0 | 68.1 | 50.0 | 53.1 | 51.9 | 51.6 |
| erpcore-arrow direction-1s | left (6), right (6) | 6 | 50.0 / 50.0 | 49.2 | 68.1 | 66.1 | 58.9 | 51.1 | 49.2 | 50.8 | 50.4 | 49.8 |
| erpcore-congruency-1s | congruent arrows (6), incongruent arrows (6) | 6 | 50.0 / 50.0 | 54.9 | 69.9 | 69.7 | 66.9 | 60.8 | 45.8 | 49.0 | 48.9 | 49.0 |
| erpcore-gender-1s | female (5), male (1) | 6 | 50.0 / 50.0 | 59.5 | 76.5 | 61.1 | 73.8 | 69.1 | 43.6 | 52.0 | 52.4 | 52.3 |
| erpcore-oddball target-1s | non-target letter (6), target letter (6) | 6 | 50.0 / 50.0 | 60.8 | 61.9 | 68.5 | 51.6 | 58.1 | 44.3 | 53.4 | 51.7 | 52.3 |
| erpcore-response outcome-1s | correct response (6), incorrect response (6) | 6 | 50.0 / 50.0 | 63.0 | 58.4 | 58.4 | 52.6 | 56.0 | 44.2 | 46.4 | 46.9 | 47.1 |
| erpcore-scrambling-1s | intact image (6), scrambled image (6) | 6 | 50.0 / 50.0 | 66.0 | 75.1 | 72.0 | 70.2 | 58.6 | 56.6 | 50.3 | 50.8 | 51.4 |
| erpcore-search side-1s | left (6), right (6) | 6 | 50.0 / 50.0 | 50.2 | 69.3 | 61.8 | 57.7 | 52.1 | 50.8 | 53.5 | 53.9 | 54.8 |
| erpcore-stimulus category-1s | car (6), face (6) | 6 | 50.0 / 50.0 | 55.0 | 64.0 | 59.5 | 59.3 | 51.8 | 53.2 | 50.0 | 49.2 | 49.2 |
| erpcore-task-1s | face and car perception task (6), flanker task (6), letter oddball task (6), visual search task (6), word pair judgment task (6) | 6 | 20.0 / 20.0 | 58.9 | 58.7 | 55.3 | 57.9 | 31.2 | 19.4 | 21.0 | 21.4 | 21.2 |
| erpcore-word relation-1s | related word pair (6), unrelated word pair (6) | 6 | 50.0 / 50.0 | 57.3 | 67.8 | 66.1 | 63.2 | 54.4 | 49.2 | 51.5 | 50.6 | 50.3 |
| gal-friction-1s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 30.2 | 33.0 | 32.5 | 33.3 | 30.8 | 33.4 | 33.3 | 33.2 | 33.2 |
| gal-friction-2s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 32.6 | 32.7 | 37.6 | 33.3 | 31.4 | 34.4 | 32.9 | 32.6 | 32.6 |
| gal-friction-4s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1) | 1 | 33.3 / 33.3 | 31.2 | 32.2 | 36.8 | 33.3 | 31.6 | 35.9 | 31.9 | 32.1 | 32.0 |
| gal-weight-1s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 46.2 | 50.4 | 50.8 | 48.7 | 48.0 | 47.6 | 52.0 | 54.2 | 52.9 |
| gal-weight-2s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 50.2 | 55.3 | 55.8 | 50.0 | 50.2 | 51.7 | 54.9 | 59.5 | 58.0 |
| gal-weight-4s | light object (165g) (1), medium object (330g) (1) | 1 | 50.0 / 50.0 | 50.0 | 56.0 | 53.7 | 49.9 | 50.0 | 53.0 | 58.1 | 58.1 | 53.5 |
| mom-task relevance-2s | task-irrelevant (2), task-relevant (2) | 2 | 50.0 / 50.0 | 95.2 | 96.0 | 95.7 | 94.7 | 93.4 | 46.1 | – | – | – |
| mom-trial type-2s | distractor (2), event (2), target (2) | 2 | 33.3 / 33.3 | 74.7 | 72.9 | 74.4 | 71.9 | 65.8 | 32.6 | – | – | – |
| surprise-task variant-1s | SiB task (1), SiD task (2) | 2 | 50.0 / 50.0 | 67.2 | 46.6 | 55.1 | 50.0 | 50.3 | 50.7 | 49.9 | 49.7 | 49.8 |
| surprise-trial type-1s | dummy probe (2), dummy surprise (2), probe (2), surprise (2) | 2 | 25.0 / 25.0 | 32.3 | 32.4 | 33.8 | 29.2 | 28.4 | 23.2 | 24.3 | 24.0 | 23.6 |
| vwm-gender-1s | female (12), male (11) | 23 | 50.0 / 50.0 | 71.7 | 59.5 | 68.7 | 73.3 | 66.7 | 52.0 | 48.9 | 47.3 | 48.1 |
| vwm-gender-2s | female (12), male (11) | 23 | 50.0 / 50.0 | 74.4 | 62.9 | 71.6 | 76.5 | 66.1 | 48.6 | 41.4 | 42.7 | 43.7 |
| vwm-gender-4s | female (12), male (11) | 23 | 50.0 / 50.0 | 68.6 | 57.2 | 73.5 | 73.7 | 69.6 | 48.2 | 47.6 | 51.2 | 52.8 |
| vwm-trial phase-1s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / 33.3 | 72.6 | 76.0 | 72.7 | 71.9 | 56.3 | 32.8 | 32.7 | 32.2 | 31.7 |
| vwm-trial phase-2s | baseline (23), delay (23), encoding (23) | 23 | 33.3 / 33.3 | 76.2 | 79.4 | 77.3 | 76.3 | 59.7 | 34.1 | 32.5 | 33.1 | 32.4 |
| asym-face gender + response hand-1s | female face / left hand (3), female face / right hand (3), male face / left hand (3), male face / right hand (3) | 3 | 25.0 / 25.0 | 39.6 | 54.5 | 45.3 | 48.9 | 31.7 | 28.8 | 28.2 | 29.2 | 29.5 |
| asym-face race + response hand-1s | black face / left hand (3), black face / right hand (3), white face / left hand (3), white face / right hand (3) | 3 | 25.0 / 25.0 | 26.0 | 40.8 | 32.5 | 34.5 | 24.2 | 27.2 | 23.5 | 29.4 | 26.9 |
| asym-response hand + word category-1s | left hand / animal word (3), left hand / non-animal word (3), right hand / animal word (3), right hand / non-animal word (3) | 3 | 25.0 / 25.0 | 37.2 | 53.5 | 39.8 | 47.2 | 28.6 | 33.2 | 27.9 | 26.3 | 24.8 |
| cogbci-congruency + response outcome-1s | congruent arrows / correct response (4), congruent arrows / incorrect response (3), incongruent arrows / correct response (4), incongruent arrows / incorrect response (4) | 4 | 25.0 / 25.0 | 26.2 | 30.9 | 30.5 | 27.5 | 28.0 | 23.5 | 30.2 | 29.0 | 30.1 |
| cogbci-congruency + response outcome-2s | congruent arrows / correct response (4), congruent arrows / incorrect response (3), incongruent arrows / correct response (4), incongruent arrows / incorrect response (4) | 4 | 25.0 / 25.0 | 25.6 | 32.6 | 30.4 | 28.8 | 27.0 | 24.7 | 22.3 | 23.0 | 24.1 |
| cogbci-nback load + nback target-1s | 0-back / non-target digit (4), 0-back / target digit (4), 1-back / non-target digit (4), 1-back / target digit (4), 2-back / non-target digit (4), 2-back / target digit (4) | 4 | 16.7 / 16.7 | 32.7 | 32.1 | 34.3 | 30.0 | 26.3 | 17.3 | 18.5 | 17.2 | 18.0 |
| cogbci-nback load + nback target-2s | 0-back / non-target digit (4), 0-back / target digit (4), 1-back / non-target digit (4), 1-back / target digit (4), 2-back / non-target digit (4), 2-back / target digit (4) | 4 | 16.7 / 16.7 | 32.2 | 35.0 | 32.1 | 28.9 | 28.5 | 17.5 | 18.0 | 16.3 | 16.4 |
| dementia-diagnosis + gender-1s | Alzheimer's disease / female (4), frontotemporal dementia / female (2), frontotemporal dementia / male (2), healthy control / female (1), healthy control / male (1) | 10 | 16.7 / 20.0 | 20.6 | 29.3 | 19.8 | 15.7 | 19.0 | 17.5 | 15.2 | 14.8 | 12.5 |
| dementia-diagnosis + gender-2s | Alzheimer's disease / female (4), frontotemporal dementia / female (2), frontotemporal dementia / male (2), healthy control / female (1), healthy control / male (1) | 10 | 16.7 / 20.0 | 17.8 | 26.0 | 16.7 | 7.0 | 17.4 | 22.1 | 10.3 | 10.4 | 9.0 |
| dementia-diagnosis + gender-4s | Alzheimer's disease / female (4), frontotemporal dementia / female (2), frontotemporal dementia / male (2), healthy control / female (1), healthy control / male (1) | 10 | 16.7 / 20.0 | 16.7 | 36.3 | 13.2 | 14.7 | 16.3 | 24.9 | 11.3 | 18.4 | 14.9 |
| deprest-eyes + gender-1s | eyes closed / female (12), eyes closed / male (6), eyes open / female (12), eyes open / male (6) | 18 | 25.0 / 25.0 | 52.8 | 54.3 | 56.0 | 58.3 | 46.4 | 20.9 | – | – | – |
| deprest-eyes + gender-2s | eyes closed / female (12), eyes closed / male (6), eyes open / female (12), eyes open / male (6) | 18 | 25.0 / 25.0 | 56.9 | 57.0 | 57.5 | 63.5 | 46.5 | 20.6 | – | – | – |
| deprest-eyes + gender-4s | eyes closed / female (12), eyes closed / male (6), eyes open / female (12), eyes open / male (6) | 18 | 25.0 / 25.0 | 55.1 | 57.7 | 57.2 | 61.4 | 51.0 | 19.8 | – | – | – |
| dortmund-eyes + gender-1s | eyes closed / female (55), eyes closed / male (36), eyes open / female (54), eyes open / male (36) | 91 | 25.0 / 25.0 | 54.1 | 65.0 | 53.0 | 59.3 | 49.0 | 22.1 | 27.3 | 27.8 | 27.4 |
| dortmund-eyes + gender-2s | eyes closed / female (55), eyes closed / male (36), eyes open / female (55), eyes open / male (36) | 91 | 25.0 / 25.0 | 59.3 | 67.8 | 58.8 | 63.2 | 52.8 | 20.9 | 28.5 | 28.2 | 28.2 |
| dortmund-eyes + gender-4s | eyes closed / female (55), eyes closed / male (36), eyes open / female (55), eyes open / male (36) | 91 | 25.0 / 25.0 | 57.1 | 68.2 | 58.5 | 68.7 | 60.7 | 21.1 | 27.3 | 27.9 | 27.6 |
| dortmund-eyes + session part-1s | eyes closed / beginning of the session (90), eyes closed / end of the session (87), eyes open / beginning of the session (89), eyes open / end of the session (89) | 91 | 25.0 / 25.0 | 59.6 | 64.6 | 57.1 | 61.3 | 47.8 | 22.0 | 26.0 | 25.7 | 25.4 |
| dortmund-eyes + session part-2s | eyes closed / beginning of the session (90), eyes closed / end of the session (88), eyes open / beginning of the session (90), eyes open / end of the session (87) | 91 | 25.0 / 25.0 | 65.4 | 66.9 | 64.7 | 69.3 | 49.7 | 24.8 | 26.6 | 27.3 | 26.4 |
| dortmund-eyes + session part-4s | eyes closed / beginning of the session (89), eyes closed / end of the session (89), eyes open / beginning of the session (90), eyes open / end of the session (89) | 91 | 25.0 / 25.0 | 67.9 | 67.6 | 67.1 | 78.3 | 60.1 | 22.2 | 28.6 | 28.1 | 28.2 |
| dortmund-gender + session part-1s | female / beginning of the session (54), female / end of the session (55), male / beginning of the session (36), male / end of the session (36) | 91 | 25.0 / 25.0 | 44.8 | 57.6 | 42.9 | 49.6 | 37.5 | 21.1 | 28.2 | 28.1 | 28.7 |
| dortmund-gender + session part-2s | female / beginning of the session (55), female / end of the session (55), male / beginning of the session (36), male / end of the session (36) | 91 | 25.0 / 25.0 | 47.4 | 57.2 | 47.5 | 57.4 | 40.7 | 22.5 | 25.2 | 25.4 | 25.0 |
| dortmund-gender + session part-4s | female / beginning of the session (55), female / end of the session (55), male / beginning of the session (36), male / end of the session (36) | 91 | 25.0 / 25.0 | 50.2 | 57.9 | 51.3 | 63.6 | 46.6 | 23.0 | 27.2 | 27.5 | 27.6 |
| erpcore-arrow direction + congruency-1s | left / congruent arrows (6), left / incongruent arrows (6), right / congruent arrows (6), right / incongruent arrows (6) | 6 | 25.0 / 25.0 | 26.5 | 53.5 | 51.0 | 39.9 | 31.9 | 24.6 | 24.5 | 25.6 | 25.6 |
| erpcore-arrow direction + gender-1s | left / female (5), left / male (1), right / female (5), right / male (1) | 6 | 25.0 / 25.0 | 24.5 | 48.0 | 32.8 | 42.5 | 32.9 | 19.2 | 18.8 | 23.2 | 25.1 |
| erpcore-congruency + gender-1s | congruent arrows / female (5), congruent arrows / male (1), incongruent arrows / female (5), incongruent arrows / male (1) | 6 | 25.0 / 25.0 | 24.7 | 52.9 | 33.1 | 46.3 | 38.2 | 16.8 | 20.6 | 20.6 | 20.6 |
| erpcore-gender + oddball target-1s | female / non-target letter (5), female / target letter (5), male / non-target letter (1), male / target letter (1) | 6 | 25.0 / 25.0 | 34.8 | 54.1 | 45.0 | 44.1 | 44.5 | 19.5 | 28.0 | 28.7 | 28.7 |
| erpcore-gender + response outcome-1s | female / correct response (5), female / incorrect response (5), male / correct response (1), male / incorrect response (1) | 6 | 25.0 / 25.0 | 36.8 | 46.8 | 35.6 | 38.8 | 43.6 | 15.1 | 23.6 | 23.7 | 23.1 |
| erpcore-gender + scrambling-1s | female / intact image (5), female / scrambled image (5), male / intact image (1), male / scrambled image (1) | 6 | 25.0 / 25.0 | 49.5 | 59.3 | 57.3 | 51.0 | 46.8 | 29.7 | 32.8 | 34.4 | 33.8 |
| erpcore-gender + search side-1s | female / left (5), female / right (5), male / left (1), male / right (1) | 6 | 25.0 / 25.0 | 31.9 | 54.9 | 38.5 | 44.2 | 35.5 | 18.5 | 29.3 | 30.5 | 30.8 |
| erpcore-gender + stimulus category-1s | female / car (5), female / face (5), male / car (1), male / face (1) | 6 | 25.0 / 25.0 | 35.3 | 45.1 | 42.0 | 43.0 | 37.3 | 29.6 | 22.6 | 23.6 | 24.7 |
| erpcore-gender + task-1s | female / face and car perception task (5), female / flanker task (5), female / letter oddball task (5), female / visual search task (5), female / word pair judgment task (5), male / face and car perception task (1), male / flanker task (1), male / letter oddball task (1), male / visual search task (1), male / word pair judgment task (1) | 6 | 10.0 / 10.0 | 35.9 | 46.9 | 34.4 | 43.4 | 24.0 | 8.5 | 10.2 | 12.5 | 13.0 |
| erpcore-gender + word relation-1s | female / related word pair (5), female / unrelated word pair (5), male / related word pair (1), male / unrelated word pair (1) | 6 | 25.0 / 25.0 | 38.1 | 51.2 | 45.5 | 52.0 | 39.3 | 28.6 | 30.3 | 30.6 | 31.5 |
| erpcore-response outcome + search side-1s | correct response / left (6), correct response / right (6), incorrect response / left (6), incorrect response / right (5) | 6 | 25.0 / 25.0 | 28.6 | 36.7 | 33.0 | 29.5 | 25.0 | 27.1 | 29.4 | 25.9 | 25.0 |
| erpcore-scrambling + stimulus category-1s | intact image / car (6), intact image / face (6), scrambled image / car (6), scrambled image / face (6) | 6 | 25.0 / 25.0 | 35.4 | 48.5 | 46.0 | 42.3 | 29.0 | 32.5 | 26.6 | 25.9 | 25.2 |
| gal-friction + weight-1s | high friction surface (sandpaper) / light object (165g) (1), high friction surface (sandpaper) / medium object (330g) (1), low friction surface (silk) / light object (165g) (1), low friction surface (silk) / medium object (330g) (1), medium friction surface (suede) / medium object (330g) (1) | 1 | 16.7 / 20.0 | 17.4 | 20.3 | 20.1 | 20.1 | 18.0 | 12.8 | 20.2 | 21.0 | 20.5 |
| gal-friction + weight-2s | high friction surface (sandpaper) / light object (165g) (1), high friction surface (sandpaper) / medium object (330g) (1), low friction surface (silk) / light object (165g) (1), low friction surface (silk) / medium object (330g) (1), medium friction surface (suede) / medium object (330g) (1) | 1 | 16.7 / 20.0 | 19.3 | 21.8 | 25.6 | 20.0 | 19.2 | 17.1 | 19.3 | 21.3 | 21.4 |
| gal-friction + weight-4s | high friction surface (sandpaper) / light object (165g) (1), high friction surface (sandpaper) / medium object (330g) (1), low friction surface (silk) / light object (165g) (1), low friction surface (silk) / medium object (330g) (1), medium friction surface (suede) / medium object (330g) (1) | 1 | 16.7 / 20.0 | 18.4 | 21.5 | 24.2 | 19.9 | 19.3 | 21.3 | 20.9 | 21.3 | 19.3 |
| mom-task relevance + trial type-2s | task-irrelevant / distractor (2), task-irrelevant / event (2), task-relevant / event (2), task-relevant / target (2) | 2 | 16.7 / 25.0 | 70.7 | 73.1 | 72.7 | 69.1 | 62.7 | 18.7 | – | – | – |
| surprise-task variant + trial type-1s | SiB task / dummy probe (1), SiB task / dummy surprise (1), SiB task / probe (1), SiB task / surprise (1), SiD task / dummy probe (2), SiD task / dummy surprise (2), SiD task / probe (2), SiD task / surprise (2) | 2 | 12.5 / 12.5 | 23.2 | 16.3 | 20.3 | 14.4 | 13.6 | 13.1 | 12.0 | 11.8 | 11.7 |
| vwm-gender + trial phase-1s | female / baseline (12), female / delay (12), female / encoding (12), male / baseline (11), male / delay (11), male / encoding (11) | 23 | 16.7 / 16.7 | 52.2 | 46.3 | 49.9 | 53.3 | 37.9 | 17.1 | 15.8 | 15.2 | 15.0 |
| vwm-gender + trial phase-2s | female / baseline (12), female / delay (12), female / encoding (12), male / baseline (11), male / delay (11), male / encoding (11) | 23 | 16.7 / 16.7 | 57.1 | 50.7 | 55.6 | 58.8 | 40.3 | 16.9 | 13.3 | 14.2 | 14.0 |

## D3 (22 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cogbci-matb level-1s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 36.3 | 44.1 | 37.5 | 44.6 | 35.3 | 31.6 | 33.3 | 34.4 | 34.4 |
| cogbci-matb level-2s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 35.2 | 46.8 | 43.9 | 43.2 | 34.8 | 29.5 | 33.3 | 34.4 | 29.9 |
| cogbci-matb level-4s | difficult (4), easy (4), medium (4) | 4 | 33.3 / – | 37.3 | 51.5 | 50.5 | 52.7 | 35.9 | 30.9 | 33.3 | 34.7 | 32.6 |
| cogbci-nback load-1s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / – | 44.6 | 40.3 | 44.0 | 38.9 | 39.8 | 31.8 | 36.4 | 35.5 | 36.2 |
| cogbci-nback load-2s | 0-back (4), 1-back (4), 2-back (4) | 4 | 33.3 / – | 43.0 | 45.7 | 42.4 | 39.2 | 40.8 | 32.8 | 35.5 | 33.8 | 34.4 |
| dementia-mmse-1s | 0 to 17 points (1), 18 to 23 points (5), 24 to 30 points (4) | 10 | 33.3 / – | 37.3 | 48.6 | 45.9 | 36.8 | 39.6 | 33.2 | 49.8 | 48.7 | 49.7 |
| dementia-mmse-2s | 0 to 17 points (1), 18 to 23 points (5), 24 to 30 points (4) | 10 | 33.3 / – | 37.0 | 33.7 | 49.1 | 61.7 | 45.1 | 34.7 | 39.5 | 48.4 | 47.1 |
| dementia-mmse-4s | 0 to 17 points (1), 18 to 23 points (5), 24 to 30 points (4) | 10 | 33.3 / – | 38.2 | 41.0 | 54.0 | 47.7 | 57.4 | 34.6 | 47.3 | 43.2 | 43.1 |
| dortmund-age-1s | 20 to 29 years (18), 30 to 39 years (11), 40 to 49 years (13), 50 to 59 years (32), 60 to 79 years (17) | 91 | 20.0 / – | 28.6 | 32.1 | 31.3 | 34.2 | 25.2 | 21.0 | 22.6 | 22.8 | 23.7 |
| dortmund-age-2s | 20 to 29 years (18), 30 to 39 years (11), 40 to 49 years (13), 50 to 59 years (32), 60 to 79 years (17) | 91 | 20.0 / – | 29.7 | 34.0 | 29.4 | 37.0 | 26.4 | 21.9 | 22.9 | 23.6 | 24.6 |
| dortmund-age-4s | 20 to 29 years (18), 30 to 39 years (11), 40 to 49 years (13), 50 to 59 years (32), 60 to 79 years (17) | 91 | 20.0 / – | 31.2 | 32.4 | 26.9 | 39.2 | 28.8 | 21.2 | 23.0 | 23.2 | 23.4 |
| hbn-age-1s | 11 to 13 years (1), 14 to 21 years (3), 5 to 7 years (9), 8 to 10 years (6) | 19 | 25.0 / – | 36.8 | 24.8 | 35.0 | – | – | 25.3 | – | – | – |
| hbn-age-2s | 11 to 13 years (1), 14 to 21 years (3), 5 to 7 years (9), 8 to 10 years (6) | 19 | 25.0 / – | 46.9 | 37.3 | 31.9 | – | – | 24.7 | – | – | – |
| hbn-age-4s | 11 to 13 years (1), 14 to 21 years (3), 5 to 7 years (9), 8 to 10 years (6) | 19 | 25.0 / – | 41.7 | 27.2 | 30.7 | – | – | 29.0 | – | – | – |
| hbn-foreground contrast-1s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / – | 26.5 | 28.3 | 29.3 | – | – | 25.1 | – | – | – |
| hbn-foreground contrast-2s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13) | 13 | 25.0 / – | 26.6 | 26.1 | 26.9 | – | – | 24.9 | – | – | – |
| lemon-age-1s | 20-25 years (10), 25-30 years (6), 30-40 years (3), 55-70 years (6), 70-80 years (5) | 30 | 20.0 / – | 28.4 | 27.9 | 26.2 | 29.0 | 23.7 | 20.8 | 14.4 | 17.0 | 17.1 |
| lemon-age-2s | 20-25 years (10), 25-30 years (6), 30-40 years (3), 55-70 years (6), 70-80 years (5) | 30 | 20.0 / – | 29.8 | 28.2 | 27.5 | 29.1 | 26.9 | 17.5 | 14.0 | 18.5 | 18.1 |
| lemon-age-4s | 20-25 years (10), 25-30 years (6), 30-40 years (3), 55-70 years (6), 70-80 years (5) | 30 | 20.0 / – | 30.2 | 27.7 | 27.1 | 30.1 | 29.0 | 19.6 | 21.4 | 21.1 | 21.2 |
| sleep-sleep stage-1s | N1 (3), N2 (3), N3 (3), Wake (3) | 3 | 25.0 / – | 75.5 | 76.1 | 72.8 | – | – | 29.0 | – | – | – |
| sleep-sleep stage-2s | N1 (3), N2 (3), N3 (3), Wake (3) | 3 | 25.0 / – | 77.1 | 79.0 | 74.6 | – | – | 39.0 | – | – | – |
| sleep-sleep stage-4s | N1 (3), N2 (3), N3 (3), Wake (3) | 3 | 25.0 / – | 78.9 | 80.3 | 76.0 | – | – | 40.6 | – | – | – |

## D4 (31 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym-emotion-1s | angry (3), fearful (3), happy (mouth closed) (3), happy (mouth open) (3), refuse (3) | 3 | 50.0 / – | 49.9 | 50.0 | 49.6 | 50.2 | 50.6 | 50.0 | 50.0 | 50.0 | 50.0 |
| asym-task-1s | emotions (3), faces (3), houses (3), refuse (3), rest (3), words (3) | 3 | 50.0 / – | 69.0 | 53.1 | 64.8 | 63.3 | 50.5 | 50.0 | 50.0 | 50.0 | 50.0 |
| cogbci-matb level-1s | difficult (4), easy (4), medium (4), refuse (4) | 4 | 50.0 / – | 50.2 | 52.1 | 49.0 | 51.6 | 50.4 | 50.0 | 49.7 | 50.0 | 50.0 |
| cogbci-matb level-2s | difficult (4), easy (4), medium (4), refuse (4) | 4 | 50.0 / – | 49.4 | 54.0 | 50.6 | 50.3 | 50.3 | 50.0 | 50.3 | 50.0 | 50.0 |
| cogbci-matb level-4s | difficult (4), easy (4), medium (4), refuse (4) | 4 | 50.0 / – | 49.9 | 52.0 | 54.9 | 48.7 | 50.2 | 50.0 | 49.3 | 50.0 | 50.0 |
| cogbci-nback load-1s | 0-back (4), 1-back (4), 2-back (4), refuse (4) | 4 | 50.0 / – | 53.3 | 49.6 | 51.7 | 49.0 | 49.9 | 50.0 | 48.9 | 50.0 | 50.0 |
| cogbci-nback load-2s | 0-back (4), 1-back (4), 2-back (4), refuse (4) | 4 | 50.0 / – | 52.1 | 49.8 | 52.0 | 49.6 | 50.0 | 50.0 | 50.1 | 50.0 | 50.0 |
| cogbci-task-1s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), refuse (4), resting state (4) | 4 | 50.0 / – | 76.5 | 65.9 | 78.2 | 79.5 | 50.2 | 50.0 | 50.0 | 50.0 | 50.0 |
| cogbci-task-2s | MATB task (4), flanker task (4), n-back task (4), psychomotor vigilance task (4), refuse (4), resting state (4) | 4 | 50.0 / – | 77.2 | 66.8 | 80.5 | 83.0 | 50.1 | 50.0 | 50.0 | 50.0 | 50.0 |
| cogbci-task-4s | MATB task (4), psychomotor vigilance task (4), refuse (4), resting state (4) | 4 | 50.0 / – | 82.5 | 65.9 | 89.4 | 90.5 | 50.3 | 50.0 | 49.2 | 50.0 | 50.0 |
| dementia-diagnosis-1s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2), refuse (10) | 10 | 50.0 / – | 58.6 | 57.9 | 56.1 | 50.1 | 50.0 | 50.0 | 50.7 | 50.0 | 50.0 |
| dementia-diagnosis-2s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2), refuse (10) | 10 | 50.0 / – | 56.7 | 55.8 | 56.4 | 54.4 | 50.0 | 50.0 | 51.4 | 50.0 | 50.0 |
| dementia-diagnosis-4s | Alzheimer's disease (4), frontotemporal dementia (4), healthy control (2), refuse (10) | 10 | 50.0 / – | 59.3 | 55.5 | 56.1 | 56.2 | 50.0 | 50.0 | 50.7 | 50.0 | 50.0 |
| erpcore-task-1s | face and car perception task (6), flanker task (6), letter oddball task (6), refuse (6), visual search task (6), word pair judgment task (6) | 6 | 50.0 / – | 66.7 | 56.1 | 60.6 | 65.0 | 50.3 | 50.0 | 50.0 | 50.0 | 50.0 |
| gal-friction-1s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1), refuse (1) | 1 | 50.0 / – | 47.4 | 50.0 | 49.7 | 50.0 | 50.7 | 50.0 | 50.2 | 50.0 | 50.0 |
| gal-friction-2s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1), refuse (1) | 1 | 50.0 / – | 50.0 | 51.7 | 54.1 | 50.0 | 49.7 | 50.0 | 52.1 | 50.0 | 50.0 |
| gal-friction-4s | high friction surface (sandpaper) (1), low friction surface (silk) (1), medium friction surface (suede) (1), refuse (1) | 1 | 50.0 / – | 48.3 | 51.6 | 52.6 | 50.0 | 49.9 | 50.0 | 51.1 | 50.0 | 50.0 |
| hbn-foreground contrast-1s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13), refuse (13) | 13 | 50.0 / – | 49.9 | 50.0 | 50.4 | – | – | 50.0 | – | – | – |
| hbn-foreground contrast-2s | 0\% contrast (13), 100\% contrast (13), 30\% contrast (13), 60\% contrast (13), refuse (13) | 13 | 50.0 / – | 50.0 | 50.0 | 50.4 | – | – | 50.0 | – | – | – |
| hbn-task-1s | contrast change detection (14), movie watching (18), refuse (19), resting state (18), surround suppression (13) | 19 | 50.0 / – | 61.8 | 54.5 | 62.7 | – | – | 50.0 | – | – | – |
| hbn-task-2s | contrast change detection (14), movie watching (18), refuse (19), resting state (18), surround suppression (13) | 19 | 50.0 / – | 62.6 | 55.6 | 64.3 | – | – | 50.0 | – | – | – |
| mom-trial type-2s | distractor (2), event (2), refuse (2), target (2) | 2 | 50.0 / – | 54.0 | 48.0 | 65.3 | 63.7 | 50.0 | 50.0 | – | – | – |
| sleep-sleep stage-1s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3), refuse (3) | 3 | 50.0 / – | 73.2 | 51.6 | 54.8 | – | – | 50.0 | – | – | – |
| sleep-sleep stage-2s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3), refuse (3) | 3 | 50.0 / – | 74.8 | 50.2 | 59.8 | – | – | 50.0 | – | – | – |
| sleep-sleep stage-4s | N1 (3), N2 (3), N3 (3), REM (3), Wake (3), refuse (3) | 3 | 50.0 / – | 74.8 | 53.7 | 62.2 | – | – | 50.0 | – | – | – |
| surprise-trial type-1s | dummy probe (2), dummy surprise (2), probe (2), refuse (2), surprise (2) | 2 | 50.0 / – | 51.7 | 50.0 | 51.6 | 50.0 | 50.0 | 50.0 | 50.0 | 50.0 | 50.0 |
| vrnf-valence-1s | control feedback (2), negative feedback (2), positive feedback (2), refuse (2) | 2 | 50.0 / – | 48.4 | 50.0 | 50.1 | 51.0 | 49.4 | 50.0 | 49.2 | 50.0 | 50.0 |
| vrnf-valence-2s | control feedback (2), negative feedback (2), positive feedback (2), refuse (2) | 2 | 50.0 / – | 47.9 | 50.0 | 50.7 | 49.7 | 49.6 | 50.0 | 50.1 | 50.0 | 50.0 |
| vrnf-valence-4s | control feedback (2), negative feedback (2), positive feedback (2), refuse (2) | 2 | 50.0 / – | 49.5 | 50.0 | 53.4 | 51.6 | 50.2 | 50.0 | 46.2 | 50.0 | 50.0 |
| vwm-trial phase-1s | baseline (23), delay (23), encoding (23), refuse (23) | 23 | 50.0 / – | 72.6 | 58.5 | 66.5 | 64.7 | 50.0 | 50.0 | 51.0 | 50.0 | 50.0 |
| vwm-trial phase-2s | baseline (23), delay (23), encoding (23), refuse (23) | 23 | 50.0 / – | 72.2 | 58.5 | 71.3 | 71.6 | 49.9 | 50.0 | 49.9 | 50.0 | 50.0 |

## T1 (93 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym-emotion-1s | first window (3), second window (3) | 3 | 50.0 / – | 50.9 | 54.6 | 53.3 | 51.6 | 53.7 | 51.0 | 51.9 | 51.7 | 52.3 |
| asym-eyes-1s | first window (3), second window (3) | 3 | 50.0 / – | 87.7 | 91.0 | 86.8 | 90.3 | 87.0 | 35.4 | 38.5 | 41.7 | 43.8 |
| asym-eyes-2s | first window (3), second window (3) | 3 | 50.0 / – | 94.8 | 97.2 | 94.1 | 98.6 | 91.3 | 35.4 | 51.0 | 49.0 | 54.2 |
| asym-eyes-4s | first window (3), second window (3) | 3 | 50.0 / – | 97.2 | 97.9 | 98.3 | 97.9 | 95.3 | 33.3 | 58.3 | 58.3 | 55.2 |
| asym-face gender-1s | first window (3), second window (3) | 3 | 50.0 / – | 80.9 | 93.0 | 86.6 | 86.8 | 70.6 | 55.7 | 52.7 | 50.9 | 52.1 |
| asym-face race-1s | first window (3), second window (3) | 3 | 50.0 / – | 54.7 | 70.6 | 63.8 | 65.4 | 50.8 | 51.3 | 50.4 | 48.3 | 47.1 |
| asym-response hand-1s | first window (3), second window (3) | 3 | 50.0 / – | 50.6 | 69.5 | 57.8 | 64.0 | 45.9 | 51.4 | 46.9 | 50.5 | 51.4 |
| asym-task-1s | first window (3), second window (3) | 3 | 50.0 / – | 88.9 | 88.6 | 88.3 | 89.3 | 70.1 | 49.7 | 51.0 | 51.9 | 54.2 |
| asym-word category-1s | first window (3), second window (3) | 3 | 50.0 / – | 77.6 | 92.0 | 87.8 | 85.1 | 63.2 | 56.2 | 50.0 | 52.1 | 47.9 |
| chbmit-seizure presence-1s | first window (2), second window (2) | 2 | 50.0 / – | 56.5 | 53.8 | 56.2 | – | 49.5 | 42.9 | – | – | – |
| chbmit-seizure presence-2s | first window (2), second window (2) | 2 | 50.0 / – | 58.1 | 62.8 | 57.1 | – | 54.6 | 45.2 | – | – | – |
| chbmit-seizure presence-4s | first window (2), second window (2) | 2 | 50.0 / – | 63.2 | 75.1 | 60.8 | – | 55.2 | 45.5 | – | – | – |
| cogbci-congruency-1s | first window (4), second window (4) | 4 | 50.0 / – | 53.4 | 65.0 | 65.5 | 56.1 | 59.3 | 50.1 | 49.0 | 48.8 | 49.7 |
| cogbci-congruency-2s | first window (4), second window (4) | 4 | 50.0 / – | 53.8 | 65.1 | 61.6 | 60.8 | 60.3 | 45.0 | 50.8 | 49.3 | 48.6 |
| cogbci-eyes-1s | first window (4), second window (4) | 4 | 50.0 / – | 95.5 | 95.5 | 95.5 | 94.0 | 88.5 | 40.1 | 68.2 | 65.6 | 65.6 |
| cogbci-eyes-2s | first window (4), second window (4) | 4 | 50.0 / – | 96.7 | 96.3 | 95.5 | 92.5 | 91.7 | 52.6 | 67.7 | 65.6 | 64.1 |
| cogbci-eyes-4s | first window (4), second window (4) | 4 | 50.0 / – | 97.4 | 98.4 | 97.0 | 98.4 | 98.3 | 33.9 | 56.8 | 53.1 | 53.6 |
| cogbci-matb level-1s | first window (4), second window (4) | 4 | 50.0 / – | 50.0 | 62.1 | 57.5 | 63.2 | 53.8 | 47.6 | 57.3 | 60.1 | 56.9 |
| cogbci-matb level-2s | first window (4), second window (4) | 4 | 50.0 / – | 50.4 | 67.0 | 63.3 | 67.0 | 50.7 | 53.5 | 51.4 | 55.9 | 53.8 |
| cogbci-matb level-4s | first window (4), second window (4) | 4 | 50.0 / – | 50.9 | 70.4 | 71.6 | 68.1 | 51.7 | 54.2 | 48.6 | 51.0 | 52.8 |
| cogbci-nback load-1s | first window (4), second window (4) | 4 | 50.0 / – | 62.5 | 60.9 | 63.0 | 57.0 | 58.1 | 47.0 | 54.5 | 54.1 | 54.5 |
| cogbci-nback load-2s | first window (4), second window (4) | 4 | 50.0 / – | 62.2 | 64.9 | 61.1 | 58.3 | 58.6 | 48.5 | 52.3 | 50.9 | 51.8 |
| cogbci-nback target-1s | first window (4), second window (4) | 4 | 50.0 / – | 87.4 | 90.0 | 89.1 | 85.8 | 72.2 | 53.8 | 49.2 | 46.8 | 46.3 |
| cogbci-nback target-2s | first window (4), second window (4) | 4 | 50.0 / – | 87.3 | 90.6 | 88.5 | 84.2 | 79.9 | 52.4 | 50.9 | 46.4 | 46.2 |
| cogbci-response outcome-1s | first window (4), second window (4) | 4 | 50.0 / – | 49.3 | 61.0 | 67.0 | 47.7 | 48.1 | 40.9 | 48.0 | 55.1 | 61.5 |
| cogbci-response outcome-2s | first window (4), second window (4) | 4 | 50.0 / – | 46.6 | 59.4 | 57.0 | 54.3 | 50.3 | 42.1 | 56.5 | 54.2 | 56.4 |
| cogbci-task-1s | first window (4), second window (4) | 4 | 50.0 / – | 95.3 | 95.5 | 95.7 | 94.9 | 74.1 | 53.0 | 50.4 | 50.8 | 51.2 |
| cogbci-task-2s | first window (4), second window (4) | 4 | 50.0 / – | 95.8 | 96.0 | 96.5 | 94.6 | 83.8 | 49.6 | 52.4 | 50.2 | 49.4 |
| cogbci-task-4s | first window (4), second window (4) | 4 | 50.0 / – | 99.1 | 99.3 | 99.5 | 98.5 | 97.7 | 55.9 | 40.3 | 39.2 | 38.1 |
| deprest-eyes-1s | first window (18), second window (18) | 18 | 50.0 / – | 95.0 | 96.9 | 95.0 | 90.7 | 91.3 | 37.1 | – | – | – |
| deprest-eyes-2s | first window (18), second window (18) | 18 | 50.0 / – | 96.3 | 97.1 | 96.3 | 94.7 | 90.6 | 36.6 | – | – | – |
| deprest-eyes-4s | first window (18), second window (18) | 18 | 50.0 / – | 96.9 | 97.0 | 95.8 | 96.5 | 96.2 | 31.3 | – | – | – |
| dortmund-eyes-1s | first window (91), second window (91) | 91 | 50.0 / – | 93.6 | 95.1 | 92.0 | 92.2 | 88.3 | 45.0 | 57.3 | 58.5 | 58.0 |
| dortmund-eyes-2s | first window (91), second window (91) | 91 | 50.0 / – | 95.6 | 96.3 | 94.2 | 94.2 | 90.6 | 48.4 | 54.8 | 54.5 | 54.4 |
| dortmund-eyes-4s | first window (91), second window (91) | 91 | 50.0 / – | 96.4 | 96.4 | 95.9 | 96.3 | 95.8 | 39.8 | 57.9 | 56.2 | 56.6 |
| dortmund-session part-1s | first window (91), second window (91) | 91 | 50.0 / – | 81.2 | 84.3 | 75.9 | 82.3 | 64.6 | 45.8 | 52.2 | 52.2 | 52.6 |
| dortmund-session part-2s | first window (91), second window (91) | 91 | 50.0 / – | 85.2 | 86.6 | 80.6 | 86.2 | 66.0 | 48.5 | 52.4 | 51.2 | 51.4 |
| dortmund-session part-4s | first window (91), second window (91) | 91 | 50.0 / – | 89.3 | 86.9 | 84.7 | 94.0 | 76.3 | 47.7 | 52.9 | 53.0 | 52.3 |
| erpcore-arrow direction-1s | first window (6), second window (6) | 6 | 50.0 / – | 50.5 | 76.7 | 73.3 | 63.7 | 50.4 | 48.3 | 52.6 | 52.1 | 53.5 |
| erpcore-congruency-1s | first window (6), second window (6) | 6 | 50.0 / – | 64.0 | 78.4 | 75.8 | 75.4 | 66.8 | 45.0 | 50.5 | 50.2 | 50.0 |
| erpcore-oddball target-1s | first window (6), second window (6) | 6 | 50.0 / – | 59.0 | 77.5 | 79.7 | 59.2 | 67.2 | 42.5 | 58.3 | 55.8 | 56.2 |
| erpcore-response outcome-1s | first window (6), second window (6) | 6 | 50.0 / – | 62.6 | 78.8 | 75.5 | 69.7 | 67.7 | 34.4 | 46.7 | 46.9 | 48.9 |
| erpcore-scrambling-1s | first window (6), second window (6) | 6 | 50.0 / – | 77.7 | 85.4 | 83.4 | 78.8 | 64.9 | 60.1 | 52.0 | 52.6 | 51.5 |
| erpcore-search side-1s | first window (6), second window (6) | 6 | 50.0 / – | 50.5 | 74.7 | 66.8 | 59.5 | 52.5 | 50.8 | 51.2 | 53.1 | 51.8 |
| erpcore-stimulus category-1s | first window (6), second window (6) | 6 | 50.0 / – | 54.5 | 70.8 | 66.1 | 64.4 | 53.1 | 51.6 | 48.1 | 48.4 | 49.7 |
| erpcore-task-1s | first window (6), second window (6) | 6 | 50.0 / – | 91.5 | 92.2 | 88.2 | 87.2 | 64.4 | 48.3 | 48.5 | 49.5 | 49.1 |
| erpcore-word relation-1s | first window (6), second window (6) | 6 | 50.0 / – | 59.1 | 73.5 | 74.5 | 70.3 | 57.5 | 51.0 | 46.8 | 45.4 | 46.3 |
| exo-state-1s | first window (1), second window (1) | 1 | 50.0 / – | 79.8 | 72.7 | 80.3 | 76.8 | 68.2 | 60.9 | 46.7 | 45.1 | 46.6 |
| exo-state-2s | first window (1), second window (1) | 1 | 50.0 / – | 85.1 | 76.8 | 86.4 | 85.2 | 74.0 | 53.3 | 54.0 | 49.2 | 50.1 |
| exo-state-4s | first window (1), second window (1) | 1 | 50.0 / – | 87.9 | 76.3 | 90.0 | 88.9 | 80.7 | 57.0 | 47.4 | 42.4 | 45.2 |
| exo-transition-1s | first window (1), second window (1) | 1 | 50.0 / – | 96.0 | 96.2 | 98.3 | 95.2 | 80.4 | 57.2 | 42.8 | 52.5 | 52.5 |
| exo-transition-2s | first window (1), second window (1) | 1 | 50.0 / – | 95.7 | 97.5 | 98.7 | 96.5 | 82.3 | 66.1 | 43.6 | 50.7 | 55.1 |
| exo-transition-4s | first window (1), second window (1) | 1 | 50.0 / – | 97.1 | 100.0 | 99.6 | 97.1 | 89.4 | 50.9 | 49.1 | 49.7 | 50.3 |
| gal-friction-1s | first window (1), second window (1) | 1 | 50.0 / – | 41.8 | 48.6 | 55.7 | 49.1 | 42.2 | 44.5 | 49.3 | 51.4 | 50.0 |
| gal-friction-2s | first window (1), second window (1) | 1 | 50.0 / – | 49.5 | 55.2 | 51.8 | 50.0 | 48.9 | 46.6 | 41.8 | 45.2 | 48.0 |
| gal-friction-4s | first window (1), second window (1) | 1 | 50.0 / – | 45.7 | 50.0 | 50.2 | 58.5 | 37.4 | 62.3 | 48.0 | 51.4 | 53.4 |
| gal-weight-1s | first window (1), second window (1) | 1 | 50.0 / – | 40.8 | 46.8 | 48.8 | 48.2 | 41.7 | 51.2 | 59.5 | 58.3 | 59.5 |
| gal-weight-2s | first window (1), second window (1) | 1 | 50.0 / – | 51.4 | 61.9 | 61.9 | 52.8 | 52.8 | 50.0 | 60.7 | 60.7 | 59.5 |
| gal-weight-4s | first window (1), second window (1) | 1 | 50.0 / – | 50.3 | 58.9 | 60.1 | 51.0 | 46.9 | 56.8 | 60.5 | 67.9 | 66.7 |
| hbn-eyes-1s | first window (18), second window (18) | 18 | 50.0 / – | 79.9 | 79.1 | 80.1 | – | – | 38.0 | – | – | – |
| hbn-eyes-2s | first window (18), second window (18) | 18 | 50.0 / – | 82.4 | 79.7 | 83.1 | – | – | 45.4 | – | – | – |
| hbn-eyes-4s | first window (18), second window (18) | 18 | 50.0 / – | 84.4 | 79.7 | 84.9 | – | – | 49.4 | – | – | – |
| hbn-foreground contrast-1s | first window (13), second window (13) | 13 | 50.0 / – | 52.5 | 55.1 | 56.3 | – | – | 50.1 | – | – | – |
| hbn-foreground contrast-2s | first window (13), second window (13) | 13 | 50.0 / – | 53.8 | 53.6 | 54.1 | – | – | 51.5 | – | – | – |
| hbn-task-1s | first window (18), second window (18) | 18 | 50.0 / – | 83.2 | 78.5 | 82.4 | – | – | 52.8 | – | – | – |
| hbn-task-2s | first window (18), second window (18) | 18 | 50.0 / – | 84.0 | 80.5 | 85.0 | – | – | 51.1 | – | – | – |
| lemon-eyes-1s | first window (30), second window (30) | 30 | 50.0 / – | 84.5 | 87.2 | 81.0 | 82.4 | 78.2 | 41.4 | 46.7 | 49.7 | 46.9 |
| lemon-eyes-2s | first window (30), second window (30) | 30 | 50.0 / – | 86.7 | 88.5 | 83.2 | 84.2 | 77.3 | 38.1 | 58.9 | 59.2 | 58.1 |
| lemon-eyes-4s | first window (30), second window (30) | 30 | 50.0 / – | 89.1 | 91.8 | 86.0 | 88.6 | 85.6 | 39.9 | 61.6 | 60.3 | 60.0 |
| mom-task relevance-1s | first window (2), second window (2) | 2 | 50.0 / – | 83.9 | 85.5 | 82.3 | 84.3 | 80.0 | 51.9 | – | – | – |
| mom-task relevance-2s | first window (2), second window (2) | 2 | 50.0 / – | 99.0 | 99.5 | 98.7 | 99.0 | 98.1 | 45.2 | – | – | – |
| mom-trial type-2s | first window (2), second window (2) | 2 | 50.0 / – | 87.0 | 89.0 | 87.7 | 85.9 | 80.3 | 49.0 | – | – | – |
| photo-eyes-1s | first window (8), second window (8) | 8 | 50.0 / – | 65.7 | 65.2 | 71.5 | 71.4 | 61.9 | 51.7 | 39.8 | 50.0 | 46.0 |
| photo-eyes-2s | first window (8), second window (8) | 8 | 50.0 / – | 78.1 | 84.0 | 79.8 | 59.0 | 72.9 | 49.6 | 25.6 | 23.9 | 25.9 |
| photo-state-1s | first window (10), second window (10) | 10 | 50.0 / – | 72.7 | 84.6 | 77.1 | 49.6 | 63.4 | 52.3 | 47.0 | 61.0 | 58.2 |
| photo-state-2s | first window (10), second window (10) | 10 | 50.0 / – | 83.9 | 98.5 | 72.3 | 47.5 | 52.1 | 49.0 | 58.0 | 52.3 | 58.3 |
| photo-state-4s | first window (10), second window (10) | 10 | 50.0 / – | 91.7 | 94.2 | 92.7 | 82.6 | 59.1 | 51.2 | 55.2 | 46.5 | 33.2 |
| sleep-sleep stage-1s | first window (3), second window (3) | 3 | 50.0 / – | 87.1 | 89.0 | 86.9 | – | – | 60.0 | – | – | – |
| sleep-sleep stage-2s | first window (3), second window (3) | 3 | 50.0 / – | 88.8 | 89.7 | 87.5 | – | – | 67.8 | – | – | – |
| sleep-sleep stage-4s | first window (3), second window (3) | 3 | 50.0 / – | 90.6 | 90.7 | 89.6 | – | – | 73.2 | – | – | – |
| surprise-task variant-1s | first window (1), second window (1) | 1 | 50.0 / – | 83.1 | 65.1 | 73.4 | 59.9 | 68.1 | 61.1 | 50.0 | 46.0 | 53.0 |
| surprise-trial type-1s | first window (2), second window (2) | 2 | 50.0 / – | 55.5 | 61.4 | 59.0 | 56.6 | 52.2 | 48.1 | 50.4 | 46.0 | 48.3 |
| vrnf-eyes-1s | first window (2), second window (2) | 2 | 50.0 / – | 87.0 | 89.6 | 83.3 | 80.2 | 79.2 | 56.2 | 62.5 | 50.0 | 62.5 |
| vrnf-eyes-2s | first window (2), second window (2) | 2 | 50.0 / – | 90.6 | 91.7 | 85.4 | 87.5 | 83.3 | 31.2 | 68.8 | 62.5 | 62.5 |
| vrnf-eyes-4s | first window (2), second window (2) | 2 | 50.0 / – | 77.1 | 97.9 | 93.8 | 93.8 | 91.7 | 31.2 | 68.8 | 50.0 | 50.0 |
| vrnf-state-1s | first window (2), second window (2) | 2 | 50.0 / – | 85.8 | 79.1 | 76.7 | 74.2 | 67.5 | 49.2 | 37.2 | 37.2 | 39.5 |
| vrnf-state-2s | first window (2), second window (2) | 2 | 50.0 / – | 82.4 | 82.4 | 71.3 | 81.9 | 62.0 | 41.7 | 38.9 | 33.3 | 41.7 |
| vrnf-state-4s | first window (2), second window (2) | 2 | 50.0 / – | 77.9 | 94.8 | 68.8 | 67.7 | 69.8 | 43.8 | 37.5 | 25.0 | 31.2 |
| vrnf-valence-1s | first window (2), second window (2) | 2 | 50.0 / – | 42.5 | 53.0 | 49.1 | 47.0 | 50.2 | 52.1 | 50.0 | 49.5 | 52.1 |
| vrnf-valence-2s | first window (2), second window (2) | 2 | 50.0 / – | 45.2 | 50.4 | 47.7 | 48.1 | 51.6 | 44.8 | 57.8 | 50.5 | 54.2 |
| vrnf-valence-4s | first window (2), second window (2) | 2 | 50.0 / – | 51.6 | 46.9 | 48.4 | 49.5 | 54.3 | 51.6 | 55.7 | 57.3 | 54.2 |
| vwm-trial phase-1s | first window (23), second window (23) | 23 | 50.0 / – | 89.7 | 91.5 | 89.2 | 88.0 | 73.6 | 48.9 | 48.9 | 49.2 | 48.1 |
| vwm-trial phase-2s | first window (23), second window (23) | 23 | 50.0 / – | 92.2 | 93.7 | 91.5 | 91.5 | 76.8 | 51.3 | 48.8 | 49.0 | 48.9 |

## T2 (17 rows)

| Task | People by answer | n | Uniform / prior | EEGJev | EEGNet | Ord. | LaBraM | NeuroLM | METIS | L0 | L1 | L2 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| asym / eyes (rest blocks, S1 / S2 markers) / 16s | earlier half (3), later half (3) | 3 | 50.0 / – | 100.0 | 94.4 | 82.2 | 88.9 | 87.8 | 46.7 | 53.3 | 46.7 | 56.7 |
| asym / eyes (rest blocks, S1 / S2 markers) / 30s | earlier half (3), later half (3) | 3 | 50.0 / – | 94.4 | 87.8 | 76.7 | 77.8 | 90.0 | 53.3 | 53.3 | 50.0 | 60.0 |
| asym / eyes (rest blocks, S1 / S2 markers) / 8s | earlier half (3), later half (3) | 3 | 50.0 / – | 97.8 | 73.3 | 71.1 | 71.1 | 72.2 | 53.3 | 50.0 | 60.0 | 60.0 |
| chbmit / seizure onset / 16s | earlier half (2), later half (2) | 2 | 50.0 / – | 52.7 | 54.2 | 49.3 | – | 48.4 | 52.5 | – | – | – |
| chbmit / seizure onset / 30s | earlier half (2), later half (2) | 2 | 50.0 / – | 45.4 | 48.5 | 45.7 | – | 52.2 | 63.3 | – | – | – |
| chbmit / seizure onset / 8s | earlier half (2), later half (2) | 2 | 50.0 / – | 59.2 | 52.4 | 57.4 | – | 49.8 | 50.2 | – | – | – |
| cogbci / n-back target digit (k-of-stream) / 8s | earlier half (4), later half (4) | 4 | 50.0 / – | 62.7 | 61.7 | 57.5 | 58.6 | 59.1 | 53.0 | 47.2 | 49.2 | 48.7 |
| erpcore / oddball target among letters (k-of-stream) / 8s | earlier half (6), later half (6) | 6 | 50.0 / – | 63.3 | 57.7 | 54.5 | 50.3 | 55.5 | 55.8 | 46.7 | 46.0 | 47.1 |
| exo / cued imagery transition onset / 16s | earlier half (1), later half (1) | 1 | 50.0 / – | 70.7 | 62.4 | 68.8 | 60.9 | 53.7 | 58.1 | 51.7 | 52.9 | 51.7 |
| exo / cued imagery transition onset / 8s | earlier half (1), later half (1) | 1 | 50.0 / – | 81.0 | 53.7 | 64.1 | 54.4 | 52.6 | 51.6 | 50.4 | 52.9 | 50.5 |
| hbn / eyes (RestingState voice prompt) / 16s | earlier half (18), later half (18) | 18 | 50.0 / – | 72.2 | 70.2 | 73.1 | – | – | 54.4 | – | – | – |
| hbn / eyes (RestingState voice prompt) / 8s | earlier half (18), later half (18) | 18 | 50.0 / – | 78.5 | 62.4 | 68.3 | – | – | 55.6 | – | – | – |
| photo / flicker frequency change / 16s | earlier half (9), later half (9) | 9 | 50.0 / – | 76.7 | – | – | – | – | – | – | – | – |
| photo / flicker frequency change / 8s | earlier half (9), later half (9) | 9 | 50.0 / – | 83.3 | – | – | – | – | – | – | – | – |
| sleep / stage change (full hypnograms) / 16s | earlier half (3), later half (3) | 3 | 50.0 / – | 50.9 | 49.9 | 51.3 | – | – | 48.7 | – | – | – |
| sleep / stage change (full hypnograms) / 30s | earlier half (3), later half (3) | 3 | 50.0 / – | 52.1 | 54.6 | 54.4 | – | – | 49.5 | – | – | – |
| sleep / stage change (full hypnograms) / 8s | earlier half (3), later half (3) | 3 | 50.0 / – | 50.2 | 51.2 | 49.8 | – | – | 49.7 | – | – | – |
