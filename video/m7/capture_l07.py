"""Module 7, Lecture 7 (Vector databases and ANN search): every number the video says or shows.

Sources, by kind:
  - the slides (agents/lectures/lecture07_ann_algorithms.tex, lecture07_vector_databases.tex): the measured latencies,
    the corpus sizes, the IVF / PQ / HNSW parameters, the filter example, the choice table, the capstone figures. A slide
    input is stored here as a raw input; m7/test_l07.py checks it against the slide's own text and recomputes every
    derived value (bytes, savings, layer sizes, survivors of a filter ...);
  - the recall experiment (experiment() here: numpy only, fixed seed). agents/scripts/generate_ann_graphics.py imports it to
    draw the slide's figure, so slide text, figure, video and test give the same values (nprobe = 1: 0.64 % scanned, 24.8 %
    recall; nprobe = 16: 11 %, 94 %; PQ with 2.5 % re-ranked: 95 %); m7/test_l07.py asserts the slide text against them;
  - the one scan threshold: the figure's 10 ms budget divided by the measured 0.3 microsecond per vector, about 33,000
    vectors (scan_limit); the choice table, the rule of thumb, the headroom of each corpus and the Sprint 2 estimates use it;
  - the class agent's two corpora, by language (agents/class_agent/corpus.py: the Labor Code, 581 articles, the Uzbek
    video; corpus_uk.py: the Working Time Regulations and the National Minimum Wage Act, 118 provisions, the English
    video): their size, where the week provision sits, how large the group it belongs to is (a chapter, a part);
  - cited figures (course-map.md: the project's 7,368 articles, ~971k words, the lex.uz variant's 54,173 rows).
  NOT here, because no script or recording produces them: an embedding of the class agent's articles, an index built on
  them, a recall measured on them, a filtered query, the Sprint 2 recall table (recordings R1-R4, see the narration).

    uv run python m7/capture_l07.py        (from video/) -> m7/raw/l07_numbers.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "agents" / "class_agent"))
import corpus                                               # noqa: E402  the Labor Code (Uzbek video)
import corpus_uk                                            # noqa: E402  the two UK laws (English video)

# --- slide inputs: "Why Is Exact Search Too Slow?", "Worked Example: Our Corpus Does Not Need an Index" ----------------
D = 1024                                                    # BGE-M3 embedding dimension
F32 = 4                                                     # bytes of a float32
SIZES = [7_368, 100_000, 1_000_000]
MS = [2, 30, 300]                                           # measured ms per query, one laptop core (slide: about 2, 30, close to 300)
BUDGET_MS = 10                                              # the figure's budget line
HNSW_MS = 0.3                                               # slide: an HNSW index might reach 0.3 ms
K = 10
RECALL_EXAMPLE = 0.9                                        # slide: recall@10 = 0.9 means nine of ten
# --- IVF ----------------------------------------------------------------------------------------------------------------
N_IVF, NPROBE, NPROBE_PAUSE = 1_000_000, 8, 16
# --- PQ ----------------------------------------------------------------------------------------------------------------
M_PQ, K_SUB, N_BIG = 64, 256, 1_000_000_000
# --- HNSW ----------------------------------------------------------------------------------------------------------------
M_HNSW, N_HNSW = 16, 1_000_000
SIM_SEED, SIM_N = 11, 1_000_000                             # the check "we draw a million levels"
# --- part 1: filtering, the table, the capstone ---------------------------------------------------------------------------
FILTER_SHARE, OVERFETCH, N_PROJECT, N_BILLION = 0.05, 200, 7_368, 1_000_000_000
PAUSE_SHARE = 0.01
PAUSE_CORPORA = [20_000, 2_000_000, 200_000_000]
TABLE_INDEX = ["exact scan", "HNSW", "IVFPQ", "IVFPQ, sharded"]
PROJECT_WORDS, WORDS_PER_SENTENCE, LEX_UZ_ROWS = 971_000, 20, 54_173
SPRINT = 2
# --- the experiment (the slide's recipe: agents/scripts/generate_ann_graphics.py) -----------------------------------------
EXP = dict(n=20_000, d=128, clusters=60, queries=300, k=10, nlist=141, nprobes=(1, 2, 4, 8, 16, 32, 64), m_sub=16,
           shortlists=(10, 50, 100, 200, 500, 1000), seed=7, kmeans_iters=15)


def kmeans(X, k, iters, rng):
    """Lloyd's k-means in float64: random start, `iters` rounds; (centroids, labels)."""
    X = X.astype(np.float64)
    C = X[rng.choice(len(X), k, replace=False)].copy()
    x2 = (X ** 2).sum(1)
    for _ in range(iters):
        lab = (x2[:, None] - 2 * X @ C.T + (C ** 2).sum(1)[None]).argmin(1)
        for c in range(k):
            m = lab == c
            if m.any():
                C[c] = X[m].mean(0)
    return C, (x2[:, None] - 2 * X @ C.T + (C ** 2).sum(1)[None]).argmin(1)


def experiment(e=EXP):
    rng = np.random.default_rng(e["seed"])
    n, d, kk, nq = e["n"], e["d"], e["k"], e["queries"]
    centers = rng.standard_normal((e["clusters"], d)) * 1.1
    X = centers[rng.integers(0, e["clusters"], n)] + rng.standard_normal((n, d))
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    Q = X[rng.choice(n, nq, replace=False)] + 0.6 * rng.standard_normal((nq, d))
    Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    exact = [set(np.argsort(-s)[:kk].tolist()) for s in Q @ X.T]
    C, lab = kmeans(X, e["nlist"], e["kmeans_iters"], rng)
    buckets = [np.where(lab == c)[0] for c in range(e["nlist"])]
    ivf = []
    for npb in e["nprobes"]:
        hits = scanned = 0
        for i in range(nq):
            cand = np.concatenate([buckets[c] for c in np.argsort(-(Q[i] @ C.T))[:npb]])
            scanned += len(cand)
            hits += len(set(cand[np.argsort(-(Q[i] @ X[cand].T))[:kk]].tolist()) & exact[i])
        ivf.append({"nprobe": npb, "recall": round(hits / (nq * kk), 3), "scanned": round(scanned / nq / n, 4)})
    m_sub = e["m_sub"]
    sub = d // m_sub
    codes, books = np.empty((n, m_sub), dtype=np.int64), []
    for m in range(m_sub):
        cb, l = kmeans(X[:, m * sub:(m + 1) * sub], 256, 10, rng)
        books.append(cb)
        codes[:, m] = l
    pq = []
    for sl in e["shortlists"]:
        hits = 0
        for i in range(nq):
            table = np.stack([Q[i, m * sub:(m + 1) * sub] @ books[m].T for m in range(m_sub)])
            approx = table[np.arange(m_sub), codes].sum(1)
            short = np.argpartition(-approx, sl)[:sl]
            hits += len(set(short[np.argsort(-(Q[i] @ X[short].T))[:kk]].tolist()) & exact[i])
        pq.append({"shortlist": sl, "recall": round(hits / (nq * kk), 3), "reranked": round(sl / n, 4)})
    return {"ivf": ivf, "pq": pq, "compression": d * 4 // m_sub, "bytes_per_vector": m_sub}


def levels(m=M_HNSW, n=SIM_N, seed=SIM_SEED):
    """Draw n maximum levels l = floor(-ln(U) m_L), m_L = 1 / ln M; return how many nodes reach each layer j = 0, 1, ..."""
    u = 1.0 - np.random.default_rng(seed).random(n)               # U in (0, 1]
    lv = np.floor(-np.log(u) / math.log(m)).astype(int)
    return [int((lv >= j).sum()) for j in range(int(lv.max()) + 1)]


def class_agent(law, limit):
    """What the class agent's own corpus gives, per law: its size, where the week provision sits, its filter group."""
    if law == "uz":
        arts, week, group_of, group_name = corpus.ARTICLES, "182", "chapter", None
    else:
        arts, week, group_of = corpus_uk.ARTICLES, "WTR 4", "part"
    ids = list(arts)
    n = len(ids)
    rec = arts[week]
    grp = sum(1 for a in arts.values() if a[group_of] == rec[group_of])
    c = {"articles": n, "bytes": n * D * F32, "megabytes": round(n * D * F32 / 1e6, 1), "week_id": week,
         "week_position": ids.index(week), "week_title": rec["title"], "group_kind": group_of, "group_name": rec[group_of],
         "group_count": grp, "group_share": round(grp / n, 4), "survivors_of_ten": round(K * grp / n, 2),
         "overfetch_for_ten": round(K / (grp / n)), "headroom": round(limit / n)}
    if law == "uk":
        law_n = sum(1 for a in arts.values() if a["code"] == rec["code"])
        c["law_count"], c["law_share"] = law_n, round(law_n / n, 4)
        c["laws"] = sorted({a["code"] for a in arts.values()})
    return c


def compute(full=True):
    """full=False leaves out the experiment (23 s): the kit checks the rest at every import, the test checks everything."""
    c = {"d": D}
    # section 1: the scale wall
    c["sizes"], c["ms"], c["budget_ms"] = SIZES, MS, BUDGET_MS
    c["us_per_vector"] = [round(ms * 1000 / n, 3) for ms, n in zip(MS, SIZES)]          # 0.271, 0.3, 0.3
    c["rate_us"] = round(MS[1] * 1000 / SIZES[1], 1)                                     # the 100,000-vector measurement: 0.3 us
    c["budget_n"] = round(BUDGET_MS * 1000 / c["rate_us"], -3)                          # 33,000: where 10 ms is crossed
    c["wall_ratio"] = SIZES[2] // SIZES[1]
    c["time_ratio"] = MS[2] // MS[1]
    c["flops_per_query"] = [n * D for n in SIZES]
    # section 2: our corpus
    c["project_bytes"] = N_PROJECT * D * F32
    c["project_mb"] = round(c["project_bytes"] / 1e6, 1)
    c["hnsw_ms"], c["saved_ms"] = HNSW_MS, round(MS[0] - HNSW_MS, 1)
    c["scan_limit"] = int(c["budget_n"])                                 # the ONE threshold: 10 ms / 0.3 us per vector = 33,000 vectors
    c["headroom_project"] = round(c["scan_limit"] / N_PROJECT, 1)
    c["agent"] = {"uz": class_agent("uz", c["scan_limit"]), "uk": class_agent("uk", c["scan_limit"])}
    # section 3
    c["k"], c["recall_example"], c["found_of_k"] = K, RECALL_EXAMPLE, round(RECALL_EXAMPLE * K)
    # section 4: IVF
    nlist = round(math.sqrt(N_IVF))
    c["ivf"] = {"n": N_IVF, "nlist": nlist, "per_cell": N_IVF // nlist, "nprobe": NPROBE,
                "cost": nlist + NPROBE * (N_IVF // nlist), "saving": round(N_IVF / (nlist + NPROBE * (N_IVF // nlist)), 1),
                "nprobe_pause": NPROBE_PAUSE, "cost_pause": nlist + NPROBE_PAUSE * (N_IVF // nlist)}
    c["ivf"]["saving_rounded"] = round(c["ivf"]["saving"], -1)                           # the slide: "about 110x"
    c["ivf"]["saving_pause"] = round(N_IVF / c["ivf"]["cost_pause"])
    # section 5: PQ
    sub_dims = D // M_PQ
    c["pq"] = {"m": M_PQ, "sub_dims": sub_dims, "k_sub": K_SUB, "bytes_full": D * F32, "bytes_code": M_PQ,
               "reduction": D * F32 // M_PQ, "gb_full": N_BIG * D * F32 // 10**9, "gb_code": N_BIG * M_PQ // 10**9,
               "codebook_bytes": M_PQ * K_SUB * sub_dims * F32, "table_entries": M_PQ * K_SUB,
               "table_bytes": M_PQ * K_SUB * F32, "lookups": M_PQ}
    # section 6: the experiment
    if full:
        c["exp"] = {**experiment(), "setup": {k: EXP[k] for k in ("n", "queries", "k", "nlist", "m_sub")}}
    # sections 8-9: HNSW
    mL = 1 / math.log(M_HNSW)
    c["hnsw"] = {"M": M_HNSW, "n": N_HNSW, "mL": round(mL, 4), "layers_exact": round(math.log(N_HNSW, M_HNSW), 2),
                 "sizes": [N_HNSW // M_HNSW ** j for j in range(5)], "layer1": N_HNSW // M_HNSW,
                 "links_per_node": round(2 * M_HNSW + M_HNSW / (M_HNSW - 1), 2), "link_bytes": F32,
                 "bytes_per_node": round((2 * M_HNSW + M_HNSW / (M_HNSW - 1)) * F32), "graph_gb": 0, "vectors_gb": 0}
    c["hnsw"]["graph_gb"] = round(N_HNSW * c["hnsw"]["bytes_per_node"] / 1e9, 2)
    c["hnsw"]["vectors_gb"] = round(N_HNSW * D * F32 / 1e9, 2)
    c["hnsw"]["overhead_pct"] = round(100 * N_HNSW * c["hnsw"]["bytes_per_node"] / (N_HNSW * D * F32))
    c["hnsw"]["simulated"] = levels()
    c["hnsw"]["guo_year"], c["hnsw"]["malkov_year"], c["hnsw"]["faiss_year"] = 2020, 2018, 2019
    # part 1: filtering
    c["filter"] = {"share": FILTER_SHARE, "k": K, "survivors": K * FILTER_SHARE, "overfetch": OVERFETCH,
                   "overfetched_survivors": OVERFETCH * FILTER_SHARE, "project_matching": round(N_PROJECT * FILTER_SHARE),
                   "billion_matching": round(N_BILLION * FILTER_SHARE),
                   "pause_share": PAUSE_SHARE, "pause_survivors": K * PAUSE_SHARE, "pause_overfetch": round(K / PAUSE_SHARE),
                   "narrow_overfetched": OVERFETCH * PAUSE_SHARE}
    # the table (section 17) and its pause
    lows = [0, c["scan_limit"], 10**7, 10**8]
    highs = [c["scan_limit"], 10**7, 10**8, None]
    c["table"] = [{"low": lo, "high": hi, "index": ix} for lo, hi, ix in zip(lows, highs, TABLE_INDEX)]
    c["pause_corpora"] = [{"n": n, "index": next(ix for lo, hi, ix in zip(lows, highs, TABLE_INDEX) if n >= lo and (hi is None or n < hi))}
                          for n in PAUSE_CORPORA]
    # Sprint 2
    c["sprint"] = SPRINT
    c["sentences"] = PROJECT_WORDS // WORDS_PER_SENTENCE
    c["sentences_ms"] = round(c["sentences"] * c["rate_us"] / 1000)           # an estimate at the measured rate, not a measurement: about 15 ms
    c["lex_uz_ms"] = round(LEX_UZ_ROWS * c["rate_us"] / 1000)                  # about 16 ms
    c["project_words"], c["words_per_sentence"], c["lex_uz_rows"] = PROJECT_WORDS, WORDS_PER_SENTENCE, LEX_UZ_ROWS
    c["lex_uz_ratio"] = round(LEX_UZ_ROWS / N_PROJECT, 1)
    c["project_articles"] = N_PROJECT
    return c


if __name__ == "__main__":
    (HERE / "raw").mkdir(exist_ok=True)
    out = HERE / "raw" / "l07_numbers.json"
    out.write_text(json.dumps(compute(), indent=1))
    print(out.read_text())
