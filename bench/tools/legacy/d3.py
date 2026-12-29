"""Project-defined D3 clinical and decade bins for the scored legacy tasks."""

BINS = {('dementia', 'age'): {'qtype': 'binned_scalar', 'unit': 'years', 'bins': [(40, 49), (50, 59), (60, 69), (70, 79)]}, ('dementia', 'mmse'): {'qtype': 'binned_scalar', 'unit': 'points', 'bins': [(0, 17), (18, 23), (24, 30)]}, ('sleep', 'sleep_stage'): {'qtype': 'ordinal', 'levels': ['Wake', 'N1', 'N2', 'N3']}}

class OutsideBins(ValueError):
    """A value that falls in no bin (or is not a level) of its attribute."""

def _range_label(low, high, unit):
    return f"{low} {unit}" if low == high else f"{low} to {high} {unit}"

def labels(source, attribute):
    """All bin labels (or levels) of an attribute in ascending order."""
    d = BINS[(source, attribute)]
    if d["qtype"] == "ordinal":
        return list(d["levels"])
    return [_range_label(lo, hi, d["unit"]) for lo, hi in d["bins"]]

def bin_label(source, attribute, value):
    """Bin label of a scalar value (e.g. 62.0 -> "60 to 69 years"), or the level itself for an ordinal
    attribute. Raises OutsideBins when the value is in no bin."""
    d = BINS[(source, attribute)]
    if d["qtype"] == "ordinal":
        if value not in d["levels"]:
            raise OutsideBins(f"{source}:{attribute}: {value!r} is not a level")
        return value
    for lo, hi in d["bins"]:
        if lo <= value <= hi:
            return _range_label(lo, hi, d["unit"])
    raise OutsideBins(f"{source}:{attribute}: {value} {d['unit']} is outside every bin")

ASKED_AS_D3 = (("dementia", "age"), ("dementia", "mmse"), ("sleep", "sleep_stage"))
