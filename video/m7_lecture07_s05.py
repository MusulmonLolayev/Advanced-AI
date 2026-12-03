"""Module 7, Lecture 7, section 5 (Part 0) — product quantization: a vector in 64 bytes. Lines 5.27-5.33.
Numbers: N["pq"] (M = 64, 16 dims per piece, 256 centroids, 4,096 -> 64 bytes, 64x, 4,096 GB -> 64 GB, 1 MiB codebooks, the 64 x 256 table of 64 KB, 64 lookups),
all recomputed in test_l07.py. The codes drawn (hexadecimal) are seeded draws that illustrate the shape; they are not data."""
from m7_lecture07_kit import *

PQ = N["pq"]


def pieces(n_shown=3, width=11.0):
    """One long vector cut into M pieces: the first n_shown, an ellipsis and the last, each with its dimension range."""
    w = width / (n_shown + 2)
    boxes, labs = VGroup(), VGroup()
    idx = list(range(n_shown)) + [None, PQ["m"] - 1]
    for k, i in enumerate(idx):
        x = -width / 2 + w * (k + 0.5)
        if i is None:
            boxes.add(txt("…", size=34, color=GREY_B).move_to([x, 0, 0]))
            labs.add(VGroup())
            continue
        boxes.add(Rectangle(width=w - 0.1, height=0.6, stroke_color=RLBLUE, stroke_width=3, fill_color=GREY_D, fill_opacity=0.5).move_to([x, 0, 0]))
        labs.add(txt(f"{i * PQ['sub_dims'] + 1}–{(i + 1) * PQ['sub_dims']}", size=20, color=GREY_B).move_to([x, 0.6, 0]))
    return boxes, labs, w


class S05PQ(Scene7):
    def construct(self):
        self.section_card(5)
        # 5.27: IVF still stores every vector at full width
        col = VGroup(*[Rectangle(width=3.2, height=0.3, stroke_color=MEM, stroke_width=2, fill_color=MEM, fill_opacity=0.6) for _ in range(7)]).arrange(DOWN, buff=0.1).move_to(LEFT * 3.2)
        mem = txt(label("memory"), size=34, weight=BOLD, color=RLRED).move_to(RIGHT * 3.0 + UP * 0.6)
        full = txt(f"{PQ['bytes_full']} B", size=26, color=GREY_B).next_to(col, UP, buff=0.2)
        with self.say("5.27") as (tr, t):
            self.cue(tr, t, {"uz": "har bir vektorni toʻliq kenglikda saqlaydi", "en": "stores every vector at full width"})
            self.play(FadeIn(col, lag_ratio=0.1), FadeIn(full), run_time=1.0)
            self.cue(tr, t, {"uz": "xotirani kamaytirishga", "en": "attacks the memory"})
            self.play(FadeIn(mem, shift=UP * 0.2), run_time=0.7)
        self.clear_all()

        # 5.28: cut into M pieces
        boxes, labs, w = pieces()
        grp = VGroup(boxes, labs).move_to(UP * 0.6)
        whole = txt(f"D = {num(N['d'])}", size=30, color=HILITE).next_to(grp, UP, buff=0.5)
        m_ = txt(f"M = {PQ['m']}  →  {PQ['sub_dims']}", size=34, weight=BOLD, color=GOOD).move_to(DOWN * 1.6)
        with self.say("5.28") as (tr, t):
            self.play(FadeIn(whole), run_time=0.5)
            self.cue(tr, t, {"uz": "em ta qism-vektorga boʻlamiz", "en": "split each vector into m subvectors"})
            self.play(FadeIn(boxes), run_time=0.9)
            self.cue(tr, t, {"uz": "oʻn olti oʻlchamli", "en": "sixteen dimensions"})
            self.play(FadeIn(labs), FadeIn(m_), run_time=0.8)
        self.clear_all()

        # 5.29: a codebook per piece, one byte per piece
        boxes, labs, w = pieces()
        boxes.move_to(UP * 1.9)
        books = VGroup(*[node(label("m7l7_codebook"), color=GOOD, width=w - 0.15, height=0.6, size=16).move_to([b.get_center()[0], 0.4, 0]) for i, b in enumerate(boxes) if i != 3])
        rng = np.random.default_rng(2)
        codes = VGroup(*[mono(f"0x{int(rng.integers(0, 256)):02X}", size=22, color=HILITE).move_to([b.get_center()[0], -1.2, 0]) for i, b in enumerate(boxes) if i != 3])
        arrows = VGroup(*[Arrow([b.get_center()[0], 1.55, 0], [b.get_center()[0], 0.75, 0], buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.3) for i, b in enumerate(boxes) if i != 3])
        arrows2 = VGroup(*[Arrow([b.get_center()[0], 0.05, 0], [b.get_center()[0], -0.9, 0], buff=0, color=WHITE, stroke_width=3, max_tip_length_to_length_ratio=0.3) for i, b in enumerate(boxes) if i != 3])
        cents = txt(f"{PQ['k_sub']} × {label('m7l7_centroid')}", size=26, color=GREY_B).move_to(DOWN * 2.2 + LEFT * 3.5)
        byte = txt("1 B", size=30, color=HILITE).move_to(DOWN * 2.2 + RIGHT * 3.0)
        with self.say("5.29") as (tr, t):
            self.play(FadeIn(boxes), run_time=0.5)
            self.cue(tr, t, {"uz": "ikki yuz ellik oltita markazli key-oʻrtachalar usulini", "en": "k-means with two hundred fifty-six centroids"})
            self.play(FadeIn(books), FadeIn(arrows), FadeIn(cents), run_time=0.9)
            self.cue(tr, t, {"uz": "qaysi markazga tushganini", "en": "which centroid each piece landed on"})
            self.play(FadeIn(arrows2), FadeIn(codes), run_time=0.9)
            self.cue(tr, t, {"uz": "bir bayt yetadi", "en": "One byte per piece"})
            self.play(FadeIn(byte), run_time=0.6)
        self.clear_all()

        # 5.30: 4,096 bytes -> 64 bytes, 64x; 4,096 GB -> 64 GB
        big = Rectangle(width=PQ["reduction"] * 0.1, height=0.5, stroke_width=0, fill_color=COST, fill_opacity=0.9)
        small = Rectangle(width=0.1, height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.95)
        bs = VGroup(big, small).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(LEFT * 1.5 + UP * 1.3)
        bt = VGroup(txt(f"{num(PQ['bytes_full'])} B", size=30), txt(f"{num(PQ['bytes_code'])} B", size=30, color=GOOD))
        bt[0].next_to(big, RIGHT, buff=0.3)
        bt[1].next_to(small, RIGHT, buff=0.3)
        red = txt(f"{PQ['reduction']}×", size=54, weight=BOLD, color=HILITE).move_to(RIGHT * 4.6 + UP * 1.3)
        gb = txt(f"{num(PQ['gb_full'])} GB  →  {PQ['gb_code']} GB", size=36, color=WHITE).move_to(DOWN * 1.3)
        n_ = tagged(num(C.N_BIG), label("m7l7_vectors"), size=26, color=GREY_B).next_to(gb, DOWN, buff=0.3)
        with self.say("5.30") as (tr, t):
            self.cue(tr, t, {"uz": "toʻrt ming toʻqson olti bayt", "en": "four thousand ninety-six bytes"})
            self.play(FadeIn(big), FadeIn(bt[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "oltmish toʻrt bayt egallaydi", "en": "now takes sixty-four"})
            self.play(FadeIn(small), FadeIn(bt[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "oltmish toʻrt marta kichik", "en": "sixty-four times smaller"})
            self.play(FadeIn(red, shift=UP * 0.2), run_time=0.6)
            self.cue(tr, t, {"uz": "Bir milliard vektorda", "en": "At a billion vectors"})
            self.play(FadeIn(gb), FadeIn(n_), run_time=0.8)
        self.clear_all()

        # 5.31: the codebooks are free: 1 MiB
        eq = txt(f"{PQ['m']} × {PQ['k_sub']} × {PQ['sub_dims']} × 4 B", size=42).move_to(UP * 0.9)
        res = txt(f"= {num(PQ['codebook_bytes'])} B = 1 MiB", size=42, weight=BOLD, color=HILITE).next_to(eq, DOWN, buff=0.4)
        once = tick(0.25).next_to(res, DOWN, buff=0.5)
        with self.say("5.31") as (tr, t):
            self.cue(tr, t, {"uz": "esa tekin", "en": "are free"})
            self.play(FadeIn(eq), run_time=0.8)
            self.cue(tr, t, {"uz": "bir mebibayt chiqadi", "en": "one mebibyte"})
            self.play(FadeIn(res), run_time=0.7)
            self.cue(tr, t, {"uz": "butun korpus uchun bir marta", "en": "once, for the whole corpus"})
            self.play(FadeIn(once), run_time=0.6)
        self.clear_all()

        # 5.32: the lookup table: 64 x 256, 64 KB, 64 lookups and adds
        tbl = Rectangle(width=4.2, height=2.6, stroke_color=GOOD, stroke_width=3, fill_color=GREY_D, fill_opacity=0.35).move_to(LEFT * 3.6 + UP * 0.3)
        for i in range(1, 8):
            tbl.add(Line(tbl.get_corner(UL) + RIGHT * 0.525 * i, tbl.get_corner(DL) + RIGHT * 0.525 * i, color=GREY_D, stroke_width=1))
        tn = txt(f"{PQ['m']} × {PQ['k_sub']}", size=34, weight=BOLD, color=GOOD).next_to(tbl, UP, buff=0.15)
        tk = txt(f"{num(PQ['table_bytes'] // 1024)} KB", size=28, color=HILITE).next_to(tbl, DOWN, buff=0.2)
        look = tagged(PQ["lookups"], label("m7l7_lookups_adds"), size=30, value_color=HILITE, value_weight=BOLD).move_to(RIGHT * 3.0 + UP * 0.8)
        nomul = txt("0 ×  ·", size=30, color=GOOD).next_to(look, DOWN, buff=0.4)
        with self.say("5.32") as (tr, t):
            self.cue(tr, t, {"uz": "barcha ikki yuz ellik oltita markazga oʻxshashligini", "en": "similarity to all two hundred fifty-six centroids"})
            self.play(FadeIn(tbl), FadeIn(tn), run_time=0.8)
            self.cue(tr, t, {"uz": "oltmish toʻrt kilobayt", "en": "sixty-four kilobytes"})
            self.play(FadeIn(tk), run_time=0.6)
            self.cue(tr, t, {"uz": "oltmish toʻrt marta jadvaldan olish va qoʻshish", "en": "sixty-four lookups and additions"})
            self.play(FadeIn(look), run_time=0.6)
            self.cue(tr, t, {"uz": "koʻpaytirish esa umuman kerak boʻlmaydi", "en": "no multiplications at all"})
            self.play(FadeIn(nomul), run_time=0.6)
        self.clear_all()

        # 5.33: two articles on one code: indistinguishable, permanently
        a = node("A", color=GREY_B, width=2.6, height=0.8, size=22).move_to(LEFT * 4.2 + UP * 0.9)
        b = node("B", color=GREY_B, width=2.6, height=0.8, size=22).move_to(LEFT * 4.2 + DOWN * 0.9)
        code = mono("0x2A", size=36, color=HILITE).move_to(RIGHT * 1.0)
        arr = VGroup(Arrow(a.get_right(), code.get_left() + LEFT * 0.1, buff=0.1, color=WHITE), Arrow(b.get_right(), code.get_left() + LEFT * 0.1, buff=0.1, color=WHITE))
        same = fit(txt("A = B", size=44, weight=BOLD, color=RLRED), 4.6).move_to(RIGHT * 4.4)
        with self.say("5.33") as (tr, t):
            self.play(FadeIn(a), FadeIn(b), run_time=0.5)
            self.cue(tr, t, {"uz": "bu uning markazi", "en": "is its centroid now"})
            self.play(FadeIn(arr), FadeIn(code), run_time=0.9)
            self.cue(tr, t, {"uz": "ajratib boʻlmaydi", "en": "indistinguishable"})
            self.play(FadeIn(same, shift=LEFT * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "doimiy boʻlib qoladi", "en": "permanent"})
            self.play(Indicate(same, color=RLRED, scale_factor=1.1), run_time=0.6)
        self.clear_all()


SCENES = ["S05PQ"]
