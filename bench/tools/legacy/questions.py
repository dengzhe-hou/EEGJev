"""Project-authored window, phrasing and five-source correction rules."""
import argparse

import csv

import hashlib

import json

import math

import re

from collections import Counter, defaultdict

from pathlib import Path

import sys

WINDOWS = (1, 2, 4)

EXCLUDED_SOURCES = {"tdcs": "hand-muscle EMG/MEP, not EEG"}

EXCLUDED_SUBJECTS = {"bciciv": {"sub3", "sub4", "sub5"}}

EVENT_KINDS = {("asym", "task"), ("is", "task"), ("mom", "task"), ("surprise", "task"), ("gal", "task"),
               ("bciciv", "task"), ("photo", "task")}

CROP_SECONDS = {"mom": 2.0}

DROP_ATTRIBUTES = {"asym": {"house_roof"}, "sleep": {"subset"}, "is": {"rest_type"}}

RENAME_VALUES = {("chbmit", "seizure_presence"): {"non-seizure background": "pre-seizure period",
                                                  "seizure event": "seizure"},
                 ("exo", "state"): {"standing imagery": "standing", "walking imagery": "walking"},
                 ("dementia", "gender"): {"F": "female", "M": "male"}}

SCALAR = {("dementia", "mmse"): ("MMSE score", "points", (0, 30)), ("dementia", "age"): ("age", "years", None),
          ("photo", "frequency"): ("flash frequency", "Hz", None), ("gal", "weight"): ("object weight", "g", None)}

ORDINAL = {("gal", "friction"): ["low friction surface (silk)", "medium friction surface (suede)",
                                 "high friction surface (sandpaper)"],
           ("sleep", "sleep_stage"): ["Wake", "N1", "N2", "N3"]}

NUMERIC_ONLY = {("dementia", "mmse"), ("dementia", "age")}

CHANNEL_POLICY = {"sleep": "keep EEG Fpz-Cz and Pz-Oz only", "exo": "drop EOG_* channels",
                  "chbmit": "select by name; drop dummy ('-' names), duplicate T8-P8-1, ECG/VNS",
                  "default": "all channels in the file are EEG"}

PHRASES = {
    "task": ["Which task was the participant doing during this EEG?", "What kind of task does this EEG come from?",
             "During this recording, which task was being performed?"],
    "face_gender": ["Was the face shown male or female?", "What was the gender of the presented face?",
                    "Which gender did the face on screen have?"],
    "face_race": ["Which group did the presented face belong to?", "Was the face shown a Black face or a White face?",
                  "What was the race category of the face on screen?"],
    "emotion": ["Which facial expression was shown?", "What emotion did the presented face display?",
                "Which expression was on the face shown?"],
    "word_category": ["Which category did the presented word belong to?", "Was the word shown an animal name or not?",
                      "What category was the word on screen?"],
    "response_hand": ["Which hand was the participant instructed to respond with in this block?",
                      "In this block, which hand was assigned for responses?",
                      "Which response hand applied to this part of the task?"],
    "eyes": ["Were the participant's eyes open or closed?", "What was the eye state during this EEG?",
             "Is this EEG recorded with eyes open or eyes closed?"],
    "state": ["What was the participant's overall state during this EEG?", "Which recording condition does this EEG come from?",
              "What condition was the participant in during this recording?"],
    "label": ["Which motor imagery class or rest does this EEG show?", "What was the participant imagining, if anything?",
              "Which mental task matches this EEG?"],
    "transition": ["Which exoskeleton transition is happening?", "Was the exoskeleton changing from stop to walk or from walk to stop?",
                   "Which state change of the exoskeleton does this EEG cover?"],
    "weight": ["How heavy was the object being lifted?", "Which object weight was used in this lift?",
               "What was the weight of the lifted object?"],
    "friction": ["Which surface did the lifted object have?", "What was the friction of the object's surface?",
                 "Which contact surface was on the object?"],
    "word": ["Which word was the participant silently saying?", "What word was spoken in inner speech?",
             "Which word did the participant think silently?"],
    "trial_type": ["Which type of trial is this?", "What kind of trial was this?",
                   "Which trial category does this EEG belong to?"],
    "task_relevance": ["Was the stimulus relevant to the task?", "Did the item belong to the task-relevant set?",
                       "Was this item task-relevant or task-irrelevant?"],
    "task_variant": ["Which version of the surprise task was this?", "Was this the SiB or the SiD task?",
                     "Which task variant was the participant doing?"],
    "frequency": ["What was the flash frequency?", "At which frequency was the light flashing?",
                  "Which photic stimulation frequency was used?"],
    "valence": ["Which kind of feedback was given?", "What type of feedback did the participant receive?",
                "What feedback condition was the participant in?"],
    "diagnosis": ["Which clinical group does this person belong to?", "What is this person's diagnosis?",
                  "Which diagnostic group fits this person?"],
    "mmse": ["What is this person's MMSE score?", "How did this person score on the MMSE?",
             "Which MMSE score did this person obtain?"],
    "age": ["How old is this person?", "What is this person's age?", "What age does this person have?"],
    "gender": ["What is this person's sex?", "Is this person female or male?", "Which sex is recorded for this person?"],
    "sleep_stage": ["Which sleep stage is this?", "What stage of sleep does this EEG show?", "Which sleep stage was scored here?"],
    "seizure_presence": ["Is a seizure happening, or is this the period just before a seizure?",
                         "Does this EEG show a seizure or the time just before one?",
                         "Seizure or pre-seizure period?"],
}

EXO_PHRASES = {"state": ["Which state was the exoskeleton in?", "Was the exoskeleton standing or walking?",
                         "Which exoskeleton state does this EEG come from?"]}

def phrases(source, attr):
    return (EXO_PHRASES.get(attr) if source == "exo" else None) or PHRASES[attr]

def stable_index(key, n):
    return int(hashlib.sha256(key.encode()).hexdigest(), 16) % n

BCICIV_SWAP = {"sub1": ("left hand", "foot"), "sub2": ("left hand", "right hand"),
               "sub6": ("left hand", "foot"), "sub7": ("left hand", "right hand")}

GAL_SURFACE_SWAP = {"low friction surface (silk)": "high friction surface (sandpaper)",
                    "high friction surface (sandpaper)": "low friction surface (silk)"}

def vrnf_eyes_corrections(segs):
    """Eyes labels of vrnf rest segments from the original recording order (README: eyes open first,
    then eyes closed), adopted by the fixed project protocol.

    Per subject, the ~90 s rest periods (80-100 s) in trial order are eyes open, then eyes closed.
    Other rest segments (marker gaps, tails, sub19's 197.7 s pre-period) and sub31 (signal disagrees)
    get no eyes questions."""
    label, drop = {}, set()
    by = defaultdict(list)
    for s in segs:
        if s["task"] == "vrnf" and s["kind"] == "rest":
            by[s["subject"]].append(s)
    for subj, ss in by.items():
        ss.sort(key=lambda s: int(re.search(r"trial_(\d+)", s["path"]).group(1)))
        periods = [s for s in ss if 80 <= s["seconds"] <= 100]
        for s in ss:
            if subj == "sub31" or s not in periods[:2]:
                drop.add(s["path"])
        if subj != "sub31":
            for s, eyes in zip(periods[:2], ("eyes open", "eyes closed")):
                label[s["path"]] = eyes
    return label, drop


def is_event(seg):
    if seg["task"] == "exo":
        return "transition" in seg["labels"]
    return (seg["task"], seg["kind"]) in EVENT_KINDS

def windows(seg, w, cap):
    """Window starts (s). chbmit pre-seizure segments end at seizure onset, so they tile backwards
    from the segment end and the windows nearest the onset come first."""
    length = min(seg["seconds"], CROP_SECONDS.get(seg["task"], math.inf))
    if length + 1e-6 < w:
        return []
    if is_event(seg):
        return [0.0]
    n = min(int(math.floor(length / w + 1e-6)), cap)
    if seg["task"] == "chbmit" and seg["kind"] == "rest":
        return [round(length - (i + 1) * w, 6) for i in range(n)]
    return [i * w for i in range(n)]

def seconds_from_seizure_onset(seg, start):
    if seg["task"] != "chbmit":
        return None
    return start if seg["kind"] == "task" else round(start - seg["seconds"], 6)

MIN_WINDOW = {("mom", "trial_type"): 2}

def segment_labels(seg, vrnf_label, vrnf_drop):
    lab = {k: v for k, v in seg["labels"].items() if k not in DROP_ATTRIBUTES.get(seg["task"], set())}
    for k in list(lab):
        ren = RENAME_VALUES.get((seg["task"], k))
        if ren:
            lab[k] = ren.get(lab[k], lab[k])
    if seg["task"] == "bciciv" and not seg.get("official_labels") and lab.get("label") in BCICIV_SWAP[seg["subject"]]:
        first, second = BCICIV_SWAP[seg["subject"]]
        lab["label"] = second if lab["label"] == first else first
    if seg["task"] == "gal" and lab.get("friction") in GAL_SURFACE_SWAP:
        lab["friction"] = GAL_SURFACE_SWAP[lab["friction"]]
    if seg["task"] == "asym" and lab.get("emotion") == "happy (mouth open)":
        lab.pop("face_gender", None)                      # gender code likely swapped for this cell
    if seg["task"] == "vrnf" and seg["kind"] == "rest":
        if seg["path"] in vrnf_drop:
            lab.pop("eyes", None)
        if seg["path"] in vrnf_label:
            lab["eyes"] = vrnf_label[seg["path"]]
    return lab

def redundant(segs_by_source):
    """Attributes fully determined by another, finer attribute on every segment that carries them."""
    drop = defaultdict(set)
    for src, ss in segs_by_source.items():
        attrs = sorted({k for s in ss for k in s["lab"]})
        for b in attrs:
            for a in attrs:
                if a == b or (src, a) in NUMERIC_ONLY:
                    continue
                pairs = [(s["lab"].get(a), s["lab"][b]) for s in ss if b in s["lab"]]
                if any(x is None for x, _ in pairs):
                    continue
                m = defaultdict(set)
                for x, y in pairs:
                    m[x].add(y)
                n_a = len({x for x, _ in pairs})
                n_b = len({y for _, y in pairs})
                if all(len(v) == 1 for v in m.values()) and (n_a > n_b or (n_a == n_b and b == "state")):
                    drop[src].add(b)
                    break
    return drop

def independent(ss, a, b):
    """Neither attribute determines the other over the source's segments carrying both."""
    pairs = [(s["lab"][a], s["lab"][b]) for s in ss if a in s["lab"] and b in s["lab"]]
    if len({x for x, _ in pairs}) < 2 or len({y for _, y in pairs}) < 2:
        return False
    fwd, bwd = defaultdict(set), defaultdict(set)
    for x, y in pairs:
        fwd[x].add(y)
        bwd[y].add(x)
    return not all(len(v) == 1 for v in fwd.values()) and not all(len(v) == 1 for v in bwd.values())

def window_id(path, start, w):
    return hashlib.sha256(f"{path}|{start}|{w}".encode()).hexdigest()[:16]

def labelled_windows(kept, red, photo, cap):
    wins = []
    for s in kept:
        src = s["task"]
        for w in WINDOWS:
            for start in windows(s, w, cap):
                lab = {a: v for a, v in s["lab"].items() if a not in red[src] and w >= MIN_WINDOW.get((src, a), 0)}
                if src == "photo":
                    info = photo.get(s["path"])
                    if info is None:
                        continue                          # alignment unavailable: no photo questions
                    a0, a1 = info["onset"] + start, info["onset"] + start + w
                    flashing = any(t0 <= a0 and a1 <= t1 + 0.1 for t0, t1 in info["trains"])
                    has_mark = any(a0 < m < a1 for m in info["marks"])
                    if s["kind"] == "task" and not flashing:
                        lab.pop("frequency", None)
                        lab.pop("state", None)
                    if s["kind"] == "rest" and has_mark:
                        lab = {}
                if lab:
                    wins.append((s, w, start, lab))
    return wins

def structures(kept, photo, cap):
    """Redundant attributes, independent pairs and candidate sets, all from the train split."""
    by_src = defaultdict(list)
    for s in kept:
        by_src[s["task"]].append(s)
    red = redundant(by_src)
    pairs_ok = {(src, a, b) for src, ss in by_src.items()
                for a in {k for s in ss for k in s["lab"]} for b in {k for s in ss for k in s["lab"]}
                if a < b and a not in red[src] and b not in red[src] and (src, a) not in NUMERIC_ONLY
                and (src, b) not in NUMERIC_ONLY and independent(ss, a, b)}
    wins = labelled_windows(kept, red, photo, cap)
    # candidate sets per (source, attribute, window length); one-valued cells would be answered by the window length
    cell = defaultdict(Counter)
    for s, w, start, lab in wins:
        for a, v in lab.items():
            cell[(s["task"], a, w)][v] += 1
    options = {k: sorted(c) for k, c in cell.items() if len(c) >= 2}
    meta = {"redundant_attributes": {k: sorted(v) for k, v in red.items()},
            "independent_pairs": sorted(f"{s}:{a}x{b}" for s, a, b in pairs_ok),
            "single_class_cells_not_asked": sorted(f"{k[0]}:{k[1]}:{k[2]}s" for k, c in cell.items()
                                                   if len(c) < 2 and k[:2] not in NUMERIC_ONLY),
            "skewed_cells_over_80pct": {f"{k[0]}:{k[1]}:{k[2]}s": dict(c) for k, c in cell.items()
                                        if len(c) >= 2 and max(c.values()) / sum(c.values()) > 0.8}}
    return red, pairs_ok, options, wins, meta

def emit(wins, options, pairs_ok):
    questions, window_rows, unseen = [], [], Counter()
    for s, w, start, lab in wins:
        src = s["task"]
        wid = window_id(s["path"], start, w)
        window_rows.append({"window_id": wid, "source": src, "subject": s["subject"], "segment": s["path"],
                            "start_s": start, "length_s": w, "seconds_from_seizure_onset": seconds_from_seizure_onset(s, start),
                            "channels": CHANNEL_POLICY.get(src, CHANNEL_POLICY["default"]),
                            "standardization": "per channel over this window after cropping"})
        base = {"window_id": wid, "source": src, "length_s": w}
        key = f"{s['path']}|{start}|{w}"
        usable = [a for a in sorted(lab) if (src, a) in NUMERIC_ONLY or (src, a, w) in options]

        def opts_for(a):
            o = options[(src, a, w)]
            if lab[a] in o:
                return o, False
            unseen[f"{src}:{a}:{lab[a]}"] += 1            # test value never seen in train: added and flagged
            return sorted(o + [lab[a]]), True
        for a in usable:
            ph = phrases(src, a)
            if (src, a) in NUMERIC_ONLY:
                name, unit, rng = SCALAR[(src, a)]
                questions.append({**base, "track": "D3", "qtype": "scalar", "attribute": a,
                                  "question": ph[stable_index(key + a + "s", 3)], "unit": unit,
                                  "value": float(lab[a]), "range": rng})
                continue
            opts, new_value = opts_for(a)
            q = {**base, "track": "D1", "qtype": "choice", "attribute": a,
                 "question": ph[stable_index(key + a, 3)], "options": opts, "answer": lab[a]}
            if new_value:
                q["answer_unseen_in_train"] = True
            questions.append(q)
            if len(opts) >= 3:
                # paired refusal row (correct option removed) and a control row (one wrong option removed),
                # so that "one option fewer" does not by itself signal refusal
                wrong = [o for o in opts if o != lab[a]]
                drop_wrong = wrong[stable_index(key + a + "c", len(wrong))]
                questions.append(dict(q, track="D4", qtype="choice_or_refuse", options=wrong, answer=None,
                                      gold_decision="refuse"))
                questions.append(dict(q, track="D4", qtype="choice_or_refuse", options=[o for o in opts if o != drop_wrong],
                                      answer=lab[a], gold_decision="answer"))
            if (src, a) in SCALAR:
                name, unit, rng = SCALAR[(src, a)]
                num = float(re.findall(r"[-+]?\d*\.?\d+", str(lab[a]))[0])
                questions.append({**base, "track": "D3", "qtype": "scalar", "attribute": a,
                                  "question": ph[stable_index(key + a + "s", 3)], "unit": unit,
                                  "value": num, "range": rng})
            if (src, a) in ORDINAL and lab[a] in ORDINAL[(src, a)]:
                levels = ORDINAL[(src, a)]
                questions.append({**base, "track": "D3", "qtype": "ordinal", "attribute": a,
                                  "question": ph[stable_index(key + a + "o", 3)], "levels": levels,
                                  "level_index": levels.index(lab[a])})
        pair = [(a, b) for a in usable for b in usable if (src, a, b) in pairs_ok]
        if pair:
            a, b = sorted(pair)[stable_index(key, len(pair))]
            for attr in (a, b):
                for k, text in enumerate(phrases(src, attr)):
                    questions.append({**base, "track": "D2", "qtype": "choice", "attribute": attr, "pair": [a, b],
                                      "phrasing": k, "question": text, "options": opts_for(attr)[0],
                                      "answer": lab[attr]})
    return questions, window_rows, dict(unseen)

def check(questions):
    """Deterministic checks of reachable construction errors."""
    bad = Counter()
    for q in questions:
        text = q["question"]
        if re.search(r"(sub\d+|trial_|\.pkl|_rest|_task)", text):
            bad["identifier_in_question"] += 1
        if q["qtype"] == "choice" and q["answer"] not in q["options"]:
            bad["answer_not_in_options"] += 1
        if q["qtype"] == "choice_or_refuse":
            if q["gold_decision"] == "refuse" and (q["answer"] is not None or not q["options"]):
                bad["refusal_malformed"] += 1
            if q["gold_decision"] == "answer" and q["answer"] not in q["options"]:
                bad["control_answer_missing"] += 1
            # a phrasing that lists the values would reveal the removed option
            if any(o.lower() in text.lower() for o in q["options"] if len(o) > 3):
                bad["refusal_phrasing_lists_values"] += 1
    return dict(bad)
