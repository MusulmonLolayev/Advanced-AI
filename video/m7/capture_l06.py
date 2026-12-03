"""Module 7, Lecture 6 (Dense retrieval and embedding models): every number the video says or shows.

Sources, by kind:
  - the slides (agents/lectures/lecture06_bi_encoders.tex, lecture06_hybrid_retrieval.tex) and their figure script
    agents/scripts/generate_retrieval_graphics.py: the five-article sample corpus, the queries, BM25's k1 and b, the
    batch size, the capstone corpus size, the embedding dimension. A slide input is a raw input here; m7/test_l06.py checks
    it against the slide's own text / the figure script, then recomputes every derived value another way (BM25 scores,
    IDF, saturation, passes, index sizes);
  - the class agent's corpus and recorded run (agents/class_agent/, traces/q1_week.json): 581 articles, the keyword search
    of Lecture 1, Article 182's forty hours, the apostrophe fold in corpus.py, and how many articles contain the word
    oʻrtacha when the query is typed with an ASCII apostrophe (counted here on the real corpus);
  - cited figures (course-map.md: the capstone's 7,368 articles, ~971k words; the papers' years and Karpukhin et al.'s
    9-19 points) are raw inputs with their source, checked against the slide text, not against the papers.
  NOT here, because no script or recording produces them: BM25 or embeddings over the class agent's Labor Code, a recall
  table for any retriever, the time to encode a corpus on a laptop CPU, a hybrid run (the retrieval step is not built).

    uv run python m7/capture_l06.py        (from video/) -> m7/raw/l06_numbers.json
"""
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "agents" / "class_agent"))
import corpus                                               # noqa: E402  the class agent's Labor Code (the Uzbek video)
import corpus_uk                                            # noqa: E402  the two UK laws (the English video)

TRACES = ROOT / "agents" / "class_agent" / "traces"

# --- slide inputs (agents/scripts/generate_retrieval_graphics.py: the BM25 sample is five REAL Labor Code articles; the English video's is five real UK provisions)
K1, B = 1.2, 0.75
Q_PARAPHRASE = "how long is the standard workweek"            # the English video's paraphrase of the recorded UK query
STOPWORDS = {"the", "a", "an", "is", "are", "of", "to", "in", "for", "on", "by", "and", "or", "how", "long", "at", "not",
             "may", "be", "shall", "every", "both", "with", "per", "its"}
UK_IDS = ["WTR 4", "WTR 5A", "WTR 13", "WTR 19", "NMWA 9"]   # the English video's sample: five real provisions of the UK laws
UZ_IDS = ["182", "183", "77", "105", "109"]                 # the Uzbek video's sample: five real Labor Code articles (title and text, as the class agent indexes them)
UZ_Q_PARA = "haftalik chegara"                               # "weekly limit": the Uzbek paraphrase of the recorded query (no word of it is in the sample)
UK_Q_RANK = "maximum weekly working time"                   # the query of the recorded UK run traces/uk/q1_week.json (search[...])
SAT_PAUSE = 3                                               # the pause question: the third occurrence

# --- slides: the encoders and the training -----------------------------------------------------------------------------------
PROJECT_ARTICLES, PROJECT_WORDS = 7_368, 971_000            # course-map.md: the capstone corpus
MILLION = 1_000_000                                         # slide "The Cost of Each Design": "at a million articles"
BATCH, BATCH_PAUSE = 64, 128                                # slide "Why Does Contrastive Training Work?" / the pause question
DPR_POINTS = (9, 19)                                        # Karpukhin et al. (2020): points of top-20 accuracy over BM25
# --- slides: model families and late interaction -----------------------------------------------------------------------------
YEARS = {"karpukhin": 2020, "e5": 2022, "gte": 2023, "bge_m3": 2024, "mteb": 2022, "colbert": 2020, "colbertv2": 2022, "robertson": 2009}
MTEB_FAMILIES, SEQ_LIMIT, LANGUAGES_BGE = 8, 512, 100       # "eight task families", "512 tokens", "over a hundred languages"
DIM, DIM_PAUSE, BYTES = 1024, 2048, 2                       # d = 1024 in float16 (2 bytes); the pause question doubles d
TOKENS_PER_WORD = 1.4                                       # not on the slide: the ratio its "about 1.4 million" and "185x" imply
DIM_FACTOR = 4                                              # "four times the dimension costs four times the index memory"
MB, GB = 10 ** 6, 10 ** 9
SPRINT = 2                                                  # the capstone sprint this lecture belongs to
K_VALUES = (5, 50)
CANDIDATES = 50                                             # slide (Lecture 5): the cross-encoder only ever sees 50 candidates
K1_RANGE, REPEATS = (1.2, 2.0), 10                         # slide "BM25": k1 typically 1.2-2.0; "Why Does BM25 Damp ...": ten times                                          # slide (Lecture 5): recall@5 and recall@50


def tokenize(text):
    return re.findall(r"\w+", text.lower(), re.UNICODE)


def idf(n_docs, n_term):
    return math.log(1 + (n_docs - n_term + 0.5) / (n_term + 0.5))


def bm25(query, docs, k1=K1, b=B, stop=()):
    """{article: score}: sum over the query terms (stopwords dropped) of idf * f (k1 + 1) / (f + k1 (1 - b + b |D| / avgdl))."""
    toks = {a: tokenize(t) for a, t in docs.items()}
    avgdl = sum(len(t) for t in toks.values()) / len(toks)
    out = {}
    for a, t in toks.items():
        count = Counter(t)
        s = 0.0
        for q in [w for w in tokenize(query) if w not in stop]:
            n_q = sum(1 for d in toks.values() if q in d)
            if n_q and count[q]:
                s += idf(len(toks), n_q) * count[q] * (k1 + 1) / (count[q] + k1 * (1 - b + b * len(t) / avgdl))
        out[a] = s
    return out


def sample_block(docs, q_rank, q_kw, q_para=Q_PARAPHRASE):
    """Everything sections 2-5 show for one five-article sample and law: the ranking for q_rank, the IDF of each query
    term, the zero scores, the keyword query and the paraphrase (stopwords removed)."""
    toks = {a: tokenize(t) for a, t in docs.items()}
    out = {"ids": list(docs), "avgdl": round(sum(len(t) for t in toks.values()) / len(toks), 1)}
    sc = bm25(q_rank, docs)
    out["ranking"] = [[a, round(s, 2)] for a, s in sorted(sc.items(), key=lambda kv: -kv[1])]
    out["scores"] = {a: round(s, 2) for a, s in sc.items()}
    out["zero_ids"] = sorted(a for a, s in sc.items() if s == 0)
    out["terms"] = {}
    for w in dict.fromkeys(tokenize(q_rank)):
        n = sum(1 for t in toks.values() if w in t)
        if n:
            out["terms"][w] = {"n": n, "idf": round(idf(len(docs), n), 3)}
    kw = bm25(q_kw, docs, stop=STOPWORDS)
    out["kw_ranking"] = [[a, round(s, 2)] for a, s in sorted(kw.items(), key=lambda kv: -kv[1])]
    pa = bm25(q_para, docs, stop=STOPWORDS)
    out["q_rank"], out["q_kw"], out["q_para"] = q_rank, q_kw, q_para
    out["paraphrase_content"] = [w for w in tokenize(q_para) if w not in STOPWORDS]
    out["paraphrase_scores"] = {a: round(s, 2) for a, s in pa.items()}
    out["paraphrase_in_sample"] = {w: sum(1 for t in toks.values() if w in t) for w in out["paraphrase_content"]}
    out["lengths"] = {a: len(t) for a, t in toks.items()}
    return out


def trace(name):
    return json.loads((TRACES / f"{name}.json").read_text())


def cited(text):
    return sorted(set(re.findall(r"Art\. (\d+)", text)), key=int)


def compute():
    c = {}
    q1_first = json.loads((TRACES / "q1_week.json").read_text())["trace"][0]["model"]
    uz_q = re.search(r"search\[(.*)\]", q1_first).group(1)                    # the recorded first search of the Uzbek run
    uz_docs = {i: corpus.ARTICLES[i]["title"] + ". " + corpus.ARTICLES[i]["text"] for i in UZ_IDS}
    c["uz"] = sample_block(uz_docs, uz_q, uz_q, UZ_Q_PARA)
    uk_docs = {i: corpus_uk.ARTICLES[i]["title"] + ". " + corpus_uk.ARTICLES[i]["text"] for i in UK_IDS}
    c["uk"] = sample_block(uk_docs, UK_Q_RANK, UK_Q_RANK)
    for law, (target, second) in (("uz", ("182", "183")), ("uk", ("WTR 4", "WTR 5A"))):
        ln = c[law]["lengths"]
        c[law]["length_ratio"] = round(min(ln[target], ln[second]) / max(ln[target], ln[second]), 2)    # the shorter over the longer of the top two
    # section 4: saturation at k1 = 1.2 for a document of average length (the b term is 1): a formula, the same for both laws
    c["k1"], c["b"] = K1, B
    c["sat"] = {str(f): round(f * (K1 + 1) / (f + K1) / (K1 + 1), 4) for f in (1, 2, 3, 10)}
    c["sat_2dp"] = {k: math.floor(v * 100 + 0.5) / 100 for k, v in c["sat"].items()}   # as the slide prints them (round half up): 0.45, 0.63, 0.89
    c["sat_pause"] = round(SAT_PAUSE / (SAT_PAUSE + K1), 2)
    c["sat_pause_gain"] = round(SAT_PAUSE / (SAT_PAUSE + K1) - 2 / (2 + K1), 2)
    # section 6: the apostrophe. Uzbek video: the Labor Code and U+02BB; English video: the UK laws and U+2019
    okina, tutuq, ascii_, curly = "ʻ", "ʼ", "'", "’"
    c["codepoints"] = {"okina": "U+%04X" % ord(okina), "tutuq": "U+%04X" % ord(tutuq), "ascii": "U+%04X" % ord(ascii_), "curly": "U+%04X" % ord(curly)}
    c["categories"] = {"okina": unicodedata.category(okina), "tutuq": unicodedata.category(tutuq), "ascii": unicodedata.category(ascii_), "curly": unicodedata.category(curly)}
    word = "o" + okina + "rtacha"
    typed, pasted = "o" + ascii_ + "rtacha", "o" + curly + "rtacha"
    c["split"] = {"corpus": tokenize(word), "typed": tokenize(typed), "pasted": tokenize(pasted)}
    c["normal_forms_keep"] = {f: unicodedata.normalize(f, word) == word for f in ("NFC", "NFD", "NFKC", "NFKD")}
    docs = {k: set(tokenize(a["title"] + " " + a["text"])) for k, a in corpus.ARTICLES.items()}
    c["uz"]["articles"] = len(corpus.ARTICLES)
    c["uz"]["articles_with_word"] = sum(1 for s in docs.values() if tokenize(word)[0] in s)
    c["uz"]["articles_found_by_typed"] = sum(1 for s in docs.values() if set(tokenize(typed)) & s)
    c["uz"]["class_agent_folds"] = corpus.words(typed) == corpus.words(word) == [word]
    # the UK analogue: the laws are typeset with U+2019 (worker’s); a tokenizer that keeps an apostrophe inside a word
    # sees worker’s and worker's as two tokens
    uk_word, uk_typed = "worker" + curly + "s", "worker" + ascii_ + "s"
    uk_tok = lambda t: re.findall(r"[\w’']+", t.lower())
    uk_docs_all = {k: set(uk_tok(a["title"] + " " + a["text"])) for k, a in corpus_uk.ARTICLES.items()}
    c["uk"]["articles"] = len(corpus_uk.ARTICLES)
    c["uk"]["split"] = {"corpus": uk_tok(uk_word), "typed": uk_tok(uk_typed)}
    c["uk"]["normal_forms_keep"] = {f: unicodedata.normalize(f, uk_word) == uk_word for f in ("NFC", "NFD", "NFKC", "NFKD")}
    c["uk"]["articles_with_curly"] = sum(1 for s in uk_docs_all.values() if uk_word in s)
    c["uk"]["articles_with_ascii"] = sum(1 for s in uk_docs_all.values() if uk_typed in s)
    c["uk"]["class_agent_folds"] = corpus_uk.words(uk_typed) == corpus_uk.words(uk_word)
    # section 1: the class agent's first lecture keyword search, as recorded (Uzbek: traces/, UK: traces/uk/)
    q1 = trace("q1_week")
    c["uz"]["q1_steps"] = len(q1["trace"])
    c["uz"]["q1_cited"] = cited(q1["answer"])
    c["uz"]["q1_hours"] = re.findall(r"(\d+) hours", q1["answer"])
    c["uz"]["art_182_forty"] = "haftasiga qirq soatdan ortiq" in corpus.fetch_article("182")
    q1u = json.loads((TRACES / "uk" / "q1_week.json").read_text())
    first = q1u["trace"][0]
    c["uk"]["q1_first_action"] = re.search(r"Action:\s*(.*)", first["model"]).group(1).strip()
    c["uk"]["q1_first_hit"] = first["observation"].split(":")[0]
    c["uk"]["q1_cited"] = list(dict.fromkeys(re.findall(r"\[((?:WTR|NMWA) \w+)\]", q1u["answer"])))
    c["uk"]["q1_hours"] = re.findall(r"(\d+) hours", q1u["answer"])
    # sections 7-9: the cost of each design
    c["project_articles"], c["project_words"] = PROJECT_ARTICLES, PROJECT_WORDS
    c["million"] = MILLION
    c["passes_cross"], c["passes_bi"] = PROJECT_ARTICLES, 1
    c["passes_cross_million"] = MILLION
    c["growth"] = round(MILLION / PROJECT_ARTICLES)
    # sections 10-11: in-batch negatives
    c["batch"], c["passes_batch"], c["negatives"] = BATCH, 2 * BATCH, BATCH - 1
    c["batch_pause"], c["passes_batch_pause"], c["negatives_pause"] = BATCH_PAUSE, 2 * BATCH_PAUSE, BATCH_PAUSE - 1
    c["dpr_points"], c["years"] = list(DPR_POINTS), YEARS
    # sections 12-14
    c["mteb_families"], c["seq_limit"], c["languages_bge"], c["dim_factor"] = MTEB_FAMILIES, SEQ_LIMIT, LANGUAGES_BGE, DIM_FACTOR
    # sections 15-16: late interaction
    c["words_per_article"] = round(PROJECT_WORDS / PROJECT_ARTICLES)
    c["dim"], c["bytes"], c["dim_pause"] = DIM, BYTES, DIM_PAUSE
    c["tokens_per_word"] = TOKENS_PER_WORD
    c["tokens"] = round(PROJECT_WORDS * TOKENS_PER_WORD)
    c["article_bytes"] = PROJECT_ARTICLES * DIM * BYTES
    c["token_bytes"] = c["tokens"] * DIM * BYTES
    c["article_mb"] = round(c["article_bytes"] / MB)
    c["token_gb"] = round(c["token_bytes"] / GB, 1)
    c["ratio"] = round(c["tokens"] / PROJECT_ARTICLES)
    c["tokens_millions"] = round(c["tokens"] / MB, 1)
    c["article_mb_pause"] = round(PROJECT_ARTICLES * DIM_PAUSE * BYTES / MB)
    c["token_gb_pause"] = round(c["tokens"] * DIM_PAUSE * BYTES / GB, 1)
    c["ratio_pause"] = round(c["tokens"] * DIM_PAUSE * BYTES / (PROJECT_ARTICLES * DIM_PAUSE * BYTES))
    c["sprint"], c["k_values"] = SPRINT, list(K_VALUES)
    c["candidates"], c["k1_range"], c["repeats"] = CANDIDATES, list(K1_RANGE), REPEATS
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l06_numbers.json"
    out.write_text(json.dumps(compute(), indent=1))
    print(out.read_text())
