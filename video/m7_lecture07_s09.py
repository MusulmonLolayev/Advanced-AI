"""Module 7, Lecture 7, section 9 (Part 0) — what HNSW costs, and ScaNN. Lines 9.52-9.58.
Numbers: N["hnsw"] (2M + M/(M-1) = 33.07 links, 132 bytes per node, 0.13 GB on 4.10 GB, about 3 %), the years (Guo 2020), recomputed in test_l07.py.
The ScaNN pictures are schematic (a vector, its centroid, an error split in two directions)."""
from m7_lecture07_kit import *

H = N["hnsw"]


class S09Cost(Scene7):
    def construct(self):
        self.section_card(9)
        # 9.52: links per node
        m = H["M"]
        rows = calc([f"2M = {2 * m}", f"+ M/(M−1) = {m}/{m - 1}", f"≈ {H['links_per_node']} {label('m7l7_links')}", f"× {H['link_bytes']} B ≈ {H['bytes_per_node']} B"], size=38).move_to(LEFT * 1.5 + UP * 0.2)
        rows[2].set_color(HILITE)
        rows[3].set_color(GOOD)
        tag = txt("M = " + str(m), size=30, color=GREY_B).move_to(RIGHT * 4.6 + UP * 1.6)
        with self.say("9.52") as (tr, t):
            self.play(FadeIn(tag), run_time=0.4)
            self.cue(tr, t, {"uz": "ikki em tagacha bogʻlanishga", "en": "up to two m links per node"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"uz": "deyarli hech narsa qoʻshmaydi", "en": "adds almost nothing"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"uz": "oʻttiz uchta bogʻlanish", "en": "about thirty-three links per node"})
            self.play(FadeIn(rows[2]), run_time=0.6)
            self.cue(tr, t, {"uz": "bir yuz oʻttiz ikki bayt", "en": "one hundred thirty-two bytes"})
            self.play(FadeIn(rows[3]), run_time=0.6)
        self.clear_all()

        # 9.53: 0.13 GB on 4.10 GB
        vec = Rectangle(width=8.0, height=1.0, stroke_width=0, fill_color=MEM, fill_opacity=0.85)
        gr = Rectangle(width=8.0 * H["graph_gb"] / H["vectors_gb"], height=1.0, stroke_width=0, fill_color=HILITE, fill_opacity=0.95)
        gr.next_to(vec, RIGHT, buff=0)
        bars = VGroup(vec, gr).move_to(LEFT * 0.6 + UP * 0.5)
        vt = txt(f"{H['vectors_gb']:.2f} GB", size=30).next_to(vec, UP, buff=0.15).align_to(vec, LEFT)
        gt = txt(f"{H['graph_gb']} GB", size=26, color=HILITE).next_to(gr, DOWN, buff=0.4)
        pct = txt(f"≈ {H['overhead_pct']} %", size=44, weight=BOLD, color=HILITE).move_to(DOWN * 1.5 + LEFT * 2.0)
        nocomp = chip(label("m7l7_no_compression"), color=RLRED, size=26).move_to(DOWN * 1.5 + RIGHT * 3.2)
        with self.say("9.53") as (tr, t):
            self.cue(tr, t, {"uz": "toʻrt butun oʻndan bir gigabayt vektor ustiga", "en": "on top of four point one gigabytes"})
            self.play(FadeIn(vec), FadeIn(vt), FadeIn(gr), FadeIn(gt), run_time=1.0)
            self.cue(tr, t, {"uz": "uch foiz qoʻshimcha xarajat", "en": "three percent overhead"})
            self.play(FadeIn(pct), run_time=0.6)
            self.cue(tr, t, {"uz": "u siqmaydi", "en": "does not compress"})
            self.play(FadeIn(nocomp, shift=UP * 0.2), run_time=0.6)
        self.clear_all()

        # 9.54: efSearch is the dial
        dial = flow_row(["efSearch ↑", label("m7l7_recall_up"), label("m7l7_time_up")], colors=[HILITE, GOOD, RLRED], width=3.0, height=0.9, size=24, buff=0.7).move_to(UP * 0.8)
        same = txt("efSearch ≈ nprobe", size=30, color=GREY_B).move_to(DOWN * 1.1)
        with self.say("9.54") as (tr, t):
            self.cue(tr, t, {"uz": "ef-search", "en": "ef-search"})
            self.play(FadeIn(dial[0][0]), run_time=0.6)
            self.cue(tr, t, {"uz": "toʻliqlik yuqoriroq, vaqt esa uzoqroq", "en": "higher and time is longer"})
            self.play(FadeIn(dial[0][1:]), FadeIn(dial[1]), run_time=0.9)
            self.cue(tr, t, {"uz": "en-prob bilan bir xil sozlash parametridir", "en": "same dial as n-probe"})
            self.play(FadeIn(same), run_time=0.6)
        self.clear_all()

        # 9.55: greedy descent stuck in a local optimum
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 3, 1], x_length=9.0, y_length=2.6, tips=False, axis_config={"stroke_width": 0, "include_ticks": False})
        fn = lambda x: 1.6 - 0.9 * math.exp(-((x - 3) ** 2) / 0.8) - 1.4 * math.exp(-((x - 7.4) ** 2) / 0.5) + 0.25 * math.cos(x * 0.7)
        curve = ax.plot(fn, x_range=[0.2, 9.8], color=GREY_B, stroke_width=4)
        stuck = Dot(ax.c2p(3.0, fn(3.0)), radius=0.12, color=HILITE)
        goal = Dot(ax.c2p(7.4, fn(7.4)), radius=0.12, color=GOOD)
        VGroup(ax, curve, stuck, goal).move_to(UP * 0.5)
        stuck_l = txt(label("m7l7_stuck"), size=24, color=HILITE).next_to(stuck, UP, buff=0.2)
        goal_l = txt(label("m7l7_true_neighbour"), size=24, color=GOOD).next_to(goal, DOWN, buff=0.2)
        wider = txt("efSearch ↑", size=28, color=GREY_B).move_to(DOWN * 1.8)
        with self.say("9.55") as (tr, t):
            self.play(Create(curve), run_time=0.9)
            self.cue(tr, t, {"uz": "lokal optimumda toʻxtab qolishi", "en": "settle in a local optimum"})
            self.play(FadeIn(stuck), FadeIn(stuck_l), run_time=0.6)
            self.cue(tr, t, {"uz": "haqiqiy qoʻshnining atrofiga", "en": "true neighbour's neighbourhood"})
            self.play(FadeIn(goal), FadeIn(goal_l), run_time=0.6)
            self.cue(tr, t, {"uz": "hech qachon imkonsiz qilmaydi", "en": "never impossible"})
            self.play(FadeIn(wider), run_time=0.6)
        self.clear_all()

        # 9.56: ScaNN: reconstruction versus ranking
        x = Dot([-3.0, 0.5, 0], radius=0.1, color=MEM)
        cen = Dot([-1.6, 1.0, 0], radius=0.1, color=HILITE)
        err = Arrow(x.get_center(), cen.get_center(), buff=0.1, color=RLRED, stroke_width=5)
        xl = txt(label("m7l7_vector"), size=22, color=MEM).next_to(x, DOWN, buff=0.15)
        cl = txt(label("m7l7_centroid"), size=22, color=HILITE).next_to(cen, UP, buff=0.15)
        recon = chip(label("m7l7_reconstruction"), color=RLRED, size=26).move_to(RIGHT * 3.4 + UP * 1.0)
        rank_ = chip(label("m7l7_ranking"), color=GOOD, size=26).move_to(RIGHT * 3.4 + DOWN * 0.4)
        strike = Line(recon.get_left() + LEFT * 0.1, recon.get_right() + RIGHT * 0.1, color=WHITE, stroke_width=5)
        with self.say("9.56") as (tr, t):
            self.play(FadeIn(x), FadeIn(xl), run_time=0.5)
            self.cue(tr, t, {"uz": "tiklash xatosini", "en": "reconstruction error"})
            self.play(FadeIn(cen), FadeIn(cl), GrowArrow(err), FadeIn(recon), run_time=1.0)
            self.cue(tr, t, {"uz": "uning soʻrovga nisbatan qaysi oʻrinda turishi kerak edi", "en": "We wanted its ranking"})
            self.play(Create(strike), FadeIn(rank_), run_time=0.8)
        self.clear_all()

        # 9.57: error along the datapoint's direction hurts more than perpendicular
        o = np.array([-3.5, -1.2, 0])
        xv = np.array([2.6, 1.0, 0])
        u = xv / np.linalg.norm(xv)
        perp = np.array([-u[1], u[0], 0])
        e_par, e_perp = u * 1.4, perp * 0.9
        a_x = Arrow(o, o + xv, buff=0, color=MEM, stroke_width=5)
        a_par = Arrow(o + xv, o + xv + e_par, buff=0, color=RLRED, stroke_width=8)
        a_perp = Arrow(o + xv, o + xv + e_perp, buff=0, color=HILITE, stroke_width=3)
        lp = txt("∥", size=36, color=RLRED).next_to(a_par.get_end(), RIGHT, buff=0.15)
        lq = txt("⊥", size=36, color=HILITE).next_to(a_perp.get_end(), UP, buff=0.15)
        lx = txt(label("m7l7_vector"), size=22, color=MEM).next_to(a_x.get_center(), DOWN, buff=0.3)
        aniso = txt(label("m7l7_anisotropic"), size=32, weight=BOLD, color=GOOD).move_to(DOWN * 2.6)
        with self.say("9.57") as (tr, t):
            self.cue(tr, t, {"uz": "oʻz yoʻnalishi boʻylab", "en": "along the datapoint's direction"})
            self.play(GrowArrow(a_x), FadeIn(lx), GrowArrow(a_par), FadeIn(lp), run_time=1.2)
            self.cue(tr, t, {"uz": "unga perpendikulyar", "en": "perpendicular to it"})
            self.play(GrowArrow(a_perp), FadeIn(lq), run_time=0.8)
            self.cue(tr, t, {"uz": "anizotrop kvantlashi", "en": "anisotropic quantization"})
            self.play(FadeIn(aniso, shift=UP * 0.2), run_time=0.7)
        self.clear_all()

        # 9.58: optimise what you are scored on; lecture 8 forward
        pair = VGroup(chip(label("m7l7_reconstruction"), color=RLRED, size=28), txt("→", size=44), chip(label("m7l7_ranking"), color=GOOD, size=28)).arrange(RIGHT, buff=0.5).move_to(UP * 1.0)
        l8 = txt(label("m7l7_lecture8_ref"), size=30, color=HILITE).move_to(DOWN * 1.4)
        with self.say("9.58") as (tr, t):
            self.cue(tr, t, {"uz": "aslida qaysi miqdor boʻyicha baholanayotgan boʻlsak, aynan oʻshani optimallashtiramiz", "en": "optimise the quantity we are actually scored on"})
            self.play(FadeIn(pair, lag_ratio=0.3), run_time=1.0)
            self.cue(tr, t, {"uz": "sakkizinchi maʼruzadagi", "en": "Lecture 8"})
            self.play(FadeIn(l8, shift=UP * 0.2), run_time=0.7)
        self.clear_all()


SCENES = ["S09Cost"]
