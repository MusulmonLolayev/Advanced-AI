"""Module 7, Lecture 6 — Dense retrieval and embedding models. One video, built like the slides: a lecture opening, Part 0
(Bi-encoders and contrastive training, sections 1-11), Part 1 (Model families and hybrid retrieval, sections 12-18), the closing.

    m7_lecture06_s00.py                          lecture opening
    m7_lecture06_s01.py … m7_lecture06_s11.py    Part 0, sections 1-11 (the part card rides on section 1's card)
    m7_lecture06_s12.py … m7_lecture06_s18.py    Part 1, sections 12-18 (the part card rides on section 12's card)
    m7_lecture06_s19.py                          the closing (lines 106-108, in section 18's key range) and the outro

ONE video: render.sh concatenates every scene of SCENES (join_parts.sh pads each scene's audio, then joins them).

Narration: narration/m7_lecture06.md (bilingual: the Uzbek draft of 2026-11-13, unapproved, with the English gloss, on the Labor Code) and narration/m7_lecture06_en.md (the English
video, UK law), read by m7_lecture06_kit.py. Numbers: m7/raw/l06_numbers.json (m7/capture_l06.py, tested by m7/test_l06.py); agent runs: agents/class_agent/traces/
(and traces/uk/ for English).
    LANG_CODE=en JOBS=1 ./render.sh m7_lecture06 m
"""
import importlib

SCENES = []
for _n in range(20):
    _name = f"m7_lecture06_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture06")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture06", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
