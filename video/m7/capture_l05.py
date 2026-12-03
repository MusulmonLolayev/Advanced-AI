"""Module 7, Lecture 5 (Retrieval-Augmented Generation: architecture end to end): every number the video says or shows.

Sources, by kind:
  - the slides (agents/lectures/lecture05_rag_pipeline.tex, lecture05_retrieval_quality.tex): the funnel (7,368 -> 50 -> 5),
    the reciprocal-rank-fusion example (the ranks in two lists, k = 60), k around 5 against k = 50, Fusion-in-Decoder's figures.
    A slide input is stored here as a raw input and m7/test_l05.py checks it against the slide's own text, then recomputes every
    derived value (the scores, the ratios);
  - the class agent's two corpora, by language (the instructor's rule: the English video runs on UK law, the Uzbek one on the
    Labor Code): N["uz"] from agents/class_agent/corpus.py (581 articles), N["uk"] from corpus_uk.py (118 provisions of the
    Working Time Regulations 1998 and the National Minimum Wage Act 1998). Each holds the layout of the under-18 answer, the
    article that answers (Art. 415 / WTR 5A) cut four ways, the references one provision makes to another, how many
    paragraphs the corpus has, the naive keyword search's ranks;
  - the class agent's recorded runs (traces/q2_under18.json, traces/uk/q2_under18.json): the search the agent made, the
    articles it fetched and cited (recall@k is computed from that recorded search, with the articles the answer cites as the
    gold set);
  - Lecture 3's tested numbers (m7/capture_l03.py): 11 and 62 turns, 5.6 times;
  - cited figures (course-map.md: 7,368 articles, ~971k words; the papers' years) are raw inputs with their source.
  NOT here, because no script or recording produces them: a chunk index of the corpus under each strategy and its recall@k
  (the class agent's steps 5-7 are not built), a cross-encoder's scores, a dense or BM25 ranking, a HyDE passage, a
  two-hop run driven by a cross-reference, a Self-RAG trace. Those beats carry the grey "recording needed" note (R1 ... R5).

    uv run python m7/capture_l05.py        (from video/) -> m7/raw/l05_numbers.json
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agents" / "class_agent"))
import capture_l03 as L3                                    # noqa: E402
import corpus                                               # noqa: E402  the class agent's Labor Code
import corpus_uk as uk                                      # noqa: E402  and its two UK laws (the English video)

TRACES = ROOT / "agents" / "class_agent" / "traces"

# --- slide inputs ---------------------------------------------------------------------------------------------------------
PROJECT_ARTICLES = 7_368                                    # course-map.md: 7,368 articles ("chunks" on the funnel slide)
PROJECT_WORDS = 971_000                                     # course-map.md: "~971k words"
FIRST_STAGE, RERANKED = 50, 5                               # the funnel: top 50, then top 5
K_SMALL, K_LARGE = 5, 50                                    # "with k around 5 this is small; at k = 50 it is not"
RRF_K = 60                                                  # Cormack, Clarke & Buettcher (2009)
LIST_A = {"first_only": 1, "decoy": 2, "answer": 3, "other": 4}   # slide "Worked Example: Fusing Two Rankings": rank in List A ...
LIST_B = {"answer": 1, "other": 2, "decoy": 3}                    # ... and in List B (the first-only article is not in B)
FID_PASSAGES, FID_EM, RAG_SEQ_EM = 100, 51.4, 44.5          # slide "Fusion-in-Decoder": Natural Questions exact match, per cent
FID_SOURCE = {"izacard_grave_2021_table_1": {"fid_large_nq": 51.4, "rag_nq": 44.5},     # https://arxiv.org/html/2007.01282v2 (checked 2026-11-12)
              "lewis_2020_table_1": {"rag_sequence_nq": 44.5}}                          # https://arxiv.org/html/2005.11401v4
YEARS = {"lewis": 2020, "nogueira": 2019, "cormack": 2009, "gao": 2022, "asai": 2023, "izacard": 2021, "liu": 2023}
SPRINT = 2
FIXED_N = 150                                               # fixed-size: cut every 150 characters
OVERLAP = 50                                                # the overlapping window of the slide: 50 characters shared
SIZES = list(range(100, 201, 10))                           # the sizes tried in the overlap comparison

# --- the two laws ---------------------------------------------------------------------------------------------------------
# Everything that differs between the Labor Code and the UK laws. The slide's example is the Labor Code (Art. 182 / 183 / 415);
# its UK counterpart is the same question asked of WTR 4 (the general limit, the decoy), WTR 5A (the young workers' limit)
# and WTR 2 (the definition of a young worker).
SPEC = {
    "uz": dict(
        corpus=corpus, trace_dir="", answer="415", decoy="183", general="182",
        table=[("182", ["qirq soat"]), ("183", ["415-moddasi"]), ("185", ["sakkiz soat"]), ("415", ["oʻttiz olti soat", "yigirma toʻrt soat"])],
        age="oʻn oltidan oʻn sakkiz yoshgacha", hours="oʻttiz olti soat",
        rrf_ids={"first_only": "258", "decoy": "183", "answer": "415", "other": "182"},
        recall_ks=(3, 5), naive_query="oʻn sakkiz yoshgacha xodimlar qisqartirilgan ish vaqti",
        cite=r"Art\. (\d+)", ref=r"(\d+)-modda", split=lambda body: body.split("\n"),
        fields=["article_id", "article_display", "title", "section", "chapter", "text"], where="chapter",
    ),
    "uk": dict(
        corpus=uk, trace_dir="uk/", answer="WTR 5A", decoy="WTR 4", general="WTR 2",
        table=[("WTR 4", ["48 hours"]), ("WTR 2", ["attained the age of 15 but not the age of 18"]),
               ("WTR 6A", ["restricted period"]), ("WTR 5A", ["eight hours a day", "40 hours a week"])],
        age="A young worker’s working time shall not exceed", hours="40 hours a week",
        rrf_ids={"first_only": "WTR 6A", "decoy": "WTR 4", "answer": "WTR 5A", "other": "WTR 2"},
        recall_ks=(1, 5), naive_query="young worker working time hours",
        cite=r"\[(WTR \d+[A-Z]?|NMWA \d+[A-Z]?)", ref=r"(?:regulation|section) (\d+[A-Z]*)",
        split=lambda body: re.split(r"\n(?=\(\d+[A-Z]?\) )", body),
        fields=["article_id", "article_display", "title", "part", "text"], where="part",
    ),
}
STATUTE_QUERY = "how many hours may a 17-year-old work"       # the slide's query (UK: the statute's own words are compared)


def fixed_chunks(doc, n, overlap=0):
    step = n - overlap
    return [doc[i:i + n] for i in range(0, len(doc), step) if i == 0 or i + overlap < len(doc)]


def trace(name):
    return json.loads((TRACES / f"{name}.json").read_text())


def references(spec, text):
    """The provisions a text cites by number, in the order it cites them ('415-moddasi' -> 415; 'regulation 23(b)' -> 23)."""
    out = []
    for n in re.findall(spec["ref"], text):
        if n not in out:
            out.append(n)
    return out


def rrf(ranks, k=RRF_K):
    return sum(1 / (k + r) for r in ranks)


def cited(spec, text):
    found = {m.replace("Art. ", "") if False else m for m in re.findall(spec["cite"], text)}
    return sorted(found, key=lambda x: (int(re.search(r"\d+", x)[0]), x))


def compute_law(lang):
    sp = SPEC[lang]
    A = sp["corpus"].ARTICLES
    AGE, HOURS = sp["age"], sp["hours"]

    def answers(chunk):
        """A chunk answers 'how many hours may a 17-year-old work?' alone when it holds both halves of the clause."""
        return AGE in chunk and HOURS in chunk

    def chunk_row(chunks):
        return [{"chars": len(c), "age": AGE in c, "hours": HOURS in c, "answers": answers(c)} for c in chunks]

    c = {"articles": len(A)}
    table = []
    for i, marks in sp["table"]:
        t = A[i]["text"]
        table.append({"id": i, "title": A[i]["title"], "marks": {m: m in t for m in marks}, "cites": references(sp, t)})
    c["table"] = table
    where = lambda i: A[i][sp["where"]].split(" ")[0].rstrip(".") if lang == "uz" else A[i]["part"].split(" ")[0] + " " + A[i]["part"].split(" ")[1]
    c["where_answer"], c["where_general"] = where(sp["answer"]), where(sp["general"])
    c["distance"] = int(A[sp["answer"]]["seq"]) - int(A[sp["general"]]["seq"])
    # the recorded run of the under-18 question: its first search, the fetches, the citations
    q2 = trace(sp["trace_dir"] + "q2_under18")
    ranked = re.findall(r"^(?:Art\. )?(.+?): ", q2["trace"][0]["observation"], re.M)
    gold = cited(sp, q2["answer"])
    c["steps"] = len(q2["trace"])
    c["search_query"] = re.search(r"search\[(.*)\]", q2["trace"][0]["model"])[1]
    c["search_ranked"], c["gold"] = ranked, gold
    c["rank_answer"] = ranked.index(sp["answer"]) + 1
    c["recall"] = {str(k): round(len([g for g in gold if g in ranked[:k]]) / len(gold), 2) for k in sp["recall_ks"]}
    c["recall_fraction"] = {str(k): [len([g for g in gold if g in ranked[:k]]), len(gold)] for k in sp["recall_ks"]}
    c["lost_at_small"] = [g for g in gold if g not in ranked[:sp["recall_ks"][0]]]
    c["recall_ks"] = list(sp["recall_ks"])
    c["fetched"] = [m[1] for s in q2["trace"] if (m := re.search(r"fetch(?:_article)?\[(.+?)\]", s["model"]))]
    c["notools_cited"] = cited(sp, trace(sp["trace_dir"] + "q2_under18_notools")["answer"])
    # the naive keyword search: where the decoy lands
    hits = sp["corpus"].search(sp["naive_query"], k=8)
    c["naive_query"] = sp["naive_query"]
    c["naive"] = [{"id": a, "score": s} for a, _, s in hits]
    ids = [h["id"] for h in c["naive"]]
    c["naive_rank_decoy"], c["naive_rank_answer"] = ids.index(sp["decoy"]) + 1, ids.index(sp["answer"]) + 1
    c["naive_score_decoy"] = next(h["score"] for h in c["naive"] if h["id"] == sp["decoy"])
    c["naive_score_answer"] = next(h["score"] for h in c["naive"] if h["id"] == sp["answer"])
    # the answering article cut four ways
    doc = sp["corpus"].fetch_article(sp["answer"])
    heading, body = doc.split("\n", 1)
    paras = sp["split"](body)
    c["doc_chars"], c["heading_chars"] = len(doc), len(heading)
    c["fixed_n"] = FIXED_N
    c["fixed"] = chunk_row(fixed_chunks(doc, FIXED_N))
    c["fixed_starts"] = list(range(0, len(doc), FIXED_N))
    sentence = [heading] + paras
    c["sentence"] = chunk_row(sentence)
    c["sentence_ends"] = [len(heading)] + [len(heading) + 1 + len("\n".join(paras[:i + 1])) for i in range(len(paras))]
    c["semantic"] = chunk_row([heading + "\n" + paras[0]] + paras[1:])          # the heading absorbed by the clause it introduces (by hand)
    c["hier"] = chunk_row([heading + "\n" + p for p in paras])                  # children: the heading prepended to each paragraph
    c["parent"] = chunk_row([doc])[0]
    c["overlap"] = OVERLAP
    c["overlap_chunk"] = chunk_row(fixed_chunks(doc, FIXED_N, OVERLAP))
    c["sizes"] = SIZES
    c["sizes_ok"] = [n for n in SIZES if any(answers(x) for x in fixed_chunks(doc, n))]
    c["sizes_ok_overlap"] = [n for n in SIZES if any(answers(x) for x in fixed_chunks(doc, n, OVERLAP))]
    c["paragraphs_answer"] = len(paras)
    # the corpus's structure: fields, paragraphs, references
    c["fields"] = sp["fields"]
    c["paragraphs"] = sum(len([p for p in sp["split"](a["text"]) if p.strip()]) for a in A.values())
    refs = {k: references(sp, a["text"]) for k, a in A.items()}
    c["citing_articles"] = sum(1 for v in refs.values() if v)
    c["references"] = sum(len(v) for v in refs.values())
    c["refs_decoy"] = refs[sp["decoy"]]
    c["refs_answer"] = refs[sp["answer"]]
    # reciprocal rank fusion, with this law's provisions in the slide's roles
    ranks = {role: [r[role] for r in (LIST_A, LIST_B) if role in r] for role in LIST_A}
    c["rrf_ids"] = sp["rrf_ids"]
    c["rrf_ranks"] = {role: {"a": LIST_A.get(role), "b": LIST_B.get(role)} for role in LIST_A}
    c["rrf_score"] = {role: round(rrf(ranks[role]), 4) for role in LIST_A}
    c["rrf_order"] = sorted(LIST_A, key=lambda r: -rrf(ranks[r]))
    c["one_first_vs_two_middling"] = round(rrf([1]) / rrf(ranks["decoy"]), 2)
    # the query and the statute: the stems they share (the register gap HyDE closes)
    first_para = paras[0]
    c["statute_shared_stems"] = sorted(sp["corpus"].stems(STATUTE_QUERY if lang == "uk" else "oʻn yetti yoshli xodim") & sp["corpus"].stems(first_para))
    return c


def compute():
    c = {"project_articles": PROJECT_ARTICLES, "project_words": PROJECT_WORDS}
    c["uz"], c["uk"] = compute_law("uz"), compute_law("uk")
    # the funnel
    c["first_stage"], c["reranked"] = FIRST_STAGE, RERANKED
    c["pass_ratio"] = round(PROJECT_ARTICLES / FIRST_STAGE, 1)
    c["k_small"], c["k_large"] = K_SMALL, K_LARGE
    # reciprocal rank fusion (the arithmetic does not depend on the law)
    c["rrf_k"] = RRF_K
    c["first_in_both"] = round(rrf([1, 1]), 4)
    c["first_alone"], c["third_alone"] = round(rrf([1]), 4), round(rrf([3]), 4)
    c["fid"] = {"passages": FID_PASSAGES, "em": FID_EM, "rag_seq_em": RAG_SEQ_EM, "source": FID_SOURCE}
    c["years"], c["sprint"] = YEARS, SPRINT
    l3 = L3.compute()                                       # Lecture 3's numbers, reused
    c["turns_uncapped"], c["turns_capped"], c["gain"] = l3["fits_uncapped"], l3["fits_capped"], l3["gain"]
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l05_numbers.json"
    out.write_text(json.dumps(compute(), indent=1, ensure_ascii=False))
    print(out.read_text())
