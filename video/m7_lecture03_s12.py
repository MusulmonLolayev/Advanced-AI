"""Module 7, Lecture 3, section 12 (Part 1) — MemGPT: the model pages its own memory (Packer et al., 2023). Lines 12.79-12.85.
Numbers: none (the diagram is the slide's; the year is only spoken)."""
from m7_lecture03_kit import *


class S12MemGPT(Scene7):
    def construct(self):
        self.section_card(12)
        d = memgpt_diagram()
        title = txt(label("m7l3_memgpt"), size=32, weight=BOLD, color=HILITE).to_edge(UP, buff=SAFE + 0.3)
        # 12.79: who moves the items? the model itself
        with self.say("12.79") as (tr, t):
            self.play(FadeIn(title), run_time=0.5)
            self.cue(tr, t, {"uz": "Oyna bilan tashqi omborlar orasida elementlarni kim koʻchiradi", "en": "Who moves items between the window and the outside"})
            self.play(FadeIn(d.main), FadeIn(d.ext), FadeIn(d.names), run_time=1.0)
            self.cue(tr, t, {"uz": "modelning oʻzi", "en": "the model itself"})
            self.play(Indicate(d.boxes["m7l3_working"], color=HILITE, scale_factor=1.08), run_time=0.8)
        # 12.80: virtual memory: RAM and disk
        ram = txt(label("m7l3_ram"), size=24, color=RLBLUE).next_to(d.main, DOWN, buff=0.3)
        disk = txt(label("m7l3_disk"), size=24, color=GOOD).next_to(d.ext, DOWN, buff=0.3)
        with self.say("12.80") as (tr, t):
            self.cue(tr, t, {"uz": "operatsion tizimdagi virtual xotira", "en": "virtual memory in an operating system"})
            self.play(Indicate(VGroup(d.main, d.ext), color=HILITE, scale_factor=1.02), run_time=0.7)
            self.cue(tr, t, {"uz": "Asosiy kontekst operativ xotira", "en": "The main context is the RAM"})
            self.play(FadeIn(ram), run_time=0.5)
            self.cue(tr, t, {"uz": "tashqi kontekst esa disk", "en": "the external context is the disk"})
            self.play(FadeIn(disk), run_time=0.5)
        # 12.81: the five boxes, in the order the line names them
        with self.say("12.81") as (tr, t):
            self.cue(tr, t, {"uz": "tizim koʻrsatmalari", "en": "the system instructions"})
            self.play(Indicate(d.boxes["m7l3_sys"], color=HILITE, scale_factor=1.06), run_time=0.6)
            self.cue(tr, t, {"uz": "ishchi kontekst", "en": "a working context"})
            self.play(Indicate(d.boxes["m7l3_working"], color=HILITE, scale_factor=1.06), run_time=0.6)
            self.cue(tr, t, {"uz": "xabarlar qatori", "en": "a queue of messages"})
            self.play(Indicate(d.boxes["m7l3_queue"], color=HILITE, scale_factor=1.06), run_time=0.6)
            self.cue(tr, t, {"uz": "eslab olish xotirasi, yaʼni hodisalarning toʻliq jurnali", "en": "recall, the full event log"})
            self.play(Indicate(d.boxes["m7l3_recall"], color=HILITE, scale_factor=1.06), run_time=0.6)
            self.cue(tr, t, {"uz": "arxiv xotirasi, yaʼni yozib qoʻyilgan qaydlar", "en": "archival, the written notes"})
            self.play(Indicate(d.boxes["m7l3_archival"], color=HILITE, scale_factor=1.06), run_time=0.6)
        self.clear_all()

        # 12.82: who does the paging: the model, by ordinary tool calls
        d = memgpt_diagram()
        model = node(label("model"), color=THINK, width=2.2, height=0.8, size=24).move_to(DOWN * 2.7)
        call = mono(label("m7l3_scr_tool_call"), size=22, color=GOOD).next_to(model, RIGHT, buff=0.5)
        os_ = VGroup(chip(label("m7l3_operating_system"), color=GREY_D, size=22), cross(0.2)).arrange(RIGHT, buff=0.2).next_to(model, LEFT, buff=0.6)
        with self.say("12.82") as (tr, t):
            self.play(FadeIn(VGroup(d.main, d.ext, d.names)), FadeIn(model), run_time=0.8)
            self.cue(tr, t, {"uz": "Buni operatsion tizim emas", "en": "It is not the operating system"})
            self.play(FadeIn(os_), run_time=0.6)
            self.cue(tr, t, {"uz": "oddiy vosita chaqiruvlari", "en": "ordinary tool calls"})
            self.play(FadeIn(call), run_time=0.7)
        # 12.83: page out and page in
        with self.say("12.83") as (tr, t):
            self.cue(tr, t, {"uz": "model sahifani tashqariga chiqaradi", "en": "the model pages out"})
            self.play(GrowArrow(d.out_arrow[0]), FadeIn(d.out_arrow[1]), run_time=0.8)
            self.cue(tr, t, {"uz": "natija ichkariga yuklanadi", "en": "the result is paged in"})
            self.play(GrowArrow(d.in_arrow[0]), FadeIn(d.in_arrow[1]), run_time=0.8)
        # 12.84: the memory-pressure warning
        warn = chip(label("m7l3_memory_pressure"), color=RLRED, size=22).next_to(d.main, UP, buff=0.9).shift(UP * 0.0)
        with self.say("12.84") as (tr, t):
            self.cue(tr, t, {"uz": "xotira bosimi haqida ogohlantirish", "en": "A memory-pressure warning"})
            self.play(FadeIn(warn, shift=DOWN * 0.2), run_time=0.7)
            self.cue(tr, t, {"uz": "qarorni esa model qabul qiladi", "en": "the decision is the model's"})
            self.play(Indicate(model, color=THINK, scale_factor=1.1), run_time=0.7)
        self.clear_all()

        # 12.85: attractive and risky
        good = VGroup(tick(0.22), txt(label("m7l3_best_judge"), size=28, color=GOOD)).arrange(RIGHT, buff=0.3)
        bad = VGroup(cross(0.22), txt(label("m7l3_can_write_wrongly"), size=28, color=RLRED)).arrange(RIGHT, buff=0.3)
        pair = VGroup(good, bad).arrange(DOWN, aligned_edge=LEFT, buff=0.7).move_to(UP * 0.4)
        nxt = chip(label("m7l3_write_policy"), color=HILITE, size=30).move_to(DOWN * 1.8)
        with self.say("12.85") as (tr, t):
            self.cue(tr, t, {"uz": "Bu nega jozibali", "en": "Why is this attractive"})
            self.play(FadeIn(good), run_time=0.7)
            self.cue(tr, t, {"uz": "Bu nega xavfli", "en": "Why is it risky"})
            self.play(FadeIn(bad), run_time=0.7)
            self.cue(tr, t, {"uz": "yozish siyosati", "en": "the write policy"})
            self.play(FadeIn(nxt), run_time=0.6)
        self.clear_all()


SCENES = ["S12MemGPT"]
