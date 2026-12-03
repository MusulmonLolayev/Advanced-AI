"""Module 7, Lecture 3 (Memory: in-context memory and external memory): every number the video says or shows.

Sources, by kind:
  - the slides (agents/lectures/lecture03_incontext_memory.tex, lecture03_external_memory.tex): the window size, the step
    sizes, the cache-tax example, the schematic position curves. A slide input is stored here as a raw input and
    m7/test_l03.py checks it against the slide's own text, then recomputes every derived value (turns that fit,
    fractions of the window, prices, ratios);
  - Lecture 1's tested numbers (m7/raw/l01_numbers.json, capture_l01.py): the 1,200-token fixed part, the 500-token step,
    the bill of 10 and 20 turns, the prices;
  - the class agent's corpus and recorded runs (agents/class_agent/, traces/q1_week.json, q2_under18*.json): 581 articles,
    Article 182's forty hours, which article each run cited (facts agents/class_agent/test_class_agent.py checks);
  - cited figures (course-map.md: the course project's 7,368 articles, ~971k words; the papers' years) are raw inputs
    with their source, checked against the slide / course-map.md, not against the papers.
  NOT here, because no script or recording produces them: a measured prompt size per turn of a real class-agent run,
  a checkpoint summary the class agent wrote, an episodic write / recall of the class agent (the memory step is not built).

    uv run python m7/capture_l03.py        (from video/) -> m7/raw/l03_numbers.json
"""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agents" / "class_agent"))
import capture_l01 as L1                                    # noqa: E402
import corpus                                               # noqa: E402  the class agent's Labor Code
import corpus_uk                                            # noqa: E402  the English video's law: two UK laws on work

TRACES = ROOT / "agents" / "class_agent" / "traces"
TRACES_UK = TRACES / "uk"                                   # the same questions, asked of the UK laws

# --- slide inputs (slide "Worked Example: Where the Session Runs Out", "What Actually Sits in the Window") ------------------
WINDOW = 32_000                                             # tokens
S = L1.S                                                    # the fixed prefix, 1,200 (Lecture 1)
A_UNCAPPED = 3_000                                          # five full articles per observation
A_CAPPED = L1.A                                             # article number and the matching sentence: 500 (Lecture 1's step)
A_PAUSE = 1_000                                             # the pause question: a cap of a thousand tokens
BAR_TURNS = (1, 5, 11)                                      # the three bars of the occupancy picture
ARTICLES_PER_OBSERVATION = 5

# --- slide "The Cache Tax of Every Rewrite" -----------------------------------------------------------------------------
HISTORY, SUMMARY = 4_500, 600                               # tokens of history compressed into a summary
TURN = 11                                                   # the turn the example prices

# --- slide "Why Does Position in the Context Matter?": the schematic curve acc(u) = base - depth sin(pi u) ------------------
# (passages, base, depth) exactly as agents/scripts/generate_memory_graphics.py draws them; schematic, not Liu et al.'s data
CURVES = [(10, 0.76, 0.18), (20, 0.70, 0.30)]
OLDER_OBSERVATIONS = 6                                      # slide "ordering is free": not buried under six older observations

# --- cited figures (raw inputs with their source) -------------------------------------------------------------------------
PROJECT_ARTICLES = 7_368                                    # course-map.md: javohirmat/uzbek-legal-corpus, 7,368 articles
PROJECT_WORDS = 971_000                                     # course-map.md: "~971k words"; the slide says "roughly a million words"
LIU_YEAR, PACKER_YEAR = 2023, 2023                          # the slides' reference list
SPRINT = 3                                                  # the capstone sprint this lecture belongs to
KV_PAIRS = [("preferred_language", "uz"), ("jurisdiction", "UZ")]   # slide "Three Stores Outside the Window"
KV_PAIRS_UK = [("preferred_language", "en"), ("jurisdiction", "GB")]   # the English video's version of the slide's example (GB: SOURCE_UK.md, "in force in Great Britain")
SUB_QUESTIONS = ["working week", "overtime", "night work", "rest days"]   # slide "Worked Example: Summarising at a Checkpoint"


def sent(t, a):
    """Tokens turn t sends: the fixed prefix plus the t - 1 steps so far."""
    return S + (t - 1) * a


def turns_that_fit(a, window=WINDOW):
    """The last turn t with S + (t - 1) a <= window."""
    return (window - S) // a + 1


def u_shape(n, base, depth):
    """acc at each of n positions, and the relative position u = (pos - 1) / (n - 1)."""
    us = [i / (n - 1) for i in range(n)]
    return us, [base - depth * math.sin(math.pi * u) for u in us]


def trace(name):
    return json.loads((TRACES / f"{name}.json").read_text())


def cited(text):
    return sorted(set(re.findall(r"Art\. (\d+)", text)), key=int)


def trace_uk(name):
    return json.loads((TRACES_UK / f"{name}.json").read_text())


UK_REF = r"\[((?:WTR|NMWA) \d+[A-Z]?)(?:\(\w+\))*\]"        # a citation mark as the UK runs write it: [WTR 4(1)] -> WTR 4


def cited_uk(text):
    """The provisions a UK answer cites, once each, in the corpus's order: [WTR 4(1)][WTR 4(2)] -> WTR 4."""
    return sorted(set(re.findall(UK_REF, text)), key=list(corpus_uk.ARTICLES).index)


def compute_uk():
    """What the English video shows of the class agent, from the UK recordings and corpus (the Labor Code values stay in compute())."""
    u = {}
    u["articles"] = len(corpus_uk.ARTICLES)
    u["law_titles"] = list(dict.fromkeys(a["code_title"] for a in corpus_uk.ARTICLES.values()))
    q1 = trace_uk("q1_week")
    u["q1_steps"] = len(q1["trace"])
    u["q1_blank_turns"] = sum(1 for s in q1["trace"] if not s["model"].strip())
    u["q1_cited"] = cited_uk(q1["answer"])
    u["q1_fetched"] = [m[1] for s in q1["trace"] if (m := re.search(r"fetch\[(.+)\]\s*$", s["model"]))]
    u["q1_hours"] = re.findall(r"(\d+) hours", q1["answer"])
    u["wtr4_48"] = "an average of 48 hours for each seven days" in corpus_uk.fetch_article("WTR 4")
    no_tools, with_tools = trace_uk("q2_under18_notools")["answer"], trace_uk("q2_under18")["answer"]
    u["q2_cited_no_tools"], u["q2_cited_with_tools"] = cited_uk(no_tools), cited_uk(with_tools)
    u["q2_no_tools_marks_wtr5"] = "[WTR 5(1)]" in no_tools
    u["wtr5_1_repealed"] = bool(re.match(r"\(1\) (\. ){5,}", corpus_uk.ARTICLES["WTR 5"]["text"]))     # only dots are left
    u["entry"] = {"cited": u["q1_cited"], "answered": bool(q1["answer"].strip())}
    u["kv"] = [list(p) for p in KV_PAIRS_UK]
    return u


def compute():
    c = {}
    l1 = L1.compute()
    # Lecture 1's numbers, reused as they are
    c["fixed_part"], c["step"] = l1["turn_1"], L1.A
    c["billed_10"], c["billed_20"], c["ratio_20_10"] = l1["billed_10"], l1["billed_20"], l1["ratio_20_10"]
    c["cents_new"], c["cents_cached"], c["price_ratio"] = l1["cents_per_million"], l1["cents_per_million_cached"], l1["cache_price_ratio"]
    # how full the window is (section 2) and where the session runs out (section 3)
    c["window"], c["a_uncapped"], c["a_capped"], c["a_pause"] = WINDOW, A_UNCAPPED, A_CAPPED, A_PAUSE
    c["articles_per_observation"] = ARTICLES_PER_OBSERVATION
    c["room"] = WINDOW - S                                                   # 30,800 tokens left after the fixed part
    c["bars"] = [{"turn": t, "sent": sent(t, A_UNCAPPED), "percent": round(100 * sent(t, A_UNCAPPED) / WINDOW, 2)} for t in BAR_TURNS]
    c["fits_uncapped"] = turns_that_fit(A_UNCAPPED)
    c["fits_capped"] = turns_that_fit(A_CAPPED)
    c["fits_pause"] = turns_that_fit(A_PAUSE)
    c["quot_uncapped"], c["quot_capped"], c["quot_pause"] = (round(c["room"] / a, 3) for a in (A_UNCAPPED, A_CAPPED, A_PAUSE))
    last = c["fits_uncapped"]
    c["last_sent_uncapped"], c["next_sent_uncapped"] = sent(last, A_UNCAPPED), sent(last + 1, A_UNCAPPED)
    c["gain"] = round(c["fits_capped"] / c["fits_uncapped"], 1)
    # the cache tax (section 7): turn 11, a = 500
    send = sent(TURN, A_CAPPED)
    cached = sent(TURN - 1, A_CAPPED)                                        # the previous turn's prompt, byte for byte
    price_in, price_cached = L1.PRICE_IN / 1e6, L1.PRICE_CACHED / 1e6
    c["turn"], c["turn_send"], c["turn_cached"], c["turn_new"] = TURN, send, cached, send - cached
    c["cost_normal"] = round(cached * price_cached + (send - cached) * price_in, 9)
    c["history"], c["summary"] = HISTORY, SUMMARY
    c["after_rewrite"] = S + SUMMARY                                         # the fixed part and the summary (the history after the rewrite)
    c["rewrite_cached"] = S                                                  # the fixed prefix is before the edit point: still cached
    c["rewrite_new"] = SUMMARY + (send - cached)                             # the summary and the turn's own new tokens: new
    c["rewrite_send"] = c["rewrite_cached"] + c["rewrite_new"]
    c["cost_rewrite"] = round(c["rewrite_cached"] * price_cached + c["rewrite_new"] * price_in, 9)
    c["micro_normal"], c["micro_rewrite"] = round(c["cost_normal"] * 1e6), round(c["cost_rewrite"] * 1e6)
    c["rewrite_ratio"] = round(c["cost_rewrite"] / c["cost_normal"], 1)
    c["kept_percent"] = round(100 * SUMMARY / HISTORY)
    c["history_at_turn_10"] = (10 - 1) * A_CAPPED                            # nine steps of 500: the 4,500 tokens of history
    c["cost_normal_6dp"], c["cost_rewrite_6dp"] = round(c["cost_normal"], 6), round(c["cost_rewrite"], 6)
    # the position curves: the schematic of section 4, drawn from the formula
    c["curves"] = []
    for n, base, depth in CURVES:
        us, acc = u_shape(n, base, depth)
        c["curves"].append({"passages": n, "base": base, "depth": depth, "u": [round(u, 4) for u in us],
                            "acc": [round(a, 4) for a in acc], "ends": round(acc[0], 2), "middle": round(min(acc), 2),
                            "drop": round(acc[0] - min(acc), 2)})
    c["older_observations"] = OLDER_OBSERVATIONS
    # the corpus and the class agent
    c["project_articles"], c["project_words"] = PROJECT_ARTICLES, PROJECT_WORDS
    c["articles"] = len(corpus.ARTICLES)
    q1 = trace("q1_week")
    c["q1_steps"] = len(q1["trace"])
    c["q1_cited"] = cited(q1["answer"])
    c["q1_fetched"] = [m[2] for s in q1["trace"] if (m := re.search(r"(\w+)\[(\d+)\]\s*$", s["model"].splitlines()[-1])) and m[1] == "fetch_article"]
    c["q1_hours"] = re.findall(r"(\d+) hours", q1["answer"])
    c["art_182_forty"] = "haftasiga qirq soatdan ortiq" in corpus.fetch_article("182")
    c["q2_cited_no_tools"] = cited(trace("q2_under18_notools")["answer"])
    c["q2_cited_with_tools"] = cited(trace("q2_under18")["answer"])
    # the episodic entry of the Monday session, made from the recorded run (the memory step that writes it is not built)
    c["entry"] = {"cited": c["q1_cited"], "answered": bool(q1["answer"].strip())}
    c["kv"] = [list(p) for p in KV_PAIRS]
    c["sub_questions"] = len(SUB_QUESTIONS)
    c["liu_year"], c["packer_year"], c["sprint"] = LIU_YEAR, PACKER_YEAR, SPRINT
    c["uk"] = compute_uk()                          # the English video's values for what differs by law (m7_lecture03_kit.py)
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l03_numbers.json"
    out.write_text(json.dumps(compute(), indent=1))
    print(out.read_text())
