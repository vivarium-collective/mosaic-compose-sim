"""MOSAIC visualizations — ``Visualization`` Step subclasses the studies address
as ``local:<ClassName>``.

Exposing them here makes the subpackage a real package (so it ships in the wheel)
and imports every class so the ``local:<ClassName>`` addresses resolve under a
non-editable (wheel) install, not just an editable checkout. Each import is
guarded so an optional plotting/backing dependency being absent skips that one
class rather than failing the whole import.
"""
from __future__ import annotations

import importlib as _importlib

_MODULES = {
    "amine_crossfeeding": ["AmineCrossfeeding"],
    "biofilm_growth": ["BiofilmColonyGrowth"],
    "coculture_competition": ["CocultureCompetition"],
    "dfba_growth": ["DFBAGrowth"],
    "estrogen_enterohepatic": ["EstrogenEnterohepatic"],
    "glv_competition": ["GLVCompetition"],
    "glv_phase_portrait": ["GLVPhasePortrait"],
    "onecarbon_homocysteine": ["OneCarbonHomocysteine"],
}

__all__ = []
for _mod, _names in _MODULES.items():
    try:
        _m = _importlib.import_module(f"{__name__}.{_mod}")
    except Exception:  # noqa: BLE001 — optional dependency absent; skip this viz
        continue
    for _n in _names:
        _cls = getattr(_m, _n, None)
        if _cls is not None:
            globals()[_n] = _cls
            __all__.append(_n)
