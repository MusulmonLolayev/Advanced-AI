"""Module 7, Lecture 6, section 15 (Part 1) — late interaction: ColBERT. Lines 15.76-15.82.
No numbers beyond the symbols (d, i, j) and N["years"]["colbert"] 2020. The MaxSim picture of 15.81 is an illustration: the query tokens and the document tokens are real
words (the slide's stand-in sentence for Uzbek, the real text of WTR 4 for English); the arrows show which token a query token matches best, not scores."""
from m7_lecture06_kit import *

DOC = LAW.ARTICLES["WTR 4" if UK else "182"]["text"]
TOK = "hours" if UK else "vaqtining"           # the query token the narration names (line 15.81)
QUERY_TOKENS = ("working", "hours", "weekly") if UK else ("ish", "vaqtining", "davomiyligi")


def doc_window(text, around=TOK, before=3, after=3):
    toks = re.findall(r"[\w’']+", text)
    i = next(k for k, w in enumerate(toks) if w.lower() == around)
    return toks[max(0, i - before): i + after + 1], toks[max(0, i - before): i + after + 1].index(toks[i])


class S15Late(Scene7):
    def construct(self):
        self.section_card(15)
        # 15.76: one vector per article: everything has to survive the compression
        art = VGroup(*[chip(lab(k), color=c, size=22) for k, c in (("m7l6_hours", GOOD), ("m7l6_scheduling", HILITE), ("m7l6_exceptions", RLRED))]).arrange(DOWN, buff=0.2).move_to(LEFT * 4.2 + UP * 0.2)
        pt = VGroup(Dot(radius=0.14, color=DENSE), txt(label("m7l6_one_vector"), size=24, color=DENSE)).arrange(RIGHT, buff=0.2).move_to(RIGHT * 3.4 + UP * 0.2)
        ars = VGroup(*[arrow(c.get_right(), pt.get_left(), buff=0.15, color=GREY_B, sw=3) for c in art])
        with self.say("15.76") as (tr, t):
            self.cue(tr, t, {"uz": "Bi-enkoder savolni bilishidan oldin", "en": "compresses a whole article"})
            self.play(FadeIn(art), run_time=0.8)
            self.cue(tr, t, {"uz": "butun moddani di ta songa siqadi", "en": "before it knows the question"})
            self.play(Create(ars), FadeIn(pt), run_time=1.0)
            self.cue(tr, t, {"uz": "shu siqishdan omon chiqishi kerak edi", "en": "survive that compression"})
            self.play(Indicate(pt, color=HILITE), run_time=0.6)
        self.clear_all()

        # 15.77: a question about one topic is compared with the average of all three
        art = VGroup(*[chip(lab(k), color=c, size=22) for k, c in (("m7l6_hours", GOOD), ("m7l6_scheduling", HILITE), ("m7l6_exceptions", RLRED))]).arrange(DOWN, buff=0.2).move_to(LEFT * 4.2 + UP * 0.2)
        avg = VGroup(Dot(radius=0.14, color=DENSE), txt(label("m7l6_one_vector"), size=22, color=DENSE)).arrange(DOWN, buff=0.15).move_to(RIGHT * 0.4 + UP * 0.2)
        q = chip(label("query"), color=GOOD, size=26).move_to(RIGHT * 4.2 + UP * 0.2)
        with self.say("15.77") as (tr, t):
            self.cue(tr, t, {"uz": "Ish vaqti, ish beruvchining ish jadvalini tuzish majburiyati", "en": "working hours, the employer's scheduling duty"})
            self.play(FadeIn(art), run_time=0.8)
            self.cue(tr, t, {"uz": "bitta nuqtaga aylanadi", "en": "becomes one point"})
            self.play(FadeIn(avg), run_time=0.7)
            self.cue(tr, t, {"uz": "uchalasining oʻrtachasi", "en": "average of all three"})
            self.play(FadeIn(q), Create(DashedLine(q.get_left(), avg.get_right(), color=GREY_B)), run_time=0.9)
        self.clear_all()

        # 15.78: a cross-encoder reads the question first but cannot be a first stage
        ce = node(label("cross_encoder"), color=DENSE, width=3.4, height=1.0, size=28).move_to(LEFT * 2.2 + UP * 0.2)
        fs = VGroup(txt(label("first_stage"), size=26, color=GREY_B), cross(0.18)).arrange(RIGHT, buff=0.3).move_to(RIGHT * 3.2 + UP * 0.2)
        with self.say("15.78") as (tr, t):
            self.cue(tr, t, {"uz": "avval savolni oʻqiydi", "en": "reads the question first"})
            self.play(FadeIn(ce), run_time=0.7)
            self.cue(tr, t, {"uz": "birinchi pogʻona boʻla olmaydi", "en": "cannot be a first stage"})
            self.play(FadeIn(fs), run_time=0.8)
        self.clear_all()

        # 15.79: late interaction: a vector per token on both sides, compared afterwards
        qrow = VGroup(*[vec(3, color=GOOD, vertical=True, w=0.34) for _ in range(3)]).arrange(RIGHT, buff=0.15)
        drow = VGroup(*[vec(3, color=DENSE, vertical=True, w=0.34) for _ in range(8)]).arrange(RIGHT, buff=0.12)
        qn = txt(label("query"), size=22, color=GOOD)
        dn = txt(label("m7l6_article"), size=22, color=DENSE)
        left = VGroup(qrow, qn).arrange(DOWN, buff=0.2).move_to(LEFT * 4.6 + UP * 0.2)
        right = VGroup(drow, dn).arrange(DOWN, buff=0.2).move_to(RIGHT * 0.9 + UP * 0.2)
        mid = chip(label("m7l6_late"), color=HILITE, size=26).move_to(DOWN * 1.8)
        with self.say("15.79") as (tr, t):
            self.cue(tr, t, {"uz": "har bir token uchun bittadan vektor", "en": "one vector per token"})
            self.play(FadeIn(left), FadeIn(right), run_time=1.0)
            self.cue(tr, t, {"uz": "solishtirishni esa keyinga", "en": "postpone the comparison"})
            self.play(FadeIn(mid), run_time=0.7)
        self.clear_all()

        # 15.80: MaxSim
        f = txt(NAME["scr_maxsim"], size=40).move_to(UP * 1.6)
        ref = txt(label("m7l6_ref_khattab"), size=22, color=GREY_B).move_to(DOWN * 2.4)
        with self.say("15.80") as (tr, t):
            self.cue(tr, t, {"uz": "MaxSim yordamida ball qoʻyadi", "en": "scores with MaxSim"})
            self.play(FadeIn(f), FadeIn(ref), run_time=0.9)
            self.cue(tr, t, {"uz": "hujjatning istalgan joyidan unga eng yaxshi mos keladiganini", "en": "best match anywhere in the document"})
            self.play(Indicate(f, color=HILITE, scale_factor=1.03), run_time=0.9)
            self.cue(tr, t, {"uz": "bularni qoʻshib chiqamiz", "en": "add those up"})
            self.play(Indicate(f, color=GOOD, scale_factor=1.03), run_time=0.6)
        self.clear_all()

        # 15.81: the query token 'hours' finds 'hours' in the target provision (the arrows show the match, not scores)
        win, hi = doc_window(DOC)
        qt = VGroup(*[txt(w_, size=28, color=GOOD) for w_ in QUERY_TOKENS]).arrange(RIGHT, buff=0.7).move_to(UP * 1.6)
        dt = VGroup(*[txt(w_, size=28, color=(HILITE if i == hi else WHITE)) for i, w_ in enumerate(win)]).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.8)
        dt = fit(dt, 12.0)
        shape = hypo(VGroup(qt, dt), note=True).move_to(UP * 0.1)
        a1 = arrow(qt[QUERY_TOKENS.index(TOK)].get_bottom(), dt[hi].get_top(), color=HILITE, buff=0.1)
        with self.say("15.81") as (tr, t):
            self.cue(tr, t, {"uz": "soʻrovdagi «vaqtining» tokeni", "en": "the query token"})
            self.play(FadeIn(shape[0]), FadeIn(qt), FadeIn(dt), FadeIn(shape[2]), run_time=1.0)
            self.cue(tr, t, {"uz": "umid qilishimizga hojat qolmaydi", "en": "instead of hoping"})
            self.play(GrowArrow(a1), Indicate(dt[hi], color=HILITE), run_time=0.9)
        self.clear_all()

        # 15.82: the document side is precomputed; only the comparison is late
        doc_side = txt(label("m7l6_document_side"), size=28, color=DENSE).move_to(LEFT * 3.6 + UP * 0.6)
        q_side = txt(label("query"), size=28, color=GOOD).move_to(RIGHT * 3.6 + UP * 0.6)
        late = chip(label("m7l6_late"), color=HILITE, size=30).move_to(DOWN * 1.2)
        with self.say("15.82") as (tr, t):
            self.cue(tr, t, {"uz": "soʻrovni hech qachon koʻrmaydi", "en": "never sees the query"})
            self.play(FadeIn(doc_side), FadeIn(q_side), run_time=0.9)
            self.cue(tr, t, {"uz": "Faqat solishtirish keyinga qoldiriladi", "en": "Only the comparison is deferred"})
            self.play(FadeIn(late), run_time=0.7)
            self.cue(tr, t, {"uz": "buni saqlash qanchaga tushadi", "en": "what does it cost to store"})
            self.play(Indicate(late, color=HILITE), run_time=0.6)
        self.clear_all()


SCENES = ["S15Late"]
