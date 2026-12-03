# Module 7, Lecture 7 — Vector databases and ANN search — English narration (UK law)

**The English video runs on UK law, not the Labor Code of Uzbekistan** (instructor, 2026-10-17; the pattern of Lecture 1's `m7_lecture01_en.md`). Same lectures, sections and line ids as `m7_lecture07.md`; the lines that name the class agent's corpus say the Working Time Regulations 1998 and the National Minimum Wage Act 1998 (118 provisions, `agents/class_agent/corpus_uk.py`) where the Uzbek file says the Labor Code. Everything else is the same text.

**One video for the lecture**, in two parts like the slides: Part 0 (Approximate nearest neighbour search) = sections 1-10,
Part 1 (Vector databases in practice) = sections 11-18. A lecture opening, then eighteen sections, each with a short
section card, then the closing (lines 111-113, in section 18's key range, as in Lectures 2 and 3). Each section: problem
first -> concept as the answer -> the real agent -> a hands-on pause where the slide asks a question (the slides ask none, so
the five pauses, lines 13, 25, 62, 86 and 105, are derived from the slides' own worked numbers) -> the question the next
section answers. Built from `agents/lectures/lecture07_ann_algorithms.tex` (Part 0) and `lecture07_vector_databases.tex`
(Part 1), in their order. Lines 0-1 open from Lecture 6's closing promise ("those vectors are useless until you can search a
million of them in milliseconds -- HNSW, IVF and product quantization", the last frame of
`lecture06_hybrid_retrieval.tex`).

**Two laws, by language** (instructor, 2026-10-17; the pattern of Lecture 1): the English video runs on the two UK laws on
work (`agents/class_agent/corpus_uk.py`, 118 provisions), the Uzbek one on the Labor Code (`corpus.py`, 581 articles). This
bilingual file is the Uzbek video's: its English gloss is the Labor Code wording; `m7_lecture07_en.md` is the English
video's text, the same lines and ids with the UK wording where a line names the corpus (lines 2, 9, 13, 14, 15, 66, 67, 77, 84,
85, 110). The project corpus (7,368 articles, ~971k words, 54,173 lex.uz rows) is the capstone's, the same in both. The
class agent has no retrieval step yet (Lectures 5-7 build it), so no corpus fact here comes from a recorded run; the facts
that come from the corpora are their size, where the week provision sits (Article 182 at index position 181; WTR 4 at 3)
and the size of its chapter / part, all asserted in `video/m7/test_l07.py` for both laws.

**Recordings needed** (nothing here is invented; each is a new run once the retrieval step exists, then asserted in
`test_class_agent.py`):
- R1, section 2 (line 9): the class agent's articles embedded and scanned exactly: the top ten for the week question and the
  scan time on its own corpus. The slide's 2 ms is for the project's corpus size on a laptop; our corpus's time is
  not measured. What is on screen is the size in bytes (2.4 MB; 0.5 MB in English), which is arithmetic.
- R2, section 6 (line 40): recall of an IVF / HNSW index measured on the class agent's real article embeddings. The curves on
  screen are a synthetic-data experiment (20,000 clustered vectors), drawn in the dashed "illustrative shape" frame.
- R3, section 13 (lines 84-85): a filtered query on the class agent: "nearest ten in this chapter / part", with the number of
  results a post-filter returns. The chapter / part sizes and shares are real (the corpus); the retrieval is not recorded.
- R4, section 18 (line 110): the Sprint 2 table, recall at k of the retrieval stack against the Sprint 1 baseline.

**Voice:** "we", never "you"; only the pause cards say *Pause the video*. Names kept as written: FAISS, HNSW, IVF, IVFPQ,
ScaNN, pgvector, PostgreSQL, Qdrant, Weaviate, Pinecone, hnswlib, Malkov, Yashunin, Guo, Johnson.

**Numbers and their sources** (spoken numbers only; the screen shows digits; every row is asserted in
`video/m7/test_l07.py`, computed in `video/m7/capture_l07.py` -> `video/m7/raw/l07_numbers.json`):

| What is said | Line | Source |
|---|---|---|
| 2, 30, 300 ms for 7,368 / 100,000 / 1,000,000 vectors at d = 1,024 | 4 | slide "Why Is Exact Search Too Slow?" (measured on the slide author's laptop; stored as inputs, `test_inputs_are_the_slides`) |
| 0.3 microsecond per vector; 10 ms crossed at about 33,000 vectors | 6 | the 100,000-vector measurement and the figure's 10 ms line; on the slide (`OneThreshold`) |
| 30.2 MB; 2 ms; recall 1; 0.3 ms; 1.7 ms saved; rule of thumb 33,000 | 8-12 | slide "Worked Example: Our Corpus Does Not Need an Index"; bytes recomputed |
| 2.4 MB, 581 articles; 0.5 MB, 118 provisions; 33,000 is 57x / 280x / 4.5x of ours / ours (UK) / the project's | 9, 14 | `corpus.ARTICLES`, `corpus_uk.ARTICLES` (`TheClassAgentsCorpora`) |
| recall@10 = 0.9: nine of ten | 17 | slide "Nearest Neighbours, Exactly and Approximately" |
| nlist = sqrt(10^6) = 1,000; 1,000 + 8 x 1,000 = 9,000; about 110x | 22-23 | slide "What IVF Buys and Costs" (111.1 recomputed, the slide says about 110x) |
| pause: n-probe 16 gives 17,000, about 59x | 25-26 | derived from the slide's formula |
| 4,096 -> 64 bytes, 64x; 4,096 GB -> 64 GB; 1 MiB codebooks; 64 x 256 table of 64 KB | 28-32 | slide "What PQ Costs and Saves" |
| 20,000 vectors, 300 queries; IVF 0.6 % -> 25 %, 11 % -> 94 %; PQ alone a quarter; 2.5 % -> 95 %; 32x | 34-37 | slide "The Recall/Work Trade-Off, Measured" = `capture_l07.experiment()` (numpy, seed 7; `SlideAgrees`, `Experiment`) |
| m_L = 1/ln M; layers N, N/M, N/M^2; log_16 10^6 = 4.98; 62,500 on layer 1 | 46-49 | slide "Why the Layer Assignment Is Geometric"; recomputed |
| a million drawn levels: counts per layer | 50 | simulated in `capture_l07.levels()` (seed 11); the counts fall by about 16x per layer (`test_simulated_layers`) |
| 33 links, 132 bytes; 0.13 GB on 4.10 GB, about 3 % | 52-53 | slide "What HNSW Costs"; recomputed |
| 2020 (Guo), 2019 (Johnson), 2018 (Malkov and Yashunin) | 39, 51, 57 | the slides' references (bibliographic facts, not computed) |
| Article 182 at index position 181; WTR 4 at position 3 | 66 | corpora (`TheClassAgentsCorpora`) |
| 5 %: 0.5 left; 200 -> about 10; 5 % of 7,368 = 368; 5 % of 10^9 = 50 million | 80-82 | slide "Worked Example: Filtering to One Code" |
| the chapter of Article 182: 20 of 581, 3 %; 0.34 result, fetch 290. Part II of WTR: 26 of 118, 22 %; 2.2, fetch 45; WTR: 64 of 118, 54 % | 84-85 | corpora; derived (not on the slide) |
| pause: 1 % keeps 0.1 of ten; fetch 1,000 | 86-87 | derived from the slide's formula |
| the table's thresholds; pause: 20,000 exact, 2,000,000 HNSW, 200,000,000 IVFPQ sharded | 101-106 | slide "Choosing an Index" |
| 971,000 words / 20 = 48,550, about 15 ms; 54,173 rows, 7.4x, about 16 ms; Sprint 2 | 107-110 | slide "Why This Matters: Sprint 2"; ms are estimates at 0.3 microsecond per vector (`OneThreshold`) |

**Slide corrections (instructor-approved 2026-11-12; the slides were wrong or loose, now fixed and the video says the corrected values):**
1. "The Recall/Work Trade-Off, Measured": IVF at nprobe = 1 said 0.8 % scanned and 30 % recall; the experiment gives 0.64 % and 24.8 %, now
   written "0.6 %" and "25 %". The figure script (`agents/scripts/generate_ann_graphics.py`) now draws from `video/m7/capture_l07.experiment()`
   (numpy, fixed seed), the same code and values as the video and its test. PQ with 2.5 % re-ranked: 94 % -> 95 % (0.950).
2. The same slide said re-ranking works "at a thirty-second of the memory": now "with the codes at a thirty-second of the memory; the exact
   vectors stay stored, on slower storage" (line 37).
3. One threshold: the 10 ms budget line and the 10^5 rule are now one, 10 ms / 0.3 microsecond per vector = about 33,000 vectors
   (slide "Why Is Exact Search Too Slow?" states the arithmetic; the rule of thumb, the choice table and the Summary use 33,000). The
   Sprint 2 sizes cross it: about 48,550 sentence vectors is about 15 ms per scan, the lex.uz variant's 54,173 rows about 16 ms (estimates at
   the measured rate, labelled so on the slide). The pause corpora are 20,000 / 2,000,000 / 200,000,000.
4. "Part 0 does earn its place ... the filter discussion" -> Part 1.
5. "A corpus 100x larger costs 100x more" -> "10x larger costs 10x more" (the measured 30 ms -> 300 ms pair).
Tests: `SlideAgrees`, `OneThreshold` in `m7/test_l07.py` read the .tex and assert slide, figure script and video agree with the recomputed values.

**Gaps that stay open** (spoken as the slides say them): no HNSW is built or timed here (the 0.3 ms is the slide's "might reach");
the three schematic pictures of the slides (IVF cells, PQ pieces, HNSW layers) are drawn as mechanisms, not data; no benchmark
of a vector database (pgvector, Qdrant, Weaviate, Pinecone) exists in this course, so the deployment shapes carry no numbers.

**Terms for the Uzbek pass** (new in this lecture; Lectures 1-3's terms are reused: agent, vosita, kontekst, token, modda, qidiruv):
nearest neighbour (eng yaqin qoʻshni), exact / approximate search, recall, latency, index, ANN, IVF (inverted file), cell,
centroid, nlist / nprobe, k-means, product quantization, subvector, codebook, lookup table, shortlist, re-ranking, HNSW,
layer, skip list, geometric distribution, efSearch, ScaNN, anisotropic, vector database, payload, filtered search, pre-filter /
post-filter, selectivity, tombstone, compaction, sharding, replication, query planning, deployment shape, brute force, FAISS,
pgvector, ground truth. The Latin names the screen shows (N, D, M, nlist, nprobe, efSearch, HNSW, IVF, PQ) must be said as
terms or spelled as spoken, not as letter names, in the cloned voice.

Format per line: **UZ** (your voice) · *EN* (English track) · ▸ visual.

---

## Lecture opening
▸ title card "Module 7 · Lecture 7" → "Vector databases and ANN search"
0. **Hello, dear friends, and welcome to the seventh lecture of module seven. In the last lecture we turned every article into a vector. We saw that an embedding finds a paraphrase that keyword search cannot, that embedding models are trained contrastively, and that hybrid retrieval is the default.**
1. **The last lecture ended with a promise: those vectors are useless until we can search a million of them in milliseconds. Today we keep that promise. In part zero we build the approximate indexes: IVF, product quantization and HNSW. In part one we put an index inside a database, and ask what a real system needs around it.**
   ▸ Lecture 6 closing card "search a million vectors in milliseconds" -> a corpus of dots with a query dot -> the two parts as chips: the index algorithms / the database around them
## Part 0 — Approximate nearest neighbour search
▸ part card "Part 0 · Approximate nearest neighbour search"

### Section 1 — Why is exact search too slow?
2. **First let's recall where we stand. Every provision of our two UK laws on work is now a vector of one thousand twenty-four numbers, and a question is a vector too. The closest provision is the one whose vector has the highest dot product with the question.**
   ▸ a question vector beside a column of article vectors; a dot product between them
3. **To find it exactly, we compute that dot product against every stored vector. With n vectors of d numbers each, that is n times d multiplications for a single query. The cost is linear in n, and it is entirely predictable.**
   ▸ the formula N times D; the query sweeping down the whole column
4. **The slide's measurements show it, on one laptop core in float32 with d equal to one thousand twenty-four: about two milliseconds for seven thousand three hundred sixty-eight vectors, thirty milliseconds for a hundred thousand, and close to three hundred milliseconds for a million.**
   ▸ three horizontal bars of 2, 30 and 300 milliseconds, each with its measured time
5. **Nothing is wrong with the code. A corpus ten times larger costs ten times more, thirty milliseconds against three hundred, so there is no constant factor left to win. This is the scale wall.**
   ▸ the 100,000 bar and the 1,000,000 bar side by side: ten times the vectors, ten times the time; the words "scale wall"
6. **How fast is fast enough depends on a budget. The figure draws a line at ten milliseconds. At the rate of these measurements, about three tenths of a microsecond per vector, ten milliseconds is crossed at about thirty-three thousand vectors. A tighter budget moves that number down, and the arithmetic stays the same.**
   ▸ the budget line at 10 ms on the bars; the crossing marked on the size axis (from the measured rate, as on the slide)
7. **So the question for the whole lecture is this: can we look at far fewer than n vectors, and still return the right ones? Before we try, let's check whether our own corpus has this problem at all.**

### Section 2 — Worked example: our corpus does not need an index
8. **The course project's corpus has seven thousand three hundred sixty-eight articles. At one thousand twenty-four dimensions in float32, that is seven thousand three hundred sixty-eight times one thousand twenty-four times four bytes: thirty point two megabytes. It fits in the memory of any laptop.**
   ▸ the product written out, then 30.2 MB as a small block inside a laptop-RAM frame
9. **The class agent's corpus is smaller still: one hundred eighteen provisions of the Working Time Regulations and the National Minimum Wage Act, about half a megabyte.**
   ▸ the 118 provisions of the two UK laws as one slim block next to the 30.2 MB one; REC R1 note: no embedding of the class agent's provisions is recorded yet
10. **A brute-force scan of the project's corpus answers in roughly two milliseconds, with recall exactly one by construction. There is no approximation, so there is nothing to lose.**
   ▸ the 2 ms bar with a recall dial reading 1.000
11. **An HNSW index over the same vectors might answer in three tenths of a millisecond. We would have bought one point seven milliseconds, and paid for it with a build step, a dependency, and a recall below one.**
   ▸ the 2 ms bar and a 0.3 ms bar; the gap of 1.7 ms against a price tag: build step, dependency, recall below 1
12. **The rule of thumb: below roughly thirty-three thousand vectors, the line we just computed, scan exhaustively. This lecture is about a million to a billion vectors, where that stops being an option. And reaching for HNSW on a seven-thousand-vector corpus adds a recall loss for no latency gain. Knowing when not to index is part of knowing how to index.**
   ▸ a number line with 33,000 marked: "scan" on the left, "index" on the right; our two corpora far left
13. **Let's stop and think: our class agent has one hundred eighteen provisions, and a project team has seven thousand three hundred sixty-eight articles. Which of them needs an index, and how far are they from the rule of thumb?**
   ▸ pause card
14. **Neither of them does. Thirty-three thousand is about two hundred eighty times our class agent's corpus, and about four and a half times the project's. We scan, and we spend our effort where the score actually moves.**

### Section 3 — Nearest neighbours, exactly and approximately
15. **Let's fix three words that the whole lecture uses. Exact k nearest neighbours returns the k stored vectors with the highest similarity to the query. Here, that means the ten provisions whose embeddings are closest to the question about the maximum weekly working time.**
   ▸ the question slip, and ten article cards ranked beneath it
16. **Approximate nearest neighbours, or ANN, returns k vectors that are probably those, having examined far fewer than n candidates.**
   ▸ the same ten cards, but only a small highlighted part of the column examined
17. **And recall at k is the fraction of the k true neighbours that the index actually returned. A recall at ten of nought point nine means that nine of the ten correct articles came back, and one was missed.**
   ▸ ten slots: nine ticks and one cross; the formula recall@10 = 0.9
18. **Every index in this lecture trades among the same three resources: recall, latency and memory. We may pick two. Each method we meet gives up recall in its own way, and we will name exactly where.**
   ▸ a triangle with the three corners named; the words "pick two"

### Section 4 — IVF: only look in the nearby cells
19. **The first idea is IVF, the inverted file. We cluster the corpus once with k-means into n-list cells, and every vector is filed under its nearest centroid.**
   ▸ a field of dots divided into six cells, a centroid in each
20. **At query time we find the centroids nearest to the query, and scan only the vectors filed under them. The setting n-probe says how many cells we open.**
   ▸ the query dot; the nearest cells shaded as probed, the second probe lighter
21. **Recall is lost in exactly one way: a true neighbour sits in a cell we did not open. A neighbour near a cell boundary is filed on the far side, and we never look there.**
   ▸ a true neighbour on the other side of the boundary, flagged as missed
22. **How many cells, and how much work? A common heuristic sets n-list to about the square root of n, so each cell holds about the square root of n vectors. At a million vectors, that is one thousand cells of one thousand vectors each.**
   ▸ N = 1,000,000 -> nlist = 1,000 -> 1,000 per cell
23. **A query costs the coarse step plus the scan: n-list, plus n-probe times n over n-list, distance computations. With n-probe equal to eight, that is one thousand plus eight thousand, nine thousand, instead of a million. About one hundred ten times fewer.**
   ▸ the sum 1,000 + 8 x 1,000 = 9,000 against a bar of 1,000,000; the ratio about 110x
24. **The memory cost is none. IVF stores the same vectors, only grouped, plus n-list centroids. It buys latency with recall alone, and raising n-probe recovers the neighbours at the boundary while giving back part of the saving.**
   ▸ the same dots, now regrouped; a dial n-probe turning up: recall up, saving down
25. **Let's stop and think: with a million vectors, one thousand cells and n-probe equal to sixteen, how many distance computations does a query cost, and how many times fewer is that than the exact scan?**
   ▸ pause card
26. **One thousand plus sixteen times one thousand: seventeen thousand distance computations, about fifty-nine times fewer. Doubling n-probe took the saving from about one hundred eleven to fifty-nine, and that is the price of the extra recall.**
   ▸ the two sums side by side with their savings

### Section 5 — Product quantization: a vector in sixty-four bytes
27. **IVF saves computation, but it stores every vector at full width. At a billion vectors that is still far too much memory. Product quantization attacks the memory.**
   ▸ a stack of full-width vectors against a memory-size bar
28. **We split each vector into m subvectors. With d equal to one thousand twenty-four and m equal to sixty-four, every piece has sixteen dimensions.**
   ▸ one long vector cut into 64 pieces, the first three and the last drawn, each marked 16 dims
29. **Inside each subspace we run k-means with two hundred fifty-six centroids: a codebook. And we store only which centroid each piece landed on. One byte per piece, because two hundred fifty-six values fit in one byte.**
   ▸ each piece maps to its own codebook, then to a one-byte code (0x2A, 0xB1, 0x07 ...)
30. **So a vector that took four thousand ninety-six bytes now takes sixty-four: sixty-four times smaller. At a billion vectors, four thousand ninety-six gigabytes become sixty-four.**
   ▸ 4,096 bytes -> 64 bytes; then 4,096 GB -> 64 GB at 10^9 vectors
31. **The codebooks themselves are free. Sixty-four subspaces times two hundred fifty-six centroids times sixteen dimensions times four bytes is one mebibyte, once, for the whole corpus.**
   ▸ the product written out, ending in 1 MiB
32. **Speed comes from a lookup table. We compute the query's similarity to all two hundred fifty-six centroids of each subspace up front: a sixty-four by two hundred fifty-six table, sixty-four kilobytes, small enough to stay in cache. Every stored vector then costs sixty-four lookups and additions, and no multiplications at all.**
   ▸ the 64 x 256 table; a stored code reading its 64 entries and summing them
33. **Where does recall go? The stored vector is its centroid now. Two articles quantized to the same code are indistinguishable, and that error is permanent.**
   ▸ two different articles falling onto one code, marked identical

### Section 6 — The recall and work trade-off, measured
34. **Now let's measure, as the slide does: twenty thousand synthetic clustered vectors, three hundred queries, and the true neighbours from the exhaustive search. The figure on the slide is drawn by the same code that gives us these numbers.**
   ▸ the setup as three tags: 20,000 vectors, 300 queries, exhaustive ground truth; the dashed "synthetic data" frame
35. **IVF with n-probe equal to one scans nought point six percent of the corpus and recovers only twenty-five percent of the true top ten. With n-probe sixteen it scans eleven percent and recovers ninety-four percent.**
   ▸ the IVF curve of recall against the percentage of the corpus scanned, two points highlighted with the slide's values
36. **Product quantization alone is worse: at thirty-two times compression it recovers about a quarter. So nobody uses it alone. It produces a shortlist, which is then re-scored with the exact vectors.**
   ▸ the PQ-alone point low on the plot; an arrow: shortlist -> exact re-rank
37. **Re-ranking two and a half percent of the corpus exactly recovers ninety-five percent, with the codes at a thirty-second of the memory. The exact vectors of that shortlist have to be kept somewhere, usually on slower storage, and that is worth remembering.**
   ▸ the PQ plus re-rank curve joins the plot, its 2.5% point at 94%
38. **Let's read those two curves honestly. They are not a fair race. The cheap pass of PQ still touches every vector, it is only cheap per vector, while IVF skips most vectors entirely but stores them at full width.**
   ▸ two small icons: PQ touches every dot lightly; IVF skips most dots
39. **So they trade different resources. PQ spends recall to save memory, and IVF spends recall to save computation. In practice the two compose: IVFPQ files PQ codes into IVF cells, so we skip most cells, and store the survivors compressed. FAISS, from Johnson and colleagues in twenty nineteen, is where most people first meet the combination.**
   ▸ the two labels, then IVFPQ as the two ideas stacked
40. **One honest limit: the shape of these curves transfers, but absolute recall on real embeddings will differ. Measuring recall on the class agent's own article embeddings is a recording we still need.**
   ▸ the dashed "illustrative shape" frame around the curves; REC R2 note

### Section 7 — HNSW: a skip list over a proximity graph
41. **The third method is a graph. HNSW, hierarchical navigable small world, from Malkov and Yashunin. We build a graph whose edges join near neighbours.**
   ▸ layer 0: a row of nodes joined to their near neighbours
42. **Then we stack sparser copies above it. Layer zero holds all n nodes, layer one holds about n over m, layer two about n over m squared.**
   ▸ layers 1 and 2 appear above, with fewer nodes each; the labels all N, ~N/M, ~N/M^2
43. **Search enters at the top, walks greedily downhill, always moving to the neighbour closest to the query, and drops one layer when it can get no closer.**
   ▸ the path in orange: enter at layer 2, walk, descend, walk, descend, reach the neighbourhood of the query
44. **This is a skip list laid over a proximity graph. The upper layers are express lanes with few stops, and the bottom layer is the local street map.**
   ▸ the layers relabelled express lane / local map
45. **But which nodes get to live in the upper layers? We cannot choose by hand for a million vectors, so there must be a rule.**

### Section 8 — Why the layer assignment is geometric
46. **Each inserted node is given a maximum level: the floor of minus the natural logarithm of u, times m-l, where u is drawn uniformly between zero and one.**
   ▸ l = floor(-ln(U) m_L); U ~ Uniform(0,1)
47. **Then the probability that the level is at least j equals the probability that u is at most e to the minus j over m-l, which is e to the minus j over m-l.**
   ▸ the one-line derivation: P(l >= j) = P(U <= e^(-j/mL)) = e^(-j/mL)
48. **We choose m-l equal to one over the natural log of m. Then this is exactly m to the minus j: each layer up keeps one node in m. The layer sizes are n, n over m, n over m squared, and so on.**
   ▸ m_L = 1/ln M; the result M^(-j); a pyramid of layer sizes
49. **The top layer is reached when n times m to the minus j is about one, that is, j is about the logarithm of n to the base m. With m equal to sixteen and n equal to a million, that is four point nine eight: about five layers, with sixty-two thousand five hundred nodes on layer one.**
   ▸ the arithmetic with log base 16 of 10^6 = 4.98, and 1,000,000 / 16 = 62,500
50. **We can check this by drawing. We draw a million levels with this rule, and count how many nodes reach each layer. The counts fall by a factor of about sixteen at every step, just as the formula says.**
   ▸ a bar chart of the simulated node counts per layer, on a log scale, beside the formula's sizes
51. **That is precisely a skip list. Each layer is an express lane with a fraction one over m of the stops, so the descent costs about log n hops instead of n comparisons. This is the result of Malkov and Yashunin, in twenty eighteen.**
   ▸ the skip list picture: express lane / local, hops O(log N) vs N comparisons

### Section 9 — What HNSW costs, and ScaNN
52. **Memory first. Layer zero allows up to two m links per node, and the layers above allow m, but the geometric tail adds almost nothing. At m equal to sixteen, that is about thirty-three links per node, four bytes each: roughly one hundred thirty-two bytes.**
   ▸ 32 + 16/15 = 33.07 links; x 4 bytes = 132 bytes
53. **On a million vectors of one thousand twenty-four dimensions, the graph costs nought point one three gigabytes on top of four point one gigabytes of vectors: about three percent overhead. HNSW is cheap in memory, but it does not compress. That is what product quantization is for.**
   ▸ the two blocks 4.10 GB and 0.13 GB, the second a thin strip on the first
54. **Search is tuned by ef-search, the size of the candidate list that we keep at layer zero. Larger means more of the graph is explored, recall is higher and time is longer. It is the same dial as n-probe in IVF.**
   ▸ a dial "efSearch": recall up, time up
55. **Where does recall go? Greedy descent can settle in a local optimum and never reach the true neighbour's neighbourhood. A wider candidate list makes that rarer, never impossible.**
   ▸ the path stuck at a local node while the true neighbour lies one valley further
56. **A last variation: ScaNN. Plain product quantization minimises the reconstruction error, how far the centroid sits from the original vector. But we never wanted the vector back. We wanted its ranking against a query.**
   ▸ original vector and its centroid, the error arrow; the words "reconstruction" crossed, "ranking" lit
57. **Guo and colleagues, in twenty twenty, observed that for maximum inner-product search, error along the datapoint's direction distorts the score much more than error perpendicular to it. Their anisotropic quantization weights the two directions differently when it fits the codebook.**
   ▸ an error arrow split into a parallel and a perpendicular part; the parallel one drawn heavier
58. **The general lesson goes well beyond ScaNN: optimise the quantity we are actually scored on. It is the same move as Lecture 8's insistence on scoring trajectories rather than final answers.**
   ▸ the two objectives side by side; Lecture 8 forward reference

### Section 10 — Where each method loses recall
59. **Let's put the three methods side by side. IVF saves computation, and loses a neighbour when it sits in an unprobed cell. Product quantization saves memory, and loses one when its code collides with another vector's.**
   ▸ a table of four rows: method, saves, loses a neighbour when; the first two rows appear
60. **HNSW saves computation, and loses a neighbour when the greedy descent stalls before reaching it. IVFPQ saves both, and loses a neighbour when either of the first two things happens.**
   ▸ the last two rows appear
61. **None of them can tell us what they missed. Recall is measurable only against exhaustive ground truth, which is why we compute it once, on a sample, instead of trusting a default.**
   ▸ an index returning ten results; a question mark over the ones it missed
62. **Let's stop and think: a teammate says that their HNSW index is fast, and reports no recall number. What do we ask for, and what is that number measured against?**
   ▸ pause card
63. **We ask for recall at ten, measured against exhaustive search on a few hundred queries, at a stated setting of ef-search. That one habit, build the exact answer for a few hundred queries and tune the index against it, is the whole of index selection.**
   ▸ the exact answers for 300 queries as a reference column; the index tuned against it
64. **So much for the algorithms. But an index answers one question only: which vectors are closest. In part one we ask what a working system needs besides that.**
## Part 1 — Vector databases in practice
▸ part card "Part 1 · Vector databases in practice"

### Section 11 — Why do we need a database, not just an index?
65. **An index answers one question: which vectors are closest? A working system needs several more, and none of them is about geometry.**
   ▸ one box "which vectors are closest?" and four question marks waiting around it
66. **First: which provision was that? A vector has no text. Something must map an index position back to regulation four of the Working Time Regulations, and its wording. In our corpus that is the fourth record, at index position three, counting from zero.**
   ▸ position 3 of the index -> the card of WTR 4 (title and text from the UK corpus)
67. **Second: only search the Working Time Regulations. Retrieval is nearly always filtered by something: a law, a part, a date. That is a predicate, not a distance.**
   ▸ a law-or-part filter chip on the query
68. **Third: the corpus changes. An amended article must be re-embedded and replaced without rebuilding everything, and without a window in which it is missing. Fourth: a restart. An in-memory index disappears, and rebuilding a billion vectors is not a recovery plan.**
   ▸ an article replaced in place; a server restart wiping a memory-only index
69. **So a vector database is an ANN index plus the things around it that make it a system. Payload storage: the vector travels with its metadata. Filtered search: a predicate evaluated together with the similarity search, not after it.**
   ▸ the definition card; the payload {article_id, code, part, text} returned with a hit (from the real record of WTR 4)
70. **Mutability: insert, update and delete against a live index, which stays queryable throughout. And durability and scale: persistence, replication for availability, sharding for size.**
   ▸ the last two capabilities join the card
71. **FAISS is an index library, not a database. It gives us the first capability of part zero, and none of these four.**
   ▸ FAISS shown as one box against the four capabilities, all unchecked

### Section 12 — Four deployment shapes
72. **There are four shapes a vector database takes. The first is a library in our own process: FAISS, or hnswlib. There is no server and no network hop, and no durability or filtering unless we write it. That is right for a benchmark harness.**
   ▸ a box inside our process
73. **The second is an extension to a database we already run. The pgvector extension makes vectors a column type in PostgreSQL, so they sit in an ordinary table beside our relational data, with SQL, joins, transactions and our existing backups.**
   ▸ a PostgreSQL table with a vector column next to ordinary columns
74. **The third is a dedicated open-source engine: Qdrant or Weaviate. They are purpose-built for vectors, and can be self-hosted or offered as a managed service.**
   ▸ a separate server box beside our code
75. **The fourth is a managed service: Pinecone runs the infrastructure for us, and we do not operate the cluster.**
   ▸ a cloud box with an API arrow
76. **One warning, though. Index support, filtering semantics and pricing in this space change faster than any slide. We treat these as architectural shapes, and we check the current documentation before committing a project to one.**
   ▸ the four shapes with a "check the docs" caution tag

### Section 13 — Why metadata filtering is harder than it looks
77. **Take the query "nearest ten provisions in the Working Time Regulations". It looks like one query, but there are three ways to run it, and two of them are traps.**
   ▸ the query slip and three lanes appearing
78. **The first is post-filtering: search, then discard. We ask the index for its top ten, and keep only the matches. The second is pre-filtering: restrict, then search. We select the matching ids first, and scan only those.**
   ▸ lane 1: ANN top-10 -> keep matches; lane 2: select ids -> exact scan
79. **The third is filtered search: one traversal. We walk the index, accept only matching nodes, and continue until we have ten.**
   ▸ lane 3: walk the index -> accept only matches -> continue
80. **Let's put numbers on it. Suppose the filter keeps five percent of the corpus, and we want ten results. Post-filtering takes the top ten and drops the non-matches, so on average ten times nought point nought five, half a result, survives. We asked for ten and will usually get zero or one.**
   ▸ ten cards, five percent of them green, the rest dropped; "0.5 left"
81. **We can over-fetch: ask for two hundred, and about ten survive. But the moment a user picks a narrower code, the trick silently breaks again.**
   ▸ 200 x 0.05 = 10; then a narrower filter: 200 x 0.01 = 2
82. **Pre-filtering is correct. At five percent of seven thousand three hundred sixty-eight articles, that is three hundred sixty-eight vectors, trivial to scan. But at five percent of a billion, it is fifty million, and we have re-created the problem that part zero solved.**
   ▸ 5% of 7,368 = 368 as a tiny block; 5% of 10^9 = 50,000,000 as a huge one
83. **Filtered search traverses the graph but admits only matching nodes as candidates. The catch is that HNSW's connectivity assumed that all nodes were present. As the filter narrows, the surviving subgraph fragments, and recall falls.**
   ▸ a graph with non-matching nodes greyed out; the remaining nodes lose their links, islands appear
84. **Our own corpus already has such filters. Regulation 4 sits in Part II, on rights and obligations concerning working time, which holds twenty-six of the one hundred eighteen provisions: about twenty-two percent. The whole of the Working Time Regulations holds sixty-four, about fifty-four percent.**
   ▸ the real part of WTR 4 and the whole law as filters: their provision counts and shares of the 118, from the corpus; REC R3 note: no filtered query is recorded yet
85. **Ten times that share is what a post-filter keeps from the top ten: for this part, about two results, and to expect ten we would have to fetch about forty-five.**
   ▸ 10 x 22% = 2.2; 10 / 22% = 45
86. **Let's stop and think: a filter keeps one percent of the corpus. Of the top ten that the index returns, how many survive a post-filter, and how far must we over-fetch to expect ten?**
   ▸ pause card
87. **Ten times nought point nought one is a tenth of a result, so a post-filter almost always returns nothing. To expect ten survivors we would have to fetch a thousand. The narrower the filter, the worse the trap.**
   ▸ 10 x 0.01 = 0.1; 10 / 0.01 = 1,000

### Section 14 — Why filtering has no universal answer
88. **The right strategy depends on selectivity, and selectivity is a property of the query, not of the system.**
   ▸ a number line from "keeps almost nothing" to "keeps almost everything"
89. **When the filter is very selective, a single article or one chapter, we pre-filter. The candidate set is small enough to scan exactly, and we get recall one for free.**
   ▸ the left zone lit: pre-filter, recall 1.0
90. **When it is barely selective, documents from this decade, we post-filter with a modest over-fetch. Almost everything passes, so little is wasted.**
   ▸ the right zone lit: post-filter
91. **In between, which is most real queries, we use filtered search, and we must measure the recall it gives, because this is the regime in which it degrades.**
   ▸ the middle zone lit: filtered search, a warning mark: measure recall
92. **The practical move is to estimate selectivity from stored counts at query time, and pick a strategy per query. Systems that do this well are doing query planning, which is exactly what a database has always been for.**
   ▸ a planner box reading counts and routing the query to one of three lanes

### Section 15 — Why graph indexes resist deletion
93. **Inserting into HNSW is natural. The construction algorithm is repeated insertion, so a new article joins at its own level and links to its neighbours.**
   ▸ a new node joins the graph with links
94. **Deleting is not. A node is also a route: other nodes reach their neighbours by passing through it. Removing it can disconnect parts of the graph that had nothing to do with the deleted vector.**
   ▸ a graph; removing the middle node cuts it in two
95. **The standard workaround is a tombstone. We mark the node deleted, keep it as a stepping stone, and filter it from the results. It is correct, but the index keeps growing, and search keeps paying for vectors that nobody can see.**
   ▸ the node greyed with a cross: still a stepping stone, hidden from results
96. **Hence periodic compaction: rebuild the index from the live vectors and swap it in. An amended article is not a rare event in legislation, so a capstone team that plans no rebuild path has a design gap, not a bug.**
   ▸ old index -> rebuild from live vectors -> swap

### Section 16 — Sharding and replication
97. **Replication copies a shard to several nodes. It buys availability and read throughput, but it does not help a corpus that does not fit on one node.**
   ▸ one shard copied three times
98. **Sharding splits the corpus across nodes. Each shard searches its own slice, and a coordinator merges the per-shard top k into a global top k.**
   ▸ three shards each returning their top 3; the coordinator merging them
99. **That merge is only correct because top k is decomposable: the global best k must be among the per-shard best k. Recall, however, is not preserved. Each shard's ANN search has its own recall, and a true neighbour missed locally is missed globally.**
   ▸ a true neighbour lost inside one shard, the coordinator never seeing it
100. **So here is a consequence worth remembering: sharding a corpus lowers end-to-end recall even with every parameter unchanged. We re-measure after we shard.**
   ▸ the words "re-measure after you shard" on the recall dial

### Section 17 — Choosing an index
101. **Now we can read the table that summarises the lecture. Below thirty-three thousand vectors: an exact scan, because it already takes ten milliseconds or less and recall one is free. Between thirty-three thousand and ten million: HNSW, with the best recall per millisecond, while memory still fits.**
   ▸ the table of four rows, the first two appear: corpus, index, why
102. **Above ten million vectors, when memory is the binding constraint: IVFPQ, because compression is the lever that addresses it. And above a hundred million: IVFPQ, sharded, because no single node holds it.**
   ▸ the last two rows appear
103. **We read the table by what runs out first. Below thirty-three thousand, nothing is scarce. In the middle, time is scarce and memory is not. Past ten million, memory becomes scarce, and product quantization is the only lever that addresses it.**
   ▸ a resource bar per row: what runs out first
104. **And every row assumes that we measured recall against exhaustive ground truth on a query sample. Without that number, the choice is a preference, not a decision.**
   ▸ a recall number stamped on each row
105. **Let's stop and think: which index do we choose for a corpus of twenty thousand vectors, for one of two million, and for one of two hundred million?**
106. **Twenty thousand: an exact scan. Two million: HNSW. Two hundred million: IVFPQ, sharded. Each answer is the row of the table that names the resource running out first.**
   ▸ pause card

### Section 18 — Why this matters: Sprint 2
107. **Sprint two is scored as recall at k on the retrieval stack, against the Sprint one baseline. This lecture contributes exactly one honest sentence to that report.**
   ▸ the sprint timeline, Sprint 2 highlighted
108. **At seven thousand three hundred sixty-eight articles, that sentence is: we scan exhaustively, so retrieval recall is one, and every point we lose is lost in chunking or embedding. That is a strong result, not an admission, because it isolates the two components that actually move the score.**
   ▸ the sentence on a card; the pipeline chunking -> embedding -> scan with the scan's recall fixed at 1.0
109. **Sentence-level chunking crosses the line. Nine hundred seventy-one thousand words, at roughly twenty words per sentence, is about forty-eight thousand five hundred fifty vectors: about fifteen milliseconds per exact scan, an estimate from the measured rate, and above our ten-millisecond line. Whether that forces an index depends on the latency budget.**
   ▸ 971,000 / 20 = 48,550 against the 33,000 line; about 15 ms (an estimate)
110. **The larger lex.uz variant in the project spec has fifty-four thousand one hundred seventy-three article rows, seven point four times this corpus: about sixteen milliseconds by the same estimate. That is where an index starts to earn its place. And the filter discussion earns its place in any case: "search only one law" is a real query shape, and post-filtering it silently returns too few articles.**
   ▸ 54,173 / 7,368 = 7.4; about 16 ms; the filter query shape; REC R4 note: the recall at k table against the Sprint 1 baseline is not recorded yet
## Closing
111. **With this we finish our seventh lecture. In part zero we saw that exact search costs n times d and is genuinely fine below about thirty-three thousand vectors. IVF skips cells to save computation, product quantization compresses subspaces to save memory, and HNSW walks a layered proximity graph in about log n hops. Each loses recall in a different, nameable way, and HNSW's layers are geometric because m-l equal to one over the natural log of m keeps one node in m.**
   ▸ recap rows: exact scan below 33,000; IVF / PQ / HNSW with where each loses recall; geometric layers
112. **In part one we saw that a vector database is the index plus payloads, filtering, mutability and durability. Filtering interacts badly with approximation, and the right strategy depends on selectivity. And recall is measurable only against exhaustive ground truth: we compute it once, on a sample, and never inherit a default.**
   ▸ recap rows: four capabilities; three filter strategies by selectivity; recall against ground truth
113. **The reading for this lecture is Malkov and Yashunin on HNSW, Jégou and colleagues on product quantization, Guo and colleagues on anisotropic quantization, and Johnson and colleagues on FAISS. In the next lecture we ask whether any of this works: trajectory-level evaluation, prompt injection, and the sandbox. See you!**
   ▸ closing card "Lecture 8" and the reading list
