"""Module 7, Lecture 5 — Retrieval-augmented generation: architecture end to end. One video, built like the slides: a lecture opening, Part 0
(The RAG pipeline, sections 1-10), Part 1 (Improving retrieval quality, sections 11-19), the closing.

    m7_lecture05_s00.py                          lecture opening
    m7_lecture05_s01.py … m7_lecture05_s10.py    Part 0, sections 1-10 (the part card rides on section 1's card)
    m7_lecture05_s11.py … m7_lecture05_s19.py    Part 1, sections 11-19 (the part card rides on section 11's card)
    m7_lecture05_s20.py                          the closing (lines 123-125, in section 19's key range) and the outro

ONE video: render.sh concatenates every scene of SCENES (join_parts.sh pads each scene's audio, then joins them).

Narration: narration/m7_lecture05.md (the Uzbek draft of 2026-11-13, none of it approved; the English gloss under each line is on the Labor Code) and
narration/m7_lecture05_en.md (the English video's text, on UK law), read by m7_lecture05_kit.py. Numbers: m7/raw/l05_numbers.json
(m7/capture_l05.py, tested by m7/test_l05.py; N["uz"] / N["uk"] by law); agent runs: agents/class_agent/traces/ and traces/uk/.
    LANG_CODE=en JOBS=1 ./render.sh m7_lecture05 m
"""
import importlib

SCENES = []
for _n in range(21):
    _name = f"m7_lecture05_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture05")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture05", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
