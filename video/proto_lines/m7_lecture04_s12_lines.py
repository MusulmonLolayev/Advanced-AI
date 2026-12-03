"""Prototype: the six lines of Module 7 Lecture 4, section 12 as six scenes.
    LANG_CODE=en manim -ql --media_dir <P>/media proto_lines/m7_lecture04_s12_lines.py S12Three_L3
(S12Three itself, the whole section, is rendered from m7_lecture04_s12.py.)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from line_scenes import line_scene, hashed
from m7_lecture04_s12 import S12Three

for _n in range(1, 7):
    _c = line_scene(S12Three, _n)
    _c.__module__ = __name__
    globals()[_c.__name__] = _c
_h = hashed(S12Three, 'S12Three_H')
_h.__module__ = __name__
S12Three_H = _h
del _c
