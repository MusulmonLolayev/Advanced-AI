"""Module 7, Lecture 4 — Multi-agent orchestration. One video, built like the slides: a lecture opening, Part 0 (Orchestrator and
subagents, sections 1-10), Part 1 (Frameworks and failure recovery, sections 11-18), the closing.

    m7_lecture04_s00.py                          lecture opening
    m7_lecture04_s01.py … m7_lecture04_s10.py    Part 0, sections 1-10 (the part card rides on section 1's card)
    m7_lecture04_s11.py … m7_lecture04_s18.py    Part 1, sections 11-18 (the part card rides on section 11's card)
    m7_lecture04_s19.py                          the closing (lines 99-101, in section 18's key range) and the outro

ONE video for the lecture: render.sh concatenates every scene of SCENES.

The pictures are scene pieces (scene_pieces.py): each section file only runs its section's pieces, one small file per narrated line,
scenes/m7_lecture04/sNN/<line id>.py, in the order of the section's order.txt. The drawing helpers the pieces share are in the kit.

Narration: narration/m7_lecture04_en.md (English, UK law) and narration/m7_lecture04.md (Uzbek, Labor Code; stage 2: the Uzbek draft of 2026-11-13, unapproved, the italic
English line is a gloss), read by m7_lecture04_kit.py. Numbers: m7/raw/l04_numbers.json (m7/capture_l04.py, tested by m7/test_l04.py);
agent runs: agents/class_agent/traces/ (uk/ for the English video).
    LANG_CODE=en JOBS=1 ./render.sh m7_lecture04 l
"""
import importlib

SCENES = []
for _n in range(20):
    _name = f"m7_lecture04_s{_n:02d}"
    _m = importlib.import_module(_name)
    for _s in _m.SCENES:
        _cls = getattr(_m, _s)
        _cls.__module__ = __name__
        globals()[_s] = _cls
        SCENES.append(_s)

# tools/CUT_HOOKS.md (H3): the scenes of a cut section are left out
from lecture_kit import cuts, without_cut_sections
if cuts("m7_lecture04")["sections"]:
    _keep = {c.__name__ for c in without_cut_sections("m7_lecture04", [globals()[_s] for _s in SCENES])}
    SCENES = [_s for _s in SCENES if _s in _keep]
