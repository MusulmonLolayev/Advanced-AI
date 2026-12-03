"""Module 7, Lecture 5, section 18 (Part 1) — Self-RAG and Fusion-in-Decoder (slides "Self-RAG: Deciding Whether to Retrieve At All", "Fusion-in-Decoder:
Using More Passages Than Fit"; Asai et al., 2023; Izacard & Grave, 2021). Lines 18.108-18.117. Numbers: N["fid"] (100 passages, 51.4 %, 44.5 %: the slide's; Izacard & Grave 2021, Table 1
figures, cited, not recomputed); no data of our own."""
from m7_lecture05_kit import *


class S18SelfFid(Scene7):
    def construct(self):
        self.section_card(18)
        # 18.108: retrieving once per query, always: both halves wrong
        qs = VGroup(*[slip(label(k), size=24, width=4.0) for k in ("m7l5_needs_several", "m7l5_needs_one", "m7l5_needs_none")]).arrange(RIGHT, buff=0.4).move_to(UP * 0.6)
        fit(qs, 12.4)
        with self.say("18.108") as (tr, t):
            self.cue(tr, t, {"en": "retrieves once per query", "uz": "har bir soʻrov uchun doim bir marta qidirib topadi"})
            self.play(FadeIn(qs[1]), run_time=0.6)
            self.cue(tr, t, {"en": "Some queries need several passes", "uz": "Baʼzi soʻrovlarga bir necha marta qidirish kerak"})
            self.play(FadeIn(qs[0]), run_time=0.6)
            self.cue(tr, t, {"en": "some need none", "uz": "baʼzilariga esa umuman kerak emas"})
            self.play(FadeIn(qs[2]), run_time=0.6)
        self.clear_all()

        # 18.109: Self-RAG: a retrieve token decides on demand
        stream = VGroup(txt("…", size=30), mono("[Retrieve]", size=28, color=HILITE), txt("…", size=30)).arrange(RIGHT, buff=0.3).move_to(UP * 0.6)
        yn = VGroup(tick(0.3), cross(0.3)).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.0)
        with self.say("18.109") as (tr, t):
            self.cue(tr, t, {"en": "reflection tokens", "uz": "mulohaza tokenlarini"})
            self.play(FadeIn(stream[0]), FadeIn(stream[2]), run_time=0.5)
            self.cue(tr, t, {"en": "A retrieve token decides", "uz": "Qidiruv tokeni esa"})
            self.play(FadeIn(stream[1]), FadeIn(yn), run_time=0.8)
        self.clear_all()

        # 18.110: three critique tokens
        toks = VGroup(*[mono(f"[{k}]", size=30, color=c) for k, c in (("Relevant", THINK), ("Supported", GOOD), ("Useful", HILITE))]).arrange(RIGHT, buff=1.0).move_to(UP * 0.4)
        with self.say("18.110") as (tr, t):
            self.cue(tr, t, {"en": "relevant", "uz": "parcha mosmi"})
            self.play(FadeIn(toks[0]), run_time=0.5)
            self.cue(tr, t, {"en": "supported by it", "uz": "parcha bilan qoʻllab-quvvatlanadimi"})
            self.play(FadeIn(toks[1]), run_time=0.5)
            self.cue(tr, t, {"en": "useful", "uz": "javob foydalimi"})
            self.play(FadeIn(toks[2]), run_time=0.5)
        self.clear_all()

        # 18.111: why it belongs in a legal agent: the verifier checks what Self-RAG states
        sup = mono("[Supported]", size=28, color=GOOD).move_to(LEFT * 3.0 + UP * 0.4)
        ver = node(label("verifier"), color=GOOD, width=2.6, height=0.9, size=26).move_to(RIGHT * 1.0 + UP * 0.4)
        a = Arrow(sup.get_right(), ver.get_left(), buff=0.2, color=GREY_B)
        with self.say("18.111") as (tr, t):
            self.cue(tr, t, {"en": "Supported by the retrieved passage", "uz": "Topilgan parcha bilan qoʻllab-quvvatlanadi"})
            self.play(FadeIn(sup), run_time=0.6)
            self.cue(tr, t, {"en": "the verifier of the last lecture", "uz": "oʻtgan maʼruzadagi tekshiruvchi"})
            self.play(FadeIn(a), FadeIn(ver), run_time=0.7)
            self.cue(tr, t, {"en": "where a harness can read it", "uz": "baholash muhiti oʻqiy oladi"})
            self.play(Indicate(sup, color=GOOD), run_time=0.5)
        self.clear_all()

        # 18.112: pasting k chunks costs attention quadratic in the length
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 100, 20], x_length=5.5, y_length=3.0, tips=False, axis_config={"color": GREY_B, "include_ticks": False, "stroke_width": 2}).move_to(LEFT * 2.5 + UP * 0.3)
        curve = ax.plot(lambda x: x * x, x_range=[0, 10], color=RLRED, stroke_width=5)
        cap = txt("k", size=44, weight=BOLD, color=HILITE).move_to(RIGHT * 4.0 + UP * 0.6)
        with self.say("18.112") as (tr, t):
            self.cue(tr, t, {"en": "attention quadratic in the total length", "uz": "eʼtibor umumiy uzunlikka kvadratik bogʻliq"})
            self.play(FadeIn(ax), Create(curve), run_time=1.2)
            self.cue(tr, t, {"en": "caps k at a handful", "uz": "key ni bir nechtagina bilan cheklaydi"})
            self.play(FadeIn(cap), run_time=0.6)
        self.clear_all()

        # 18.113: FiD: encode each passage separately, the decoder attends across all
        encs = VGroup(*[node(f"{label('encoder')}", color=GREY_B, width=1.9, height=0.55, size=18) for _ in range(4)]).arrange(DOWN, buff=0.2).move_to(LEFT * 3.5 + UP * 0.2)
        dec = node(label("decoder"), color=SOFT, width=2.4, height=1.0, size=26).move_to(RIGHT * 2.5 + UP * 0.2)
        arrs = VGroup(*[Arrow(e.get_right(), dec.get_left(), buff=0.1, color=GREY_B, stroke_width=3) for e in encs])
        pq = VGroup(*[txt(f"{i}", size=20, color=GOOD).next_to(e, LEFT, buff=0.25) for i, e in enumerate(encs, 1)])
        with self.say("18.113") as (tr, t):
            self.cue(tr, t, {"en": "encodes each retrieved passage separately", "uz": "har bir topilgan parchani alohida"})
            self.play(FadeIn(encs), FadeIn(pq), run_time=0.9)
            self.cue(tr, t, {"en": "attend across all of them at once", "uz": "ularning barchasiga bir vaqtda eʼtibor qaratish"})
            self.play(FadeIn(arrs), FadeIn(dec), run_time=0.9)
            self.cue(tr, t, {"en": "fully parallel", "uz": "toʻliq parallel bajariladi"})
            self.play(Indicate(encs, color=HILITE, scale_factor=1.02), run_time=0.6)
        self.clear_all()

        # 18.114: the reported figures (the slide's, cited)
        f = N["fid"]
        mx = max(f["em"], f["rag_seq_em"])
        b1 = Rectangle(width=6.0 * f["em"] / mx, height=0.6, stroke_width=0, fill_color=GOOD, fill_opacity=0.8)
        b2 = Rectangle(width=6.0 * f["rag_seq_em"] / mx, height=0.6, stroke_width=0, fill_color=GREY_B, fill_opacity=0.8)
        rows = VGroup(b1, b2).arrange(DOWN, aligned_edge=LEFT, buff=0.6).move_to(UP * 0.4 + RIGHT * 0.5)
        n1 = txt(f"{f['em']} %", size=28, weight=BOLD, color=HILITE).next_to(b1, RIGHT, buff=0.2)
        n2 = txt(f"{f['rag_seq_em']} %", size=28, weight=BOLD, color=HILITE).next_to(b2, RIGHT, buff=0.2)
        l1 = VGroup(txt(label("m7l5_fid"), size=22), txt(str(f["passages"]), size=20, color=GREY_B)).arrange(DOWN, buff=0.1).next_to(b1, LEFT, buff=0.3)
        l2 = txt(label("m7l5_rag_sequence"), size=22).next_to(b2, LEFT, buff=0.3)
        with self.say("18.114") as (tr, t):
            self.cue(tr, t, {"en": "at one hundred passages", "uz": "bir yuzta parcha bilan"})
            self.play(FadeIn(b1), FadeIn(n1), FadeIn(l1), run_time=0.8)
            self.cue(tr, t, {"en": "against forty-four point five", "uz": "qirq toʻrt butun oʻndan besh foizga"})
            self.play(FadeIn(b2), FadeIn(n2), FadeIn(l2), run_time=0.8)
        self.clear_all()

        # 18.115: the caveat: not available behind a hosted chat API
        api = node(label("m7l5_hosted_api"), color=GREY_B, width=3.6, height=1.0, size=26).move_to(LEFT * 3.0 + UP * 0.4)
        lock = cross(0.25).next_to(api, RIGHT, buff=0.3)
        encdec = VGroup(chip(label("encoder"), color=GOOD, size=26), chip(label("decoder"), color=GOOD, size=26)).arrange(RIGHT, buff=0.4).move_to(RIGHT * 3.4 + UP * 0.4)
        with self.say("18.115") as (tr, t):
            self.cue(tr, t, {"en": "an encoder-decoder we can modify", "uz": "oʻzgartira oladigan enkoder-dekoder"})
            self.play(FadeIn(encdec), run_time=0.6)
            self.cue(tr, t, {"en": "unavailable behind a hosted chat API", "uz": "tashqi xizmat sifatida ishlaydigan chat modelida"})
            self.play(FadeIn(api), FadeIn(lock), run_time=0.7)
        self.clear_all()

        # 18.116-18.117: pause: three failures, three repairs
        fails = [label("m7l5_f_vocab"), label("m7l5_f_split"), label("m7l5_f_none")]
        card = pause_card(fails)
        with self.say("18.116") as (tr, t):
            self.play(FadeIn(card), run_time=0.6)
        self.hands_on()
        self.clear_all()
        rows = VGroup(*[VGroup(txt(f, size=24), Arrow(LEFT * 0.3, RIGHT * 0.3, color=GREY_B), chip(label(k), color=c, size=24)).arrange(RIGHT, buff=0.4) for f, k, c in zip(fails, ("m7l5_hyde", "m7l5_multi_hop", "m7l5_self_rag"), (SOFT, GOOD, HILITE))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.3)
        fit(rows, 12.4)
        with self.say("18.117") as (tr, t):
            self.cue(tr, t, {"en": "repaired by HyDE", "uz": "Boshqacha soʻzlarni HyDE tuzatadi"})
            self.play(FadeIn(rows[0]), run_time=0.7)
            self.cue(tr, t, {"en": "repaired by multi-hop retrieval", "uz": "koʻp qadamli qidirib topish tuzatadi"})
            self.play(FadeIn(rows[1]), run_time=0.7)
            self.cue(tr, t, {"en": "repaired by Self-RAG", "uz": "Self-RAG tuzatadi"})
            self.play(FadeIn(rows[2]), run_time=0.7)
        self.clear_all()


SCENES = ["S18SelfFid"]
