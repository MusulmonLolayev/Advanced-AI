"""Module 7, Lecture 2 (Calling tools): every number the video says or shows.

Sources, by kind:
  - the class agent's recorded runs (agents/class_agent/traces/) and its corpus: article counts, which articles a run
    listed / fetched / cited, which article numbers do not exist (facts agents/class_agent/test_class_agent.py checks);
  - Lecture 1's tested numbers (m7/raw/l01_numbers.json, capture_l01.py): the 1,200-token fixed part, the 5.5 cache
    ratio, 0.95^10 = 0.599;
  - the slides (agents/lectures/lecture02_function_calling.tex, lecture02_structured_outputs.tex): the search tool's
    schema shape, the masked-token illustration, and the figures cited from papers (APIBench's counts, Magesh et al.).
    A cited figure is stored as a raw input with its source; m7/test_l02.py checks it against the slide and for
    internal consistency (a sum), not against the paper.

    uv run python m7/capture_l02.py        (from video/) -> m7/raw/l02_numbers.json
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
import corpus                                               # noqa: E402  the class agent's Labor Code
import corpus_uk                                            # noqa: E402  the class agent's two UK laws (the English video)

TRACES = ROOT / "agents" / "class_agent" / "traces"
TRACES_UK = TRACES / "uk"

# --- the search tool as the model receives it (slide: "Worked Example: The Search Tool, Declared") ---------------
# The descriptions are words, so they are screen labels (narration/labels.yaml); the shape is data.
DOCS_SHOWN = ["constitution", "labor", "tax"]               # the slide lists three of the course project's 25 documents
SEARCH_TOOL = {
    "name": "search",
    "parameters": {
        "type": "object",
        "properties": {"query": {"type": "string"}, "code": {"type": "string", "enum": DOCS_SHOWN}},
        "required": ["query"],
    },
}
# Three calls the schema makes impossible (slide: "Now impossible …"; narration line 20), and one that is legal
CALLS = {
    "ok": {"query": "normal working time", "code": "labor"},
    "no_query": {"code": "labor"},
    "query_is_number": {"query": 5},
    "code_off_list": {"query": "normal working time", "code": "ferry"},
}

SPELLINGS = ["Labor Code", "Labour Code", "LC", "Mehnat kodeksi"]       # slide "Why an Enum Beats a Sentence"
KNOWN_SPELLING = "Labor Code"                                          # the one the lookup recognises (illustration)
SPELLINGS_EN = [s for s in SPELLINGS if s != "Mehnat kodeksi"]        # the English line names three (instructor, 2026-11-07)
ROUTES = ["prompt", "fine-tuned", "retriever"]                         # slide "How Does a Model Learn to Call Tools?"

# --- the English video runs on UK law (instructor, 2026-10-17): what differs from the Labor Code's values above ----------
# The schema's document list is the two laws' own codes (corpus_uk's `code` field); the query is the UK run's first search.
DOCS_SHOWN_UK = list(dict.fromkeys(a["code"] for a in corpus_uk.ARTICLES.values()))            # ["WTR", "NMWA"]
CALLS_UK = {
    "ok": {"query": "maximum weekly working time", "code": "WTR"},
    "no_query": {"code": "WTR"},
    "query_is_number": {"query": 5},
    "code_off_list": {"query": "maximum weekly working time", "code": "ferry"},
}
SPELLINGS_UK = ["Working Time Regulations", "Working Time Regs", "WTR"]    # one document, three ways (the lookup knows the last)
KNOWN_SPELLING_UK = "WTR"
MISSING_UK = "WTR 99"                                                      # no such provision (Lecture 1's FACT["no_such"])
PREFIX_UK = '{"regulation": "11'                                           # the toy field holds only the regulation number
WALKED_UK = '"11"'                                                         # WTR 11, Weekly rest period, is a real provision

# --- constrained decoding: the slide's one-token illustration (not a measurement) ------------------------------------
PREFIX = '{"article_id": "18'
CANDIDATES = [("2", -0.4), ('"', -1.9), (" the", -3.1), ("}", -4.0), (" Article", -4.6)]
CANDIDATES_UK = [(t, sc) if t != " Article" else (" Regulation", sc) for t, sc in CANDIDATES]   # same scores; prose word of the UK laws
LEGAL_NEXT = re.compile(r'[0-9"]')                          # inside a digit string: another digit, or the closing quote

# --- the automaton for an article identifier (slide "Regular Expressions, Automata, and an Index"): at least one digit, then
# the closing quote. Transitions over the classes "digit" and the quote; q3 accepts. Part 1, sections 13-14.
DIGITS = "0123456789"
DFA = {"q0": {'"': "q1"}, "q1": {"digit": "q2"}, "q2": {"digit": "q2", '"': "q3"}, "q3": {}}
DFA_START, DFA_ACCEPT = "q0", "q3"
TOY_VOCAB = ['"', "2", "18", "}", " the", " Article"]                  # a six-token vocabulary for the index table
WALKED = '"182"'                                                        # the identifier the machine walks (line 96)
TOY_VOCAB_UK = ['"', "2", "11", "}", " the", " Regulation"]
NEST = '{"a": {"b": [1, 2]}}'                                           # slide "Grammars, Because JSON Is Not Regular"
CLOSER = {"}": "{", "]": "["}


def char_class(ch):
    return "digit" if ch in DIGITS else ch


def dfa_step(state, ch):
    return DFA[state].get(char_class(ch)) if state else None


def dfa_run(text, state=DFA_START):
    """The state after text, or None when the machine dies on it."""
    for ch in text:
        state = dfa_step(state, ch)
        if state is None:
            return None
    return state


def token_legal(state, token):
    return dfa_run(token, state) is not None


def pushdown(text):
    """The stack of still-open brackets after each character, and the (open, close) index pairs."""
    stack, stacks, pairs = [], [], []
    for i, ch in enumerate(text):
        if ch in "{[":
            stack.append((ch, i))
        elif ch in CLOSER:
            op, j = stack.pop()
            assert op == CLOSER[ch]
            pairs.append((j, i))
        stacks.append("".join(b for b, _ in stack))
    assert not stack
    return stacks, [list(p) for p in sorted(pairs)]


# --- figures cited from papers (raw inputs, with the source) ---------------------------------------------------------
APIBENCH = {"torchhub": 94, "tensorhub": 626, "huggingface": 925, "source": "Patil et al., 2023 (Gorilla), arXiv 2305.15334 Fig. 2 and Sec. 3 (1,645 API calls; the paper also says 696 elsewhere, before filtering)"}
MAGESH = {"low_percent": 17, "high_percent": 33, "year": 2024, "source": "Magesh et al., 2024, arXiv 2305.15334 Fig. 2 and Sec. 3 (1,645 API calls; the paper also says 696 elsewhere, before filtering)"}
WILLARD_YEAR = 2023                                         # Willard & Louf, "Efficient Guided Generation" (slide, narration 94)
Q_FORMAT, K_STEPS = 0.98, 10                                # slide "Why Isn't Reply in JSON Enough": q^10
SCHEMA_TOKENS = 400                                         # slide: a 400-token schema block over 10 steps
VOCAB_OVER = 100_000                                        # slide: vocabularies run past 100,000 tokens
PROJECT_DOCUMENTS, PROJECT_ARTICLE_IDS = 25, 7368           # slide / course-map.md: the course project's corpus


def trace(name, uk=False):
    return json.loads(((TRACES_UK if uk else TRACES) / f"{name}.json").read_text())


def cited_uk(text):
    """The provisions a UK answer cites, [WTR 4(1)] -> WTR 4, once each, in the corpus's order."""
    ids = {re.sub(r"\(.*", "", m) for m in re.findall(r"\[((?:WTR|NMWA) [0-9A-Z()]+)\]", text)}
    return sorted(ids, key=lambda i: corpus_uk.ORDER[i])


def cited(text):
    return sorted(set(re.findall(r"Art\. (\d+)", text)), key=int)


def check_call(schema, args):
    """What is wrong with a call's arguments against the tool's parameters (JSON Schema's type / required / enum)."""
    props, problems = schema["parameters"]["properties"], []
    for name in schema["parameters"]["required"]:
        if name not in args:
            problems.append(f"{name} is required")
    for name, v in args.items():
        spec = props.get(name)
        if spec is None:
            problems.append(f"{name} is not an argument")
            continue
        if spec["type"] == "string" and not isinstance(v, str):
            problems.append(f"{name} must be a string")
        elif "enum" in spec and v not in spec["enum"]:
            problems.append(f"{name} must be one of the listed values")
    return problems


def compute_uk():
    """The values the English video reads instead (same key names as compute()'s): the UK corpus and the UK recorded runs
    (traces/uk/), asserted in test_l02.py (UKLaw)."""
    u = {}
    u["articles"] = len(corpus_uk.ARTICLES)
    u["missing_id"] = MISSING_UK
    u["art_1182_exists"] = u["art_999_exists"] = corpus_uk.fetch_article(MISSING_UK) is not None
    q1 = trace("q1_week", uk=True)
    u["week_hours"] = re.search(r"average of (\d+) hours", q1["answer"])[1]               # the weekly limit, in hours
    u["q1_first_query"] = re.search(r"search\[(.*)\]", q1["trace"][0]["model"])[1]
    q2 = trace("q2_under18", uk=True)
    u["q2_listed"] = re.findall(r"^((?:WTR|NMWA) \w+):", q2["trace"][0]["observation"], re.M)
    fetches = [(s["step"], m[1]) for s in q2["trace"] if (m := re.search(r"fetch\[(.*)\]\s*$", s["model"].splitlines()[-1]))]
    u["q2_fetched_all"] = [i for _, i in fetches]
    u["q2_fetched"] = [i for _, i in fetches[:2]]                      # steps two and three: the two that could go in one turn
    u["q2_fetch_steps"] = [k for k, _ in fetches[:2]]
    u["q2_cited_with_tools"] = cited_uk(q2["answer"])
    nt = trace("q2_under18_notools", uk=True)["answer"]
    u["q2_cited_no_tools"] = cited_uk(nt)
    u["q2_cites_no_tools"] = re.findall(r"\[((?:WTR|NMWA) [0-9A-Z()]+)\]", nt)       # with the paragraph, as written
    u["notools_hours"] = re.findall(r"\*\*(\d+) hours", nt)
    u["notools_claim"] = re.search(r"\*\*(written agreement to opt out)\*\*", nt)[1]
    u["notools_bad"], u["notools_bad_cite"] = "WTR 5", "WTR 5(1)"
    u["art_183_exists"] = corpus_uk.fetch_article(u["notools_bad"]) is not None
    u["q3_steps"] = len(trace("q3_min_wage", uk=True)["trace"])
    ids = list(corpus_uk.ARTICLES)
    u["enum_ids"] = {"count": len(ids), "first": ids[:3], "last": ids[-1]}
    u["spellings_en"], u["spellings_known"] = len(SPELLINGS_UK), SPELLINGS_UK.count(KNOWN_SPELLING_UK)
    u["dfa_walk"] = [DFA_START] + [dfa_run(WALKED_UK[:i]) for i in range(1, len(WALKED_UK) + 1)]
    u["dfa_accepts"] = {w: dfa_run(w) == DFA_ACCEPT for w in (WALKED_UK, '"', '""', '"1')}
    u["after_18"] = dfa_run(PREFIX_UK[PREFIX_UK.index('"11'):])
    u["regs_after_prefix"] = [i for i in ids if i.startswith("WTR 11")]    # the list's answer to the pause: no digit follows "11"
    u["candidate_scores"] = [[t, sc, sc if LEGAL_NEXT.fullmatch(t) else "-inf"] for t, sc in CANDIDATES_UK]
    u["survivors"] = [t for t, _ in CANDIDATES_UK if LEGAL_NEXT.fullmatch(t)]
    u["masked"] = [t for t, _ in CANDIDATES_UK if not LEGAL_NEXT.fullmatch(t)]
    u["toy_index"] = {q: [t for t in TOY_VOCAB_UK if token_legal(q, t)] for q in DFA}
    u["call_problems"] = {k: check_call({**SEARCH_TOOL, "parameters": {**SEARCH_TOOL["parameters"], "properties": {
        "query": {"type": "string"}, "code": {"type": "string", "enum": DOCS_SHOWN_UK}}}}, v) for k, v in CALLS_UK.items()}
    return u


def compute():
    c = {}
    l1 = L1.compute()
    # Lecture 1's tested numbers, reused as they are
    c["fixed_part"], c["cache_ratio"], c["p_good_k_long"] = l1["turn_1"], l1["cache_ratio"], l1["p_good_k_long"]
    c["p_good"], c["k_long"] = L1.P_GOOD, L1.K_LONG
    # the class agent's corpus
    c["articles"] = len(corpus.ARTICLES)
    c["art_1182_exists"] = corpus.fetch_article("1182") is not None
    c["art_999_exists"] = corpus.fetch_article("999") is not None
    # the under-18 run: what the first search listed, what was fetched, what was cited with and without tools
    q2 = trace("q2_under18")
    c["q2_listed"] = re.findall(r"^Art\. (\d+):", q2["trace"][0]["observation"], re.M)
    c["q2_fetched"] = [int(m[2]) for s in q2["trace"] if (m := re.search(r"(\w+)\[(\d+)\]\s*$", s["model"].splitlines()[-1]))
                       and m[1] == "fetch_article"]
    c["q2_fetch_steps"] = [s["step"] for s in q2["trace"] if "fetch_article[" in s["model"]]
    c["q2_cited_with_tools"] = cited(q2["answer"])
    c["q2_cited_no_tools"] = cited(trace("q2_under18_notools")["answer"])
    c["q3_steps"] = len(trace("q3_min_wage")["trace"])
    # the search tool's schema and the calls it rules out
    c["required"] = SEARCH_TOOL["parameters"]["required"]
    c["optional"] = [k for k in SEARCH_TOOL["parameters"]["properties"] if k not in c["required"]]
    c["call_problems"] = {k: check_call(SEARCH_TOOL, v) for k, v in CALLS.items()}
    # counts of the slides' own lists (narration lines 32, 36, 25, 89, 49)
    c["routes"], c["spellings"], c["spellings_known"] = len(ROUTES), len(SPELLINGS), SPELLINGS.count(KNOWN_SPELLING)
    c["spellings_en"] = len(SPELLINGS_EN)
    c["parallel_calls"] = 3
    # constrained decoding: which of the five candidates survive the mask
    c["candidates"] = len(CANDIDATES)
    c["survivors"] = [t for t, _ in CANDIDATES if LEGAL_NEXT.fullmatch(t)]
    c["masked"] = [t for t, _ in CANDIDATES if not LEGAL_NEXT.fullmatch(t)]
    # Part 1: the masked candidates with their scores, the automaton and its index, the nesting, the citation checks
    c["candidate_scores"] = [[t, sc, sc if LEGAL_NEXT.fullmatch(t) else "-inf"] for t, sc in CANDIDATES]
    c["dfa_allowed"] = {q: sorted(DFA[q]) for q in DFA}
    c["dfa_walk"] = [DFA_START] + [dfa_run(WALKED[:i]) for i in range(1, len(WALKED) + 1)]
    c["dfa_accepts"] = {w: dfa_run(w) == DFA_ACCEPT for w in (WALKED, '"', '""', '"18')}
    c["toy_index"] = {q: [t for t in TOY_VOCAB if token_legal(q, t)] for q in DFA}
    c["masks"] = {q: [int(token_legal(q, t)) for t, _ in CANDIDATES] for q in ("q1", "q2")}   # the mask changes with the state
    c["after_18"] = dfa_run(PREFIX[PREFIX.index('"18'):])         # the state the model is in at the token step
    c["nest_stacks"], c["nest_pairs"] = pushdown(NEST)
    c["nest_depth"] = max(len(x) for x in c["nest_stacks"])
    c["art_183_exists"] = corpus.fetch_article("183") is not None
    answer = trace("q2_under18_notools")["answer"]
    c["notools_hours"] = re.findall(r"\*\*(\d+) hours per week\*\*", answer)
    c["notools_claim"] = re.sub(r"\*\*", "", answer.split("\n\n")[1]).strip()
    ids = sorted(corpus.ARTICLES, key=int)
    c["enum_ids"] = {"count": len(ids), "first": ids[:3], "last": ids[-1]}
    c["willard_year"], c["magesh_year"] = WILLARD_YEAR, MAGESH["year"]
    c["uk"] = compute_uk()
    # cited figures
    c["apibench_total"] = APIBENCH["torchhub"] + APIBENCH["tensorhub"] + APIBENCH["huggingface"]
    c["q_format_k"] = round(Q_FORMAT ** K_STEPS, 2)
    c["schema_billed"] = SCHEMA_TOKENS * K_STEPS
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l02_numbers.json"
    out.write_text(json.dumps(compute(), indent=1))
    print(out.read_text())
