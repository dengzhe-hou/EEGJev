"""Project-authored fixed benchmark rules."""

import numpy as np

TEN_TWENTY_19 = ("Fp1", "Fp2", "F3", "F4", "C3", "C4", "P3", "P4", "O1", "O2", "F7", "F8", "T3", "T4", "T5", "T6",
                 "Fz", "Cz", "Pz")

CHANNELS = {
    # actiCHamp 32-channel list
    "asym": ("Fp1", "Fz", "F3", "F7", "FT9", "FC5", "FC1", "C3", "T7", "TP9", "CP5", "CP1", "Pz", "P3", "P7", "O1",
             "Oz", "O2", "P4", "P8", "TP10", "CP6", "CP2", "Cz", "C4", "T8", "FT10", "FC6", "FC2", "F4", "F8", "Fp2"),
    "bciciv": ("AF3", "AF4", "F5", "F3", "F1", "Fz", "F2", "F4", "F6", "FC5", "FC3", "FC1", "FCz", "FC2", "FC4", "FC6",
               "CFC7", "CFC5", "CFC3", "CFC1", "CFC2", "CFC4", "CFC6", "CFC8", "T7", "C5", "C3", "C1", "Cz", "C2", "C4",
               "C6", "T8", "CCP7", "CCP5", "CCP3", "CCP1", "CCP2", "CCP4", "CCP6", "CCP8", "CP5", "CP3", "CP1", "CPz",
               "CP2", "CP4", "CP6", "P5", "P3", "P1", "Pz", "P2", "P4", "P6", "PO1", "PO2", "O1", "O2"),
    # the 64 file channels without EOG_HL, EOG_HR, EOG_VA, EOG_VB
    "exo": ("Fp1", "Fp2", "F7", "F3", "Fz", "F4", "F8", "FC5", "FC1", "FC2", "FC6", "T7", "C3", "Cz", "C4", "T8", "CP5",
            "CP1", "CP2", "CP6", "P7", "P3", "Pz", "P4", "P8", "O1", "Oz", "O2", "AF7", "AF3", "AF4", "AF8", "F5", "F1",
            "F2", "F6", "AFz", "FT7", "FC3", "FC4", "FT8", "FCz", "C5", "C1", "C2", "C6", "TP7", "CP3", "CPz", "CP4",
            "TP8", "P5", "P1", "P2", "P6", "PO7", "PO3", "POz", "PO4", "PO8"),
    "gal": ("Fp1", "Fp2", "F7", "F3", "Fz", "F4", "F8", "FC5", "FC1", "FC2", "FC6", "T7", "C3", "Cz", "C4", "T8", "TP9",
            "CP5", "CP1", "CP2", "CP6", "TP10", "P7", "P3", "Pz", "P4", "P8", "PO9", "O1", "Oz", "O2", "PO10"),
    "is": ("Fp1", "Fp2", "F3", "F4", "C3", "C4", "P3", "P4", "O1", "O2", "F7", "F8", "T7", "T8", "P7", "P8", "Fz", "Cz",
           "Pz", "Oz", "FC1", "FC2", "CP1", "CP2", "FC5", "FC6", "CP5", "CP6", "TP9", "TP10", "POz", "F1", "F2", "C1",
           "C2", "P1", "P2", "AF3", "AF4", "FC3", "FC4", "CP3", "CP4", "PO3", "PO4", "F5", "F6", "C5", "C6", "P5", "P6",
           "AF7", "AF8", "FT7", "FT8", "TP7", "TP8", "PO7", "PO8", "FT9", "FT10", "Fpz", "CPz"),
    "mom": ("Fp1", "Fp2", "F3", "F4", "C3", "C4", "P3", "P4", "O1", "O2", "F7", "F8", "T7", "T8", "P7", "P8", "Fz", "Cz",
            "Pz", "Oz", "FC3", "FC4", "CP3", "CP4", "FT7", "FT8", "TP7", "TP8", "Iz", "M2", "FCz", "CPz", "Fpz", "AF4",
            "AF3", "F2", "F1", "FC2", "FC1", "C2", "C1", "CP2", "CP1", "P2", "P1", "POz", "PO3", "PO4", "AF7", "AF8",
            "F5", "F6", "FC5", "FC6", "C5", "C6", "CP5", "CP6", "P5", "P6", "PO7", "PO8", "P9", "P10"),
    "photo": TEN_TWENTY_19,
    "dementia": TEN_TWENTY_19,
    "surprise": ("Fp1", "C3", "Fp2", "C4", "Fz", "Cz", "O1", "O2", "F7", "F8", "F3", "F4", "T7", "T8", "P3", "P4"),
    "vrnf": ("FP1", "FP2", "F8", "F4", "FZ", "F3", "F7", "FC6", "FC2", "FC1", "FC5", "T8", "C4", "CZ", "C3", "T7", "CP6",
             "CP2", "CP1", "CP5", "TP10", "P8", "P4", "PZ", "P3", "P7", "TP9", "O2", "O1"),
    "sleep": ("EEG Fpz-Cz", "EEG Pz-Oz"),
    # 18 bipolar channels; 'T8-P8-1', 'P7-T7', dummy ('--', '.-') and connecting channels are not listed
    "chbmit": ("FP1-F7", "F7-T7", "T7-P7", "P7-O1", "FP1-F3", "F3-C3", "C3-P3", "P3-O1", "FP2-F4", "F4-C4", "C4-P4",
               "P4-O2", "FP2-F8", "F8-T8", "T8-P8", "P8-O2", "FZ-CZ", "CZ-PZ"),
}
ALIASES = {"chbmit": {"T8-P8-0": "T8-P8"}}
CASE_INSENSITIVE = {"vrnf"}
# Referential layouts of chbmit test person sub12 (26 segments of chb12_27/28/29): every electrode against one
# common reference, named 'F7-CS2' or bare 'F7', with O1 written '01'. In a difference the reference cancels.
REFERENCE_SUFFIXES = {"chbmit": ("-CS2", "")}
ELECTRODE_ALIASES = {"chbmit": {"01": "O1"}}

UNUSED_PERSONS = {"asym": {"sub99": "29-channel 1000 Hz recording with another montage"}}
SURPRISE_UNNAMED = tuple(f"EEG {i:03d}" for i in range(16))
SURPRISE_UNNAMED_IN_ORDER = {"sub15"}      # 'EEG 000'..'EEG 015' follow the named order (correlation check 0.973)
SURPRISE_UNNAMED_UNUSED = {"sub2"}         # order cannot be confirmed


class ChannelError(ValueError):
    """A segment lacks a listed channel, or a listed channel appears twice."""


class UnusedSegment(ValueError):
    """A segment the design does not use."""


def channel_index(source, subject, names):
    """Positions in the file's channel axis of CHANNELS[source], in list order."""
    names = tuple(names)
    if subject in UNUSED_PERSONS.get(source, {}):
        raise UnusedSegment(f"{source} {subject}: {UNUSED_PERSONS[source][subject]}")
    if source == "surprise" and names == SURPRISE_UNNAMED:
        if subject in SURPRISE_UNNAMED_IN_ORDER:
            return np.arange(len(names))
        if subject in SURPRISE_UNNAMED_UNUSED:
            raise UnusedSegment(f"surprise {subject}: unnamed channels whose order cannot be confirmed")
        raise ChannelError(f"surprise {subject}: unnamed channels with no confirmed order")
    alias = ALIASES.get(source, {})
    key = str.lower if source in CASE_INSENSITIVE else str
    wanted = {key(c) for c in CHANNELS[source]}
    pos = {}
    for i, name in enumerate(names):
        k = key(alias.get(name, name))
        if k in wanted and k in pos:
            raise ChannelError(f"{source} {subject}: channel {name!r} appears twice")
        pos[k] = i
    missing = [c for c in CHANNELS[source] if key(c) not in pos]
    if missing:
        raise ChannelError(f"{source} {subject}: missing {missing}")
    return np.array([pos[key(c)] for c in CHANNELS[source]])


def referential_pairs(source, subject, names):
    """(plus, minus) positions in the file's channel axis of the two electrodes of each CHANNELS[source] entry,
    for a segment with referential channels; None if the source has no referential layout, the segment names a
    listed channel, or no name is a referential electrode (channel_index then decides, and raises as before)."""
    if source not in REFERENCE_SUFFIXES:
        return None
    names = tuple(names)
    alias = ALIASES.get(source, {})
    if any(alias.get(n, n) in CHANNELS[source] for n in names):
        return None
    electrodes = {e for c in CHANNELS[source] for e in c.split("-")}
    rename = ELECTRODE_ALIASES.get(source, {})
    found = {}
    for suffix in REFERENCE_SUFFIXES[source]:
        pos = {}
        for i, name in enumerate(names):
            if not name.endswith(suffix):
                continue
            e = name[:len(name) - len(suffix)]
            e = rename.get(e, e)
            if e in electrodes:
                if e in pos:
                    raise ChannelError(f"{source} {subject}: electrode {e} appears twice "
                                       f"({names[pos[e]]!r}, {name!r})")
                pos[e] = i
        if pos:
            found[suffix] = pos
    if not found:
        return None
    if len(found) > 1:
        raise ChannelError(f"{source} {subject}: referential channels against more than one reference "
                           f"(suffixes {sorted(found)})")
    (pos,) = found.values()
    missing = sorted(electrodes - pos.keys())
    if missing:
        raise ChannelError(f"{source} {subject}: no listed bipolar channel, and the referential channels lack {missing}")
    pairs = [c.split("-") for c in CHANNELS[source]]
    return np.array([pos[a] for a, _ in pairs]), np.array([pos[b] for _, b in pairs])


def select_channels(source, subject, names, x):
    """Rows of x ([channels, time], the file's channel order) for CHANNELS[source], in list order. A referential
    chbmit segment (referential_pairs) gives each bipolar row as the first electrode minus the second."""
    pairs = referential_pairs(source, subject, names)
    if pairs is None:
        return x[channel_index(source, subject, names)]
    return x[pairs[0]] - x[pairs[1]]
