"""Module 7, Lecture 4 (Multi-agent orchestration): every number the video says or shows.

Sources, by kind:
  - the slides (agents/lectures/lecture04_orchestration.tex, lecture04_frameworks_recovery.tex): the 12-step single agent against an
    orchestrator and three subagents of 4 steps, the 800-token summary, the 500-query evaluation, p = 0.95, the verifier's
    0.80 / 0.90 / 0.80. A slide input is stored here as a raw input and m7/test_l04.py checks it against the slide's own text,
    then recomputes every derived value (bills, cache split, costs, reliability) another way;
  - Lecture 1's tested numbers (m7/raw/l01_numbers.json, capture_l01.py): the 1,200-token fixed part, the 500-token step, the prices;
  - the class agent's corpus and its recorded single-agent run (agents/class_agent/, traces/q1_week.json): 581 articles, Article 182's
    forty hours, the five candidates of the first search, three steps;
  - cited figures (Dylan et al. 2026: 0.769, 0.754, p = 0.80, 1.8x calls; the papers' years; 25 agents) are raw inputs with their
    source, checked against the slide's text, not against the papers.
  NOT here, because no script or recording produces them: a measured token count of an orchestrated run, a retriever / drafter /
  verifier run of the class agent, the verifier with a search tool, a retry run (the verifier step is not built).

    uv run python m7/capture_l04.py        (from video/) -> m7/raw/l04_numbers.json
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agents" / "class_agent"))
import capture_l01 as L1                                    # noqa: E402
import corpus                                               # noqa: E402  the class agent's Labor Code (the Uzbek video)
import corpus_uk                                            # noqa: E402  the two UK laws (the English video)

TRACES = ROOT / "agents" / "class_agent" / "traces"

# --- slide inputs (slide "What Does a Subagent Cost?") -------------------------------------------------------------------
S, A = L1.S, L1.A                                           # fixed part 1,200 and a step of 500 (Lecture 1)
SINGLE_STEPS = 12                                           # the single agent
SUBAGENTS, SUB_STEPS = 3, 4                                 # three subagents of four steps each
ORCH_TURNS, ORCH_STEP = 4, 800                              # the orchestrator's four turns; a subagent's summary back is 800
EVAL_QUERIES = 500                                          # slide "Why Prefix Caching Inverts the Answer"
P_STEP = 0.95                                               # slide "More Agents Means More Steps"
# slide "When Is a Second Agent Worth It?"
P_DRAFT, P_CATCH, P_RETRY = 0.80, 0.90, 0.80
P_CATCH_PAUSE = 0.70                                        # the pause question: a verifier that catches 70 %; not on the slide
# cited (slide "More Agents Means More Steps"): Dylan et al. (2026), ALFWorld
DYLAN = {"year": 2026, "team": 0.769, "single": 0.754, "p": 0.80, "calls_ratio": 1.8}
PARK = {"year": 2023, "agents": 25}
WU_YEAR = 2023
RETRY_LIMIT = 2                                             # slide "Retry, Fallback, Escalate": retry, <= 2
QUESTIONS_BEFORE_ADDING = 3                                 # the three questions of the slide
SPRINT_VERIFIER, SPRINT_HARNESS = 3, 4                      # the capstone sprints the lecture points at
SNIPPETS = 40                                               # slide "Why Do We Need a Second Agent?": the forty retrieved snippets


def sent(t, a):
    """Tokens turn t sends: the fixed prefix plus the t - 1 steps so far."""
    return S + (t - 1) * a


def bill(n, a):
    """Input tokens of a trajectory of n turns: the sum of what every turn sends."""
    return sum(sent(t, a) for t in range(1, n + 1))


def fresh(n, a):
    """Tokens of a trajectory billed at the full rate: turn 1's prefix, then each turn's new step (the rest is the previous prompt)."""
    return S + (n - 1) * a


def cost(full, cached):
    return full * L1.PRICE_IN / 1e6 + cached * L1.PRICE_CACHED / 1e6


def trace(name, uk=False):
    return json.loads((TRACES / ("uk" if uk else "") / f"{name}.json").read_text())


def compute():
    c = {}
    l1 = L1.compute()
    c["fixed_part"], c["step"] = S, A
    c["cents_new"], c["cents_cached"], c["price_ratio"] = l1["cents_per_million"], l1["cents_per_million_cached"], l1["cache_price_ratio"]
    c["single_steps"], c["subagents"], c["sub_steps"] = SINGLE_STEPS, SUBAGENTS, SUB_STEPS
    c["orch_turns"], c["orch_step"] = ORCH_TURNS, ORCH_STEP
    # the single agent: n S + a n (n - 1) / 2 (Lecture 1's bill)
    c["single_fixed_total"] = SINGLE_STEPS * S
    c["single_triangle"] = A * SINGLE_STEPS * (SINGLE_STEPS - 1) // 2
    c["single_bill"] = bill(SINGLE_STEPS, A)
    # the split: three subagents (step 500) and an orchestrator of four turns (step 800)
    c["sub_fixed_total"] = SUB_STEPS * S
    c["sub_triangle"] = A * SUB_STEPS * (SUB_STEPS - 1) // 2
    c["sub_bill"] = bill(SUB_STEPS, A)
    c["subs_bill"] = SUBAGENTS * c["sub_bill"]
    c["orch_bill"] = bill(ORCH_TURNS, ORCH_STEP)
    c["split_bill"] = c["subs_bill"] + c["orch_bill"]
    c["saving_percent"] = round(100 * (1 - c["split_bill"] / c["single_bill"]))
    # the cache split: full-rate tokens and cache hits
    c["single_full"] = fresh(SINGLE_STEPS, A)
    c["single_cached"] = c["single_bill"] - c["single_full"]
    c["sub_full"] = fresh(SUB_STEPS, A)
    c["subs_full"] = SUBAGENTS * c["sub_full"]
    c["orch_full"] = fresh(ORCH_TURNS, ORCH_STEP)
    c["split_full"] = c["subs_full"] + c["orch_full"]
    c["split_cached"] = c["split_bill"] - c["split_full"]
    # costs
    c["single_cost"] = round(cost(c["single_full"], c["single_cached"]), 5)
    c["split_cost"] = round(cost(c["split_full"], c["split_cached"]), 5)
    c["single_cents"], c["split_cents"] = round(100 * cost(c["single_full"], c["single_cached"]), 2), round(100 * cost(c["split_full"], c["split_cached"]), 2)
    c["eval_queries"] = EVAL_QUERIES
    c["single_eval"] = round(EVAL_QUERIES * cost(c["single_full"], c["single_cached"]), 2)
    c["split_eval"] = round(EVAL_QUERIES * cost(c["split_full"], c["split_cached"]), 2)
    c["bill_ratio"] = round(cost(c["split_full"], c["split_cached"]) / cost(c["single_full"], c["single_cached"]), 1)
    # reliability: p^k
    c["p_step"] = P_STEP
    c["split_steps"] = SUBAGENTS * SUB_STEPS + ORCH_TURNS
    c["rel_single"], c["rel_split"] = round(P_STEP ** SINGLE_STEPS, 2), round(P_STEP ** c["split_steps"], 2)
    # the verifier's gain
    c["p_draft"], c["p_catch"], c["p_retry"] = P_DRAFT, P_CATCH, P_RETRY
    c["with_verifier"] = round(P_DRAFT + (1 - P_DRAFT) * P_CATCH * P_RETRY, 2)
    c["p_catch_pause"] = P_CATCH_PAUSE
    c["with_weaker_verifier_exact"] = round(P_DRAFT + (1 - P_DRAFT) * P_CATCH_PAUSE * P_RETRY, 3)
    c["with_weaker_verifier"] = round(P_DRAFT + (1 - P_DRAFT) * P_CATCH_PAUSE * P_RETRY, 2)
    c["dylan"], c["park"], c["wu_year"] = DYLAN, PARK, WU_YEAR
    c["retry_limit"], c["questions_before_adding"] = RETRY_LIMIT, QUESTIONS_BEFORE_ADDING
    c["sprint_verifier"], c["sprint_harness"], c["snippets"] = SPRINT_VERIFIER, SPRINT_HARNESS, SNIPPETS
    # the corpus and the recorded single-agent run (the split itself is not recorded)
    c["articles"] = len(corpus.ARTICLES)
    q1 = trace("q1_week")
    c["q1_steps"] = len(q1["trace"])
    first_obs = q1["trace"][0]["observation"].splitlines()
    c["q1_candidates"] = [m[1] for line in first_obs if (m := re.match(r"Art\. (\d+):", line))]
    c["q1_fetched"] = [m[2] for s in q1["trace"] if (m := re.search(r"(\w+)\[(\d+)\]\s*$", s["model"].splitlines()[-1])) and m[1] == "fetch_article"]
    c["q1_cited"] = sorted(set(re.findall(r"Art\. (\d+)", q1["answer"])), key=int)
    c["q1_hours"] = re.findall(r"(\d+) hours", q1["answer"])
    c["art_182_forty"] = "haftasiga qirq soatdan ortiq" in corpus.fetch_article("182")
    # the same facts on the UK laws (the English video, instructor 2026-10-17): traces/uk/q1_week.json, corpus_uk
    u = {}
    u["articles"] = len(corpus_uk.ARTICLES)
    t = trace("q1_week", uk=True)
    u["question"] = t["question"]
    u["q1_steps"] = len(t["trace"])
    u["q1_candidates"] = [m[1] for line in t["trace"][0]["observation"].splitlines() if (m := re.match(r"((?:WTR|NMWA) \d+[A-Z]?):", line))]
    u["q1_fetched"] = [m[1] for s in t["trace"] if (m := re.search(r"fetch\[((?:WTR|NMWA) \d+[A-Z]?)\]\s*$", (s["model"].splitlines() or [""])[-1]))]
    u["q1_empty_reply"] = [i + 1 for i, s in enumerate(t["trace"]) if (s["observation"] or "").startswith("I could not read an action")]
    u["q1_cited"] = sorted(set(re.findall(r"\[((?:WTR|NMWA) \d+[A-Z]?)\]", t["answer"])))
    u["wtr_4_average_48"] = "an average of 48 hours for each seven days" in corpus_uk.fetch_article("WTR 4")
    u["wtr_5a_40"] = "40 hours a week" in corpus_uk.fetch_article("WTR 5A")
    c["uk"] = u
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l04_numbers.json"
    out.write_text(json.dumps(compute(), indent=1))
    print(out.read_text())
