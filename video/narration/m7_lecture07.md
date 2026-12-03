# Module 7, Lecture 7 — Vector databases and ANN search — video narration (stage 2, Uzbek draft)

**Stage 2: the Uzbek narration, the scenes, the tested numbers and the labels.** The Uzbek (the bold line of every numbered
item and every section title) is a draft written 2026-11-13 by Opus with the `uzbek-narration` skill and a reviewer pass, on the shared
Lectures 4-8 glossary; terms still awaiting the instructor's decision use the proposed form. No line is approved: the instructor approves every
line before the final video (draft builds carry QORALAMA). The italic English line under each Uzbek line is the Labor Code wording, the gloss. The file is bilingual and `lecture_kit.parse` needs at least one character
between the asterisks, so an empty bold line would drop out of the scene's line table. Part titles and cards are labels (`narration/labels.yaml`).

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
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning yettinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada har bir moddani vektorga aylantirdik. Koʻrdikki, embedding, yaʼni vektor tasvir, kalit soʻzlar boʻyicha qidiruv topa olmaydigan boshqacha ifodani topadi, embedding modellari kontrastiv usulda oʻqitiladi, gibrid qidirib topish esa odatiy tanlov hisoblanadi.**
   *Hello, dear friends, and welcome to the seventh lecture of module seven. In the last lecture we turned every article into a vector. We saw that an embedding finds a paraphrase that keyword search cannot, that embedding models are trained contrastively, and that hybrid retrieval is the default.*
1. **Oʻtgan maʼruza bir vaʼda bilan yakunlangan edi: bu vektorlarning million donasi orasidan millisekundlarda qidira olmagunimizcha, ulardan hech qanday foyda yoʻq. Bugun shu vaʼdani bajaramiz. Nolinchi qismda taqribiy indekslarni quramiz: ay-vi-ef, koʻpaytmali kvantlash va eych-en-es-dablyu. Birinchi qismda esa indeksni berilganlar bazasi ichiga joylaymiz va haqiqiy tizimga uning atrofida yana nimalar kerak boʻlishini koʻrib chiqamiz.**
   *The last lecture ended with a promise: those vectors are useless until we can search a million of them in milliseconds. Today we keep that promise. In part zero we build the approximate indexes: IVF, product quantization and HNSW. In part one we put an index inside a database, and ask what a real system needs around it.*
   ▸ Lecture 6 closing card "search a million vectors in milliseconds" -> a corpus of dots with a query dot -> the two parts as chips: the index algorithms / the database around them
## Part 0 — Taqribiy eng yaqin qoʻshni qidiruvi
▸ part card "Part 0 · Approximate nearest neighbour search"

### 1-boʻlim · Section 1 — Nega aniq qidiruv juda sekin? · Why is exact search too slow?
2. **Avval qayerda turganimizni eslab olaylik. Mehnat kodeksining har bir moddasi endi bir ming yigirma toʻrtta sondan iborat vektor, savol ham vektor. Eng yaqin modda — bu vektori savol vektori bilan eng katta skalyar koʻpaytmani beradigan modda.**
   *First let's recall where we stand. Every article of the Labor Code is now a vector of one thousand twenty-four numbers, and a question is a vector too. The closest article is the one whose vector has the highest dot product with the question.*
   ▸ a question vector beside a column of article vectors; a dot product between them
3. **Uni aniq topish uchun shu skalyar koʻpaytmani saqlangan har bir vektor bilan hisoblaymiz. Har biri di ta sondan iborat en ta vektor boʻlsa, bitta soʻrov uchun en karra di ta koʻpaytirish bajariladi. Xarajat en ga chiziqli bogʻliq boʻlib, uni toʻliq oldindan aytib berish mumkin.**
   *To find it exactly, we compute that dot product against every stored vector. With n vectors of d numbers each, that is n times d multiplications for a single query. The cost is linear in n, and it is entirely predictable.*
   ▸ the formula N times D; the query sweeping down the whole column
4. **Slayddagi oʻlchovlar buni koʻrsatib turibdi. Ular noutbukning bitta yadrosida, float oʻttiz ikki formatida, di bir ming yigirma toʻrtga teng boʻlganda olingan: yetti ming uch yuz oltmish sakkizta vektor uchun taxminan ikki millisekund, yuz ming vektor uchun oʻttiz millisekund, bir million vektor uchun esa uch yuz millisekundga yaqin.**
   *The slide's measurements show it, on one laptop core in float32 with d equal to one thousand twenty-four: about two milliseconds for seven thousand three hundred sixty-eight vectors, thirty milliseconds for a hundred thousand, and close to three hundred milliseconds for a million.*
   ▸ three horizontal bars of 2, 30 and 300 milliseconds, each with its measured time
5. **Kodda hech qanday xato yoʻq. Oʻn marta katta korpus oʻn marta qimmatga tushadi: oʻttiz millisekundga qarshi uch yuz millisekund. Demak, yutib olish mumkin boʻlgan doimiy koeffitsiyent qolmagan. Mana shu masshtab devori deb ataladi.**
   *Nothing is wrong with the code. A corpus ten times larger costs ten times more, thirty milliseconds against three hundred, so there is no constant factor left to win. This is the scale wall.*
   ▸ the 100,000 bar and the 1,000,000 bar side by side: ten times the vectors, ten times the time; the words "scale wall"
6. **Qanchalik tez boʻlsa yetarli ekani javob vaqti chegarasiga bogʻliq. Rasmda oʻn millisekundda chiziq tortilgan. Bu oʻlchovlardagi tezlikda, yaʼni har bir vektorga mikrosekundning oʻndan uch qismi sarflanganda, oʻn millisekund taxminan oʻttiz uch ming vektorda kesib oʻtiladi. Chegara torroq boʻlsa, bu son kamayadi, hisob-kitob esa oʻsha-oʻsha qoladi.**
   *How fast is fast enough depends on a budget. The figure draws a line at ten milliseconds. At the rate of these measurements, about three tenths of a microsecond per vector, ten milliseconds is crossed at about thirty-three thousand vectors. A tighter budget moves that number down, and the arithmetic stays the same.*
   ▸ the budget line at 10 ms on the bars; the crossing marked on the size axis (from the measured rate, as on the slide)
7. **Demak, butun maʼruzaning savoli quyidagicha: en tadan ancha kam vektorni koʻrib chiqib, baribir toʻgʻri vektorlarni qaytara olamizmi? Buni sinab koʻrishdan oldin, keling, bizning korpusimizda umuman shu muammo bor yoki yoʻqligini tekshirib koʻraylik.**
   *So the question for the whole lecture is this: can we look at far fewer than n vectors, and still return the right ones? Before we try, let's check whether our own corpus has this problem at all.*

### 2-boʻlim · Section 2 — Misol: bizning korpusimizga indeks kerak emas · Worked example: our corpus does not need an index
8. **Kurs loyihasining korpusida yetti ming uch yuz oltmish sakkizta modda bor. Bir ming yigirma toʻrt oʻlchamda, float oʻttiz ikki formatida bu yetti ming uch yuz oltmish sakkizni bir ming yigirma toʻrtga va toʻrt baytga koʻpaytirganimizga teng, yaʼni oʻttiz butun oʻndan ikki megabayt. Bu har qanday noutbukning xotirasiga sigʻadi.**
   *The course project's corpus has seven thousand three hundred sixty-eight articles. At one thousand twenty-four dimensions in float32, that is seven thousand three hundred sixty-eight times one thousand twenty-four times four bytes: thirty point two megabytes. It fits in the memory of any laptop.*
   ▸ the product written out, then 30.2 MB as a small block inside a laptop-RAM frame
9. **Sinf agentimizning korpusi bundan ham kichik: Mehnat kodeksining besh yuz sakson bitta moddasi, yaʼni ikki butun oʻndan toʻrt megabayt.**
   *The class agent's corpus is smaller still: five hundred eighty-one articles of the Labor Code, two point four megabytes.*
   ▸ the 581 articles of the Labor Code as one slim block next to the 30.2 MB one; REC R1 note: no embedding of the class agent's articles is recorded yet
10. **Loyiha korpusini toʻliq koʻrib chiqish taxminan ikki millisekundda javob beradi, toʻliqlik esa usulning oʻzidan kelib chiqib aynan birga teng boʻladi. Bu yerda hech qanday taqribiylik yoʻq, demak, yoʻqotadigan narsa ham yoʻq.**
   *A brute-force scan of the project's corpus answers in roughly two milliseconds, with recall exactly one by construction. There is no approximation, so there is nothing to lose.*
   ▸ the 2 ms bar with a recall dial reading 1.000
11. **Xuddi shu vektorlar ustiga qurilgan eych-en-es-dablyu indeksi millisekundning oʻndan uch qismida javob berishi mumkin. Biz bir butun oʻndan yetti millisekund yutgan boʻlardik, buning evaziga esa indeks qurish qadami, qoʻshimcha bogʻliqlik va birdan past toʻliqlik bilan toʻlagan boʻlardik.**
   *An HNSW index over the same vectors might answer in three tenths of a millisecond. We would have bought one point seven milliseconds, and paid for it with a build step, a dependency, and a recall below one.*
   ▸ the 2 ms bar and a 0.3 ms bar; the gap of 1.7 ms against a price tag: build step, dependency, recall below 1
12. **Amaliy qoida shunday: taxminan oʻttiz uch ming vektordan kam boʻlsa, yaʼni biz hozirgina hisoblagan chegaradan past boʻlsa, hammasini koʻrib chiqamiz. Bu maʼruza esa bir milliondan bir milliardgacha vektor haqida, u yerda bunday yoʻl endi mumkin boʻlmay qoladi. Yetti ming vektorli korpusda eych-en-es-dablyu ishlatish esa javob vaqtida hech qanday yutuq bermasdan, toʻliqlikni yoʻqotishga olib keladi. Qachon indekslamaslik kerakligini bilish ham indekslashni bilishning bir qismidir.**
   *The rule of thumb: below roughly thirty-three thousand vectors, the line we just computed, scan exhaustively. This lecture is about a million to a billion vectors, where that stops being an option. And reaching for HNSW on a seven-thousand-vector corpus adds a recall loss for no latency gain. Knowing when not to index is part of knowing how to index.*
   ▸ a number line with 33,000 marked: "scan" on the left, "index" on the right; our two corpora far left
13. **Keling, toʻxtab oʻylab koʻraylik: sinf agentimizda besh yuz sakson bitta modda bor, loyiha jamoasida esa yetti ming uch yuz oltmish sakkizta modda. Ulardan qaysi biriga indeks kerak, va ular amaliy qoidadan qanchalik uzoqda?**
   *Let's stop and think: our class agent has five hundred eighty-one articles, and a project team has seven thousand three hundred sixty-eight. Which of them needs an index, and how far are they from the rule of thumb?*
   ▸ pause card
14. **Hech biriga kerak emas. Oʻttiz uch ming sinf agentimiz korpusidan taxminan ellik yetti marta, loyiha korpusidan esa taxminan toʻrt yarim marta katta. Biz hammasini koʻrib chiqamiz, kuchimizni esa ball haqiqatan oʻzgaradigan joyga sarflaymiz.**
   *Neither of them does. Thirty-three thousand is about fifty-seven times our class agent's corpus, and about four and a half times the project's. We scan, and we spend our effort where the score actually moves.*

### 3-boʻlim · Section 3 — Eng yaqin qoʻshnilar: aniq va taqribiy · Nearest neighbours, exactly and approximately
15. **Keling, butun maʼruza davomida ishlatiladigan uchta atamani aniqlab olaylik. Aniq key ta eng yaqin qoʻshni qidiruvi soʻrovga oʻxshashligi eng yuqori boʻlgan key ta saqlangan vektorni qaytaradi. Bizning holatimizda bu embeddinglari haftalik ish vaqtining eng koʻp miqdori haqidagi savolga eng yaqin boʻlgan oʻnta modda demakdir.**
   *Let's fix three words that the whole lecture uses. Exact k nearest neighbours returns the k stored vectors with the highest similarity to the query. Here, that means the ten articles whose embeddings are closest to the question about the maximum weekly working time.*
   ▸ the question slip, and ten article cards ranked beneath it
16. **Taqribiy eng yaqin qoʻshnilar qidiruvi esa en tadan ancha kam nomzodni koʻrib chiqib, ehtimol aynan oʻshalar boʻlgan key ta vektorni qaytaradi.**
   *Approximate nearest neighbours, or ANN, returns k vectors that are probably those, having examined far fewer than n candidates.*
   ▸ the same ten cards, but only a small highlighted part of the column examined
17. **Va nihoyat, key dagi toʻliqlik — bu key ta haqiqiy qoʻshnidan indeks haqiqatan qaytarganlarining ulushi. Oʻndagi toʻliqlik nol butun oʻndan toʻqqizga teng boʻlsa, bu oʻnta toʻgʻri moddadan toʻqqiztasi qaytganini, bittasi esa tushib qolganini bildiradi.**
   *And recall at k is the fraction of the k true neighbours that the index actually returned. A recall at ten of nought point nine means that nine of the ten correct articles came back, and one was missed.*
   ▸ ten slots: nine ticks and one cross; the formula recall@10 = 0.9
18. **Bu maʼruzadagi har bir indeks bir xil uchta resurs orasida murosa qiladi: toʻliqlik, javob vaqti va xotira. Ulardan ikkitasini tanlay olamiz. Biz uchratadigan har bir usul toʻliqlikdan oʻziga xos tarzda voz kechadi, va biz buning aynan qayerda sodir boʻlishini nomma-nom aytib beramiz.**
   *Every index in this lecture trades among the same three resources: recall, latency and memory. We may pick two. Each method we meet gives up recall in its own way, and we will name exactly where.*
   ▸ a triangle with the three corners named; the words "pick two"

### 4-boʻlim · Section 4 — IVF: faqat yaqin kataklarga qaraymiz · IVF: only look in the nearby cells
19. **Birinchi gʻoya — ay-vi-ef, yaʼni teskari fayl. Korpusni bir marta key-oʻrtachalar usuli bilan en-list ta katakka klasterlaymiz, va har bir vektor oʻziga eng yaqin markaz, yaʼni sentroid ostiga yoziladi.**
   *The first idea is IVF, the inverted file. We cluster the corpus once with k-means into n-list cells, and every vector is filed under its nearest centroid.*
   ▸ a field of dots divided into six cells, a centroid in each
20. **Soʻrov kelganda, soʻrovga eng yaqin markazlarni topamiz va faqat ular ostiga yozilgan vektorlarni koʻrib chiqamiz. En-prob sozlamasi nechta katakni ochishimizni belgilaydi.**
   *At query time we find the centroids nearest to the query, and scan only the vectors filed under them. The setting n-probe says how many cells we open.*
   ▸ the query dot; the nearest cells shaded as probed, the second probe lighter
21. **Toʻliqlik aynan bitta yoʻl bilan yoʻqoladi: haqiqiy qoʻshni biz ochmagan katakda turgan boʻladi. Katak chegarasiga yaqin turgan qoʻshni chegaraning narigi tomoniga yozilib qoladi, biz esa u yerga hech qachon qaramaymiz.**
   *Recall is lost in exactly one way: a true neighbour sits in a cell we did not open. A neighbour near a cell boundary is filed on the far side, and we never look there.*
   ▸ a true neighbour on the other side of the boundary, flagged as missed
22. **Nechta katak olamiz va qancha ish qilamiz? Keng tarqalgan evristikaga koʻra en-list taxminan en ning kvadrat ildiziga teng olinadi, shunda har bir katakda ham taxminan en ning kvadrat ildizicha vektor boʻladi. Bir million vektorda bu har birida bir mingtadan vektor boʻlgan bir ming katak demakdir.**
   *How many cells, and how much work? A common heuristic sets n-list to about the square root of n, so each cell holds about the square root of n vectors. At a million vectors, that is one thousand cells of one thousand vectors each.*
   ▸ N = 1,000,000 -> nlist = 1,000 -> 1,000 per cell
23. **Soʻrovning narxi dagʻal qadam bilan koʻrib chiqishning yigʻindisiga teng, yaʼni en-list qoʻshuv en-prob karra en ning en-list ga nisbati ta masofa hisoblash. En-prob sakkizga teng boʻlsa, bu bir ming qoʻshuv sakkiz ming, yaʼni bir million oʻrniga toʻqqiz ming masofa hisoblash boʻladi. Bu taxminan bir yuz oʻn marta kam.**
   *A query costs the coarse step plus the scan: n-list, plus n-probe times n over n-list, distance computations. With n-probe equal to eight, that is one thousand plus eight thousand, nine thousand, instead of a million. About one hundred ten times fewer.*
   ▸ the sum 1,000 + 8 x 1,000 = 9,000 against a bar of 1,000,000; the ratio about 110x
24. **Xotira jihatidan esa hech qanday xarajat yoʻq. Ay-vi-ef oʻsha vektorlarning oʻzini saqlaydi, faqat ularni guruhlab, ustiga en-list ta markazni qoʻshadi. U javob vaqtini faqat toʻliqlik hisobiga sotib oladi, en-prob ni oshirish esa chegaradagi qoʻshnilarni qayta topib beradi, biroq tejalgan ishning bir qismidan voz kechishga toʻgʻri keladi.**
   *The memory cost is none. IVF stores the same vectors, only grouped, plus n-list centroids. It buys latency with recall alone, and raising n-probe recovers the neighbours at the boundary while giving back part of the saving.*
   ▸ the same dots, now regrouped; a dial n-probe turning up: recall up, saving down
25. **Keling, toʻxtab oʻylab koʻraylik: bir million vektor, bir ming katak va en-prob oʻn oltiga teng boʻlsa, bitta soʻrov nechta masofa hisoblashni talab qiladi, va bu aniq koʻrib chiqishdan necha marta kam?**
   *Let's stop and think: with a million vectors, one thousand cells and n-probe equal to sixteen, how many distance computations does a query cost, and how many times fewer is that than the exact scan?*
   ▸ pause card
26. **Bir ming qoʻshuv oʻn olti karra bir ming: oʻn yetti ming masofa hisoblash, yaʼni taxminan ellik toʻqqiz marta kam. En-prob ni ikki baravar oshirish tejashni taxminan bir yuz oʻn bir martadan ellik toʻqqiz martaga tushirdi, va bu qoʻshimcha toʻliqlikning narxidir.**
   *One thousand plus sixteen times one thousand: seventeen thousand distance computations, about fifty-nine times fewer. Doubling n-probe took the saving from about one hundred eleven to fifty-nine, and that is the price of the extra recall.*
   ▸ the two sums side by side with their savings

### 5-boʻlim · Section 5 — Koʻpaytmali kvantlash: oltmish toʻrt baytlik vektor · Product quantization: a vector in sixty-four bytes
27. **Ay-vi-ef hisoblashni tejaydi, lekin har bir vektorni toʻliq kenglikda saqlaydi. Bir milliard vektorda bu baribir juda katta xotira demakdir. Koʻpaytmali kvantlash esa aynan xotirani kamaytirishga qaratilgan.**
   *IVF saves computation, but it stores every vector at full width. At a billion vectors that is still far too much memory. Product quantization attacks the memory.*
   ▸ a stack of full-width vectors against a memory-size bar
28. **Har bir vektorni em ta qism-vektorga boʻlamiz. Di bir ming yigirma toʻrtga, em esa oltmish toʻrtga teng boʻlsa, har bir qism oʻn olti oʻlchamli boʻladi.**
   *We split each vector into m subvectors. With d equal to one thousand twenty-four and m equal to sixty-four, every piece has sixteen dimensions.*
   ▸ one long vector cut into 64 pieces, the first three and the last drawn, each marked 16 dims
29. **Har bir qism-fazoning ichida ikki yuz ellik oltita markazli key-oʻrtachalar usulini ishlatamiz: bu kodlar jadvali deb ataladi. Keyin har bir qism qaysi markazga tushganini saqlaymiz, xolos. Har bir qism uchun bir bayt yetadi, chunki ikki yuz ellik olti xil qiymat bitta baytga sigʻadi.**
   *Inside each subspace we run k-means with two hundred fifty-six centroids: a codebook. And we store only which centroid each piece landed on. One byte per piece, because two hundred fifty-six values fit in one byte.*
   ▸ each piece maps to its own codebook, then to a one-byte code (0x2A, 0xB1, 0x07 ...)
30. **Shunday qilib, avval toʻrt ming toʻqson olti bayt egallagan vektor endi oltmish toʻrt bayt egallaydi, yaʼni oltmish toʻrt marta kichik. Bir milliard vektorda toʻrt ming toʻqson olti gigabayt oltmish toʻrt gigabaytga aylanadi.**
   *So a vector that took four thousand ninety-six bytes now takes sixty-four: sixty-four times smaller. At a billion vectors, four thousand ninety-six gigabytes become sixty-four.*
   ▸ 4,096 bytes -> 64 bytes; then 4,096 GB -> 64 GB at 10^9 vectors
31. **Kodlar jadvallarining oʻzi esa tekin. Oltmish toʻrtta qism-fazoni ikki yuz ellik oltita markazga, oʻn olti oʻlchamga va toʻrt baytga koʻpaytirsak, bir mebibayt chiqadi, va bu butun korpus uchun bir marta saqlanadi.**
   *The codebooks themselves are free. Sixty-four subspaces times two hundred fifty-six centroids times sixteen dimensions times four bytes is one mebibyte, once, for the whole corpus.*
   ▸ the product written out, ending in 1 MiB
32. **Tezlik oldindan hisoblangan jadvaldan keladi. Soʻrovning har bir qism-fazodagi barcha ikki yuz ellik oltita markazga oʻxshashligini oldindan hisoblab qoʻyamiz: bu oltmish toʻrtga ikki yuz ellik oltilik jadval boʻlib, oltmish toʻrt kilobayt joy egallaydi va keshda turishi uchun yetarlicha kichik. Shundan keyin har bir saqlangan vektor uchun oltmish toʻrt marta jadvaldan olish va qoʻshish kifoya qiladi, koʻpaytirish esa umuman kerak boʻlmaydi.**
   *Speed comes from a lookup table. We compute the query's similarity to all two hundred fifty-six centroids of each subspace up front: a sixty-four by two hundred fifty-six table, sixty-four kilobytes, small enough to stay in cache. Every stored vector then costs sixty-four lookups and additions, and no multiplications at all.*
   ▸ the 64 x 256 table; a stored code reading its 64 entries and summing them
33. **Toʻliqlik qayerda yoʻqoladi? Endi saqlangan vektor — bu uning markazi. Bir xil kodga kvantlangan ikkita moddani bir-biridan ajratib boʻlmaydi, va bu xato doimiy boʻlib qoladi.**
   *Where does recall go? The stored vector is its centroid now. Two articles quantized to the same code are indistinguishable, and that error is permanent.*
   ▸ two different articles falling onto one code, marked identical

### 6-boʻlim · Section 6 — Toʻliqlik va ish hajmi orasidagi murosa: oʻlchovlar · The recall and work trade-off, measured
34. **Endi slayddagidek oʻlchab koʻraylik: yigirma ming sintetik klasterlangan vektor, uch yuzta soʻrov, va toʻliq qidiruv bilan topilgan haqiqiy qoʻshnilar. Slayddagi rasm ham aynan shu sonlarni beradigan kod bilan chizilgan.**
   *Now let's measure, as the slide does: twenty thousand synthetic clustered vectors, three hundred queries, and the true neighbours from the exhaustive search. The figure on the slide is drawn by the same code that gives us these numbers.*
   ▸ the setup as three tags: 20,000 vectors, 300 queries, exhaustive ground truth; the dashed "synthetic data" frame
35. **En-prob birga teng boʻlganda ay-vi-ef korpusning nol butun oʻndan olti foizini koʻrib chiqadi va haqiqiy eng yaqin oʻnta qoʻshnining atigi yigirma besh foizini topadi. En-prob oʻn olti boʻlganda esa u korpusning oʻn bir foizini koʻrib chiqib, toʻqson toʻrt foizini topadi.**
   *IVF with n-probe equal to one scans nought point six percent of the corpus and recovers only twenty-five percent of the true top ten. With n-probe sixteen it scans eleven percent and recovers ninety-four percent.*
   ▸ the IVF curve of recall against the percentage of the corpus scanned, two points highlighted with the slide's values
36. **Koʻpaytmali kvantlashning oʻzi bundan ham yomon: oʻttiz ikki marta siqishda u taxminan toʻrtdan birini topadi. Shuning uchun uni hech kim yolgʻiz ishlatmaydi. U qisqa roʻyxat tuzadi, keyin bu roʻyxatning ballari aniq vektorlar bilan qayta hisoblanadi.**
   *Product quantization alone is worse: at thirty-two times compression it recovers about a quarter. So nobody uses it alone. It produces a shortlist, which is then re-scored with the exact vectors.*
   ▸ the PQ-alone point low on the plot; an arrow: shortlist -> exact re-rank
37. **Korpusning ikki yarim foizini aniq qayta saralash haqiqiy qoʻshnilarning toʻqson besh foizini topadi, bunda kodlar xotiraning oʻttiz ikkidan bir qismini egallaydi. Biroq oʻsha qisqa roʻyxatning aniq vektorlari qayerdadir saqlanishi kerak, odatda sekinroq xotirada, va buni yodda tutishga arziydi.**
   *Re-ranking two and a half percent of the corpus exactly recovers ninety-five percent, with the codes at a thirty-second of the memory. The exact vectors of that shortlist have to be kept somewhere, usually on slower storage, and that is worth remembering.*
   ▸ the PQ plus re-rank curve joins the plot, its 2.5% point at 94%
38. **Keling, bu ikki egri chiziqni halol oʻqiylik. Ular teng sharoitdagi poyga emas. Koʻpaytmali kvantlashning arzon oʻtishi baribir har bir vektorga tegadi, u faqat har bir vektor hisobiga arzon. Ay-vi-ef esa vektorlarning koʻpchiligini umuman oʻtkazib yuboradi, lekin ularni toʻliq kenglikda saqlaydi.**
   *Let's read those two curves honestly. They are not a fair race. The cheap pass of PQ still touches every vector, it is only cheap per vector, while IVF skips most vectors entirely but stores them at full width.*
   ▸ two small icons: PQ touches every dot lightly; IVF skips most dots
39. **Demak, ular turli resurslarni almashtiradi. Koʻpaytmali kvantlash xotirani tejash uchun toʻliqlikni sarflaydi, ay-vi-ef esa hisoblashni tejash uchun toʻliqlikni sarflaydi. Amalda ikkalasi birlashadi: IVFPQ koʻpaytmali kvantlash kodlarini ay-vi-ef kataklariga joylaydi, shuning uchun kataklarning koʻpchiligini oʻtkazib yuboramiz, qolganlarini esa siqilgan holda saqlaymiz. Koʻpchilik bu birikma bilan birinchi marta Jonson va uning hamkasblari ikki ming oʻn toʻqqizinchi yilda yaratgan FAISS kutubxonasida tanishadi.**
   *So they trade different resources. PQ spends recall to save memory, and IVF spends recall to save computation. In practice the two compose: IVFPQ files PQ codes into IVF cells, so we skip most cells, and store the survivors compressed. FAISS, from Johnson and colleagues in twenty nineteen, is where most people first meet the combination.*
   ▸ the two labels, then IVFPQ as the two ideas stacked
40. **Bitta halol cheklovni ham aytib oʻtamiz: bu egri chiziqlarning shakli boshqa berilganlarga ham koʻchadi, lekin haqiqiy embeddinglardagi toʻliqlikning mutlaq qiymati boshqacha boʻladi. Sinf agentimizning oʻz moddalari embeddinglarida toʻliqlikni oʻlchash — bu hali biz yozib olishimiz kerak boʻlgan yozuv.**
   *One honest limit: the shape of these curves transfers, but absolute recall on real embeddings will differ. Measuring recall on the class agent's own article embeddings is a recording we still need.*
   ▸ the dashed "illustrative shape" frame around the curves; REC R2 note

### 7-boʻlim · Section 7 — HNSW: yaqinlik grafi ustidagi sakrovchi roʻyxat · HNSW: a skip list over a proximity graph
41. **Uchinchi usul — graf. Bu eych-en-es-dablyu, yaʼni ierarxik navigatsiyali kichik dunyo grafi boʻlib, uni Malkov va Yashunin taklif qilgan. Qirralari yaqin qoʻshnilarni bogʻlaydigan graf quramiz.**
   *The third method is a graph. HNSW, hierarchical navigable small world, from Malkov and Yashunin. We build a graph whose edges join near neighbours.*
   ▸ layer 0: a row of nodes joined to their near neighbours
42. **Keyin uning ustiga siyrakroq nusxalarini qatlam-qatlam joylaymiz. Nolinchi qatlamda barcha en ta tugun boʻladi, birinchi qatlamda taxminan en ning em ga nisbaticha, ikkinchi qatlamda esa taxminan en ning em kvadratga nisbaticha tugun boʻladi.**
   *Then we stack sparser copies above it. Layer zero holds all n nodes, layer one holds about n over m, layer two about n over m squared.*
   ▸ layers 1 and 2 appear above, with fewer nodes each; the labels all N, ~N/M, ~N/M^2
43. **Qidiruv eng yuqori qatlamdan boshlanadi va ochkoʻz usulda pastga qarab yuradi: har doim soʻrovga eng yaqin qoʻshniga oʻtadi, yaqinroq bora olmay qolganda esa bir qatlam pastga tushadi.**
   *Search enters at the top, walks greedily downhill, always moving to the neighbour closest to the query, and drops one layer when it can get no closer.*
   ▸ the path in orange: enter at layer 2, walk, descend, walk, descend, reach the neighbourhood of the query
44. **Bu yaqinlik grafi ustiga qoʻyilgan sakrovchi roʻyxatdir. Yuqori qatlamlar bekatlari kam boʻlgan tezkor yoʻlaklarga oʻxshaydi, pastki qatlam esa mahalliy koʻchalar xaritasidir.**
   *This is a skip list laid over a proximity graph. The upper layers are express lanes with few stops, and the bottom layer is the local street map.*
   ▸ the layers relabelled express lane / local map
45. **Lekin qaysi tugunlar yuqori qatlamlarda turadi? Bir million vektor uchun buni qoʻlda tanlay olmaymiz, demak, qandaydir qoida boʻlishi kerak.**
   *But which nodes get to live in the upper layers? We cannot choose by hand for a million vectors, so there must be a rule.*

### 8-boʻlim · Section 8 — Nega qatlamlar geometrik taqsimlanadi? · Why the layer assignment is geometric
46. **Har bir qoʻshilgan tugunga maksimal daraja beriladi: biz minus yu ning natural logarifmini em-el ga koʻpaytirib, natijaning butun qismini olamiz. Bu yerda yu noldan birgacha boʻlgan tekis taqsimotdan olinadi.**
   *Each inserted node is given a maximum level: the floor of minus the natural logarithm of u, times m-l, where u is drawn uniformly between zero and one.*
   ▸ l = floor(-ln(U) m_L); U ~ Uniform(0,1)
47. **Shunda daraja kamida jey boʻlishi ehtimolligi yu ning e ning minus jey ni em-el ga boʻlganimizdagi darajasidan katta boʻlmasligi ehtimolligiga teng, bu esa e ning minus jey ni em-el ga boʻlganimizdagi darajasiga teng.**
   *Then the probability that the level is at least j equals the probability that u is at most e to the minus j over m-l, which is e to the minus j over m-l.*
   ▸ the one-line derivation: P(l >= j) = P(U <= e^(-j/mL)) = e^(-j/mL)
48. **Em-el ni birni em ning natural logarifmiga boʻlganimizga teng qilib tanlaymiz. Shunda bu ifoda aynan em ning minus jey darajasiga teng boʻladi: har bir yuqoriroq qatlamda em ta tugundan bittasi qoladi. Qatlamlarning oʻlchamlari en, en ning em ga nisbati, en ning em kvadratga nisbati va hokazo boʻladi.**
   *We choose m-l equal to one over the natural log of m. Then this is exactly m to the minus j: each layer up keeps one node in m. The layer sizes are n, n over m, n over m squared, and so on.*
   ▸ m_L = 1/ln M; the result M^(-j); a pyramid of layer sizes
49. **Eng yuqori qatlamga en ni em ning minus jey darajasiga koʻpaytirganimiz taxminan birga teng boʻlganda yetamiz, yaʼni jey taxminan en ning em asosli logarifmiga teng. Em oʻn oltiga, en esa bir millionga teng boʻlsa, bu toʻrt butun yuzdan toʻqson sakkiz chiqadi: taxminan beshta qatlam, birinchi qatlamda esa oltmish ikki ming besh yuzta tugun.**
   *The top layer is reached when n times m to the minus j is about one, that is, j is about the logarithm of n to the base m. With m equal to sixteen and n equal to a million, that is four point nine eight: about five layers, with sixty-two thousand five hundred nodes on layer one.*
   ▸ the arithmetic with log base 16 of 10^6 = 4.98, and 1,000,000 / 16 = 62,500
50. **Buni tasodifiy sonlar olib tekshirib koʻrishimiz mumkin. Shu qoida bilan bir million marta daraja olamiz va har bir qatlamga nechta tugun yetib borishini sanaymiz. Sonlar har bir qadamda taxminan oʻn olti marta kamayadi, xuddi formula aytganidek.**
   *We can check this by drawing. We draw a million levels with this rule, and count how many nodes reach each layer. The counts fall by a factor of about sixteen at every step, just as the formula says.*
   ▸ a bar chart of the simulated node counts per layer, on a log scale, beside the formula's sizes
51. **Bu aynan sakrovchi roʻyxatning oʻzi. Har bir qatlam bekatlarning em dan bir qismigina qolgan tezkor yoʻlakdir, shuning uchun pastga tushish en ta solishtirish oʻrniga taxminan log en ta sakrash talab qiladi. Bu Malkov va Yashuninning ikki ming oʻn sakkizinchi yildagi natijasi.**
   *That is precisely a skip list. Each layer is an express lane with a fraction one over m of the stops, so the descent costs about log n hops instead of n comparisons. This is the result of Malkov and Yashunin, in twenty eighteen.*
   ▸ the skip list picture: express lane / local, hops O(log N) vs N comparisons

### 9-boʻlim · Section 9 — HNSW narxi va ScaNN · What HNSW costs, and ScaNN
52. **Avval xotira. Nolinchi qatlamda har bir tugunga ikki em tagacha bogʻlanishga ruxsat beriladi, yuqoridagi qatlamlarda esa em tagacha, lekin geometrik dum deyarli hech narsa qoʻshmaydi. Em oʻn oltiga teng boʻlganda bu har bir tugunga taxminan oʻttiz uchta bogʻlanish, har biri toʻrt baytdan: jami taxminan bir yuz oʻttiz ikki bayt.**
   *Memory first. Layer zero allows up to two m links per node, and the layers above allow m, but the geometric tail adds almost nothing. At m equal to sixteen, that is about thirty-three links per node, four bytes each: roughly one hundred thirty-two bytes.*
   ▸ 32 + 16/15 = 33.07 links; x 4 bytes = 132 bytes
53. **Bir ming yigirma toʻrt oʻlchamli bir million vektorda graf toʻrt butun oʻndan bir gigabayt vektor ustiga nol butun yuzdan oʻn uch gigabayt qoʻshadi: bu taxminan uch foiz qoʻshimcha xarajat. Eych-en-es-dablyu xotira jihatidan arzon, lekin u siqmaydi. Koʻpaytmali kvantlash aynan shu ish uchun kerak.**
   *On a million vectors of one thousand twenty-four dimensions, the graph costs nought point one three gigabytes on top of four point one gigabytes of vectors: about three percent overhead. HNSW is cheap in memory, but it does not compress. That is what product quantization is for.*
   ▸ the two blocks 4.10 GB and 0.13 GB, the second a thin strip on the first
54. **Qidiruv ef-search bilan sozlanadi: bu nolinchi qatlamda biz saqlab boradigan nomzodlar roʻyxatining oʻlchami. U kattaroq boʻlsa, grafning koʻproq qismi oʻrganiladi, toʻliqlik yuqoriroq, vaqt esa uzoqroq boʻladi. Bu ay-vi-ef dagi en-prob bilan bir xil sozlash parametridir.**
   *Search is tuned by ef-search, the size of the candidate list that we keep at layer zero. Larger means more of the graph is explored, recall is higher and time is longer. It is the same dial as n-probe in IVF.*
   ▸ a dial "efSearch": recall up, time up
55. **Toʻliqlik qayerda yoʻqoladi? Ochkoʻz tushish lokal optimumda toʻxtab qolishi va haqiqiy qoʻshnining atrofiga hech qachon yetib bormasligi mumkin. Kengroq nomzodlar roʻyxati buni kamdan-kam holga aylantiradi, lekin hech qachon imkonsiz qilmaydi.**
   *Where does recall go? Greedy descent can settle in a local optimum and never reach the true neighbour's neighbourhood. A wider candidate list makes that rarer, never impossible.*
   ▸ the path stuck at a local node while the true neighbour lies one valley further
56. **Oxirgi variant — ScaNN. Oddiy koʻpaytmali kvantlash tiklash xatosini, yaʼni markaz asl vektordan qanchalik uzoqda turishini minimallashtiradi. Lekin bizga vektorning oʻzini qaytarib olish hech qachon kerak boʻlmagan. Bizga uning soʻrovga nisbatan qaysi oʻrinda turishi kerak edi.**
   *A last variation: ScaNN. Plain product quantization minimises the reconstruction error, how far the centroid sits from the original vector. But we never wanted the vector back. We wanted its ranking against a query.*
   ▸ original vector and its centroid, the error arrow; the words "reconstruction" crossed, "ranking" lit
57. **Guo va uning hamkasblari ikki ming yigirmanchi yilda maksimal skalyar koʻpaytma qidiruvi uchun quyidagini payqashdi: saqlangan vektorning oʻz yoʻnalishi boʻylab xato ballni unga perpendikulyar xatoga qaraganda ancha koʻproq buzadi. Ularning anizotrop kvantlashi kodlar jadvalini qurishda bu ikki yoʻnalishga turlicha vazn beradi.**
   *Guo and colleagues, in twenty twenty, observed that for maximum inner-product search, error along the datapoint's direction distorts the score much more than error perpendicular to it. Their anisotropic quantization weights the two directions differently when it fits the codebook.*
   ▸ an error arrow split into a parallel and a perpendicular part; the parallel one drawn heavier
58. **Umumiy saboq ScaNN dan ancha kengroq: biz aslida qaysi miqdor boʻyicha baholanayotgan boʻlsak, aynan oʻshani optimallashtiramiz. Bu sakkizinchi maʼruzadagi yakuniy javoblarni emas, balki traektoriyalarni baholash kerak degan talab bilan bir xil yondashuvdir.**
   *The general lesson goes well beyond ScaNN: optimise the quantity we are actually scored on. It is the same move as Lecture 8's insistence on scoring trajectories rather than final answers.*
   ▸ the two objectives side by side; Lecture 8 forward reference

### 10-boʻlim · Section 10 — Har bir usul toʻliqlikni qayerda yoʻqotadi? · Where each method loses recall
59. **Keling, uchta usulni yonma-yon qoʻyaylik. Ay-vi-ef hisoblashni tejaydi va qoʻshni ochilmagan katakda turganda uni yoʻqotadi. Koʻpaytmali kvantlash xotirani tejaydi va qoʻshnining kodi boshqa vektorning kodi bilan toʻqnashganda uni yoʻqotadi.**
   *Let's put the three methods side by side. IVF saves computation, and loses a neighbour when it sits in an unprobed cell. Product quantization saves memory, and loses one when its code collides with another vector's.*
   ▸ a table of four rows: method, saves, loses a neighbour when; the first two rows appear
60. **Eych-en-es-dablyu hisoblashni tejaydi va ochkoʻz tushish qoʻshniga yetib bormasdan toʻxtab qolganda uni yoʻqotadi. IVFPQ ikkalasini ham tejaydi va oldingi ikki holatdan biri yuz berganda qoʻshnini yoʻqotadi.**
   *HNSW saves computation, and loses a neighbour when the greedy descent stalls before reaching it. IVFPQ saves both, and loses a neighbour when either of the first two things happens.*
   ▸ the last two rows appear
61. **Ularning hech biri nimani oʻtkazib yuborganini bizga ayta olmaydi. Toʻliqlikni faqat toʻliq qidiruvdan olingan etalonga nisbatan oʻlchash mumkin. Shuning uchun biz standart sozlamaga ishonib qolish oʻrniga, uni bir marta, tanlanmada hisoblaymiz.**
   *None of them can tell us what they missed. Recall is measurable only against exhaustive ground truth, which is why we compute it once, on a sample, instead of trusting a default.*
   ▸ an index returning ten results; a question mark over the ones it missed
62. **Keling, toʻxtab oʻylab koʻraylik: jamoadoshimiz oʻzining eych-en-es-dablyu indeksi tez ishlashini aytadi, lekin toʻliqlik boʻyicha hech qanday son keltirmaydi. Biz undan nimani soʻraymiz, va bu son nimaga nisbatan oʻlchanadi?**
   *Let's stop and think: a teammate says that their HNSW index is fast, and reports no recall number. What do we ask for, and what is that number measured against?*
   ▸ pause card
63. **Biz oʻndagi toʻliqlikni soʻraymiz: u bir necha yuz soʻrovda toʻliq qidiruvga nisbatan, ef-search ning aniq koʻrsatilgan qiymatida oʻlchangan boʻlishi kerak. Bir necha yuz soʻrov uchun aniq javobni tuzib, indeksni unga qarab sozlash — mana shu bitta odat indeks tanlashning butun mohiyatidir.**
   *We ask for recall at ten, measured against exhaustive search on a few hundred queries, at a stated setting of ef-search. That one habit, build the exact answer for a few hundred queries and tune the index against it, is the whole of index selection.*
   ▸ the exact answers for 300 queries as a reference column; the index tuned against it
64. **Mana shu bilan algoritmlar haqidagi nolinchi qismni tugatamiz. Lekin indeks faqat bitta savolga javob beradi: qaysi vektorlar eng yaqin. Birinchi qismda ishlaydigan tizimga bundan tashqari yana nimalar kerakligini koʻrib chiqamiz.**
   *So much for the algorithms. But an index answers one question only: which vectors are closest. In part one we ask what a working system needs besides that.*
## Part 1 — Vektorlar bazasi amalda
▸ part card "Part 1 · Vector databases in practice"

### 11-boʻlim · Section 11 — Nega bizga faqat indeks emas, balki berilganlar bazasi kerak? · Why do we need a database, not just an index?
65. **Indeks bitta savolga javob beradi: qaysi vektorlar eng yaqin? Ishlaydigan tizimga esa yana bir nechta savolga javob kerak, va ularning hech biri geometriyaga taalluqli emas.**
   *An index answers one question: which vectors are closest? A working system needs several more, and none of them is about geometry.*
   ▸ one box "which vectors are closest?" and four question marks waiting around it
66. **Birinchisi: bu qaysi modda edi? Vektorda matn yoʻq. Indeksdagi oʻrinni bir yuz sakson ikkinchi moddaga va uning matniga qaytarib bogʻlaydigan nimadir boʻlishi kerak. Bizning korpusimizda bir yuz sakson ikkinchi modda, noldan boshlab sanaganda, indeksning bir yuz sakson bir raqamli oʻrnida turadi.**
   *First: which article was that? A vector has no text. Something must map an index position back to Article 182 and its wording. In our corpus, Article 182 sits at index position one hundred eighty-one, counting from zero.*
   ▸ position 181 of the index -> the card of Article 182 (title and text from the corpus)
67. **Ikkinchisi: faqat Mehnat kodeksidan qidirish. Qidirib topish deyarli har doim nimadir boʻyicha filtrlanadi: kodeks, bob yoki sana boʻyicha. Bu masofa emas, balki shartdir.**
   *Second: only search the Labor Code. Retrieval is nearly always filtered by something, a code, a chapter, a date. That is a predicate, not a distance.*
   ▸ a chapter filter chip on the query
68. **Uchinchisi: korpus oʻzgaradi. Oʻzgartirish kiritilgan moddani qaytadan vektorga aylantirib, hamma narsani qayta qurmasdan va u yoʻqolib qoladigan vaqt oraligʻisiz almashtirish kerak. Toʻrtinchisi: qayta ishga tushirish. Operativ xotiradagi indeks yoʻqoladi, bir milliard vektorni qaytadan qurish esa tiklash rejasi boʻla olmaydi.**
   *Third: the corpus changes. An amended article must be re-embedded and replaced without rebuilding everything, and without a window in which it is missing. Fourth: a restart. An in-memory index disappears, and rebuilding a billion vectors is not a recovery plan.*
   ▸ an article replaced in place; a server restart wiping a memory-only index
69. **Demak, taqribiy eng yaqin qoʻshni indeksi va uni tizimga aylantiradigan atrofidagi qismlar birgalikda vektorlar bazasi deb ataladi. Birinchisi — biriktirilgan berilganlarni saqlash: vektor oʻz metaberilganlari bilan birga yuradi. Ikkinchisi — filtrlangan qidiruv: shart oʻxshashlik boʻyicha qidiruvdan keyin emas, balki u bilan birga tekshiriladi.**
   *So a vector database is an ANN index plus the things around it that make it a system. Payload storage: the vector travels with its metadata. Filtered search: a predicate evaluated together with the similarity search, not after it.*
   ▸ the definition card; the payload {article_id, code, chapter, text} returned with a hit (from the real record of Article 182)
70. **Uchinchisi — oʻzgaruvchanlik: ishlab turgan indeksga qoʻshish, yangilash va oʻchirish amallari, bunda indeks butun vaqt davomida soʻrovlarga javob berib turadi. Toʻrtinchisi — chidamlilik va masshtab: doimiy saqlash, uzluksiz ishlash uchun replikatsiya va hajm uchun sharding, yaʼni korpusni tugunlarga taqsimlash.**
   *Mutability: insert, update and delete against a live index, which stays queryable throughout. And durability and scale: persistence, replication for availability, sharding for size.*
   ▸ the last two capabilities join the card
71. **FAISS — berilganlar bazasi emas, balki indekslar kutubxonasi. U bizga nolinchi qismdagi birinchi imkoniyatni beradi, bu toʻrttasidan esa hech birini bermaydi.**
   *FAISS is an index library, not a database. It gives us the first capability of part zero, and none of these four.*
   ▸ FAISS shown as one box against the four capabilities, all unchecked

### 12-boʻlim · Section 12 — Toʻrt xil joylashtirish shakli · Four deployment shapes
72. **Vektorlar bazasi toʻrt xil shaklda boʻladi. Birinchisi — oʻz jarayonimiz ichidagi kutubxona: FAISS yoki hnswlib. Bunda server ham, tarmoq orqali murojaat ham yoʻq, chidamlilik va filtrlash esa biz ularni oʻzimiz yozmagunimizcha boʻlmaydi. Bu benchmark oʻtkazish muhiti uchun toʻgʻri tanlov.**
   *There are four shapes a vector database takes. The first is a library in our own process: FAISS, or hnswlib. There is no server and no network hop, and no durability or filtering unless we write it. That is right for a benchmark harness.*
   ▸ a box inside our process
73. **Ikkinchisi — biz allaqachon ishlatayotgan berilganlar bazasiga kengaytma. Pgvector kengaytmasi PostgreSQL da vektorlarni ustun turiga aylantiradi. Shunda ular oddiy jadvalda relyatsion berilganlarimiz yonida turadi, es-kyu-el, jadvallarni birlashtirish, tranzaksiyalar va mavjud zaxira nusxalarimiz bilan birga.**
   *The second is an extension to a database we already run. The pgvector extension makes vectors a column type in PostgreSQL, so they sit in an ordinary table beside our relational data, with SQL, joins, transactions and our existing backups.*
   ▸ a PostgreSQL table with a vector column next to ordinary columns
74. **Uchinchisi — maxsus ochiq kodli tizim: Qdrant yoki Weaviate. Ular aynan vektorlar uchun yaratilgan boʻlib, ularni oʻzimiz joylashtirishimiz yoki boshqariladigan xizmat sifatida ishlatishimiz mumkin.**
   *The third is a dedicated open-source engine: Qdrant or Weaviate. They are purpose-built for vectors, and can be self-hosted or offered as a managed service.*
   ▸ a separate server box beside our code
75. **Toʻrtinchisi — boshqariladigan xizmat: Pinecone infratuzilmani biz uchun yuritadi, biz esa klasterni oʻzimiz boshqarmaymiz.**
   *The fourth is a managed service: Pinecone runs the infrastructure for us, and we do not operate the cluster.*
   ▸ a cloud box with an API arrow
76. **Biroq bitta ogohlantirish bor. Bu sohada indekslarning qoʻllab-quvvatlanishi, filtrlash qanday ishlashi va narxlar har qanday slayddan tezroq oʻzgaradi. Shuning uchun bularni arxitektura shakllari deb qaraymiz va loyihani ulardan biriga bogʻlashdan oldin joriy texnik hujjatlarni tekshiramiz.**
   *One warning, though. Index support, filtering semantics and pricing in this space change faster than any slide. We treat these as architectural shapes, and we check the current documentation before committing a project to one.*
   ▸ the four shapes with a "check the docs" caution tag

### 13-boʻlim · Section 13 — Nega metaberilganlar boʻyicha filtrlash koʻringanidan qiyinroq? · Why metadata filtering is harder than it looks
77. **Mana bu soʻrovni olaylik: «Mehnat kodeksidagi eng yaqin oʻnta modda». U bitta soʻrovga oʻxshaydi, lekin uni bajarishning uch yoʻli bor, va ulardan ikkitasi tuzoqdir.**
   *Take the query "nearest ten articles in the Labor Code". It looks like one query, but there are three ways to run it, and two of them are traps.*
   ▸ the query slip and three lanes appearing
78. **Birinchisi — keyin filtrlash: avval qidiramiz, keyin keraksizini tashlaymiz. Indeksdan eng yuqoridagi oʻntalikni soʻraymiz va faqat shartga mos kelganlarini qoldiramiz. Ikkinchisi — oldindan filtrlash: avval cheklaymiz, keyin qidiramiz. Avval mos keladigan identifikatorlarni tanlaymiz va faqat ularni koʻrib chiqamiz.**
   *The first is post-filtering: search, then discard. We ask the index for its top ten, and keep only the matches. The second is pre-filtering: restrict, then search. We select the matching ids first, and scan only those.*
   ▸ lane 1: ANN top-10 -> keep matches; lane 2: select ids -> exact scan
79. **Uchinchisi — filtrlangan qidiruv, yaʼni bitta oʻtish. Indeks boʻylab yuramiz, faqat mos keladigan tugunlarni qabul qilamiz va oʻntasini toʻplaguncha davom etamiz.**
   *The third is filtered search: one traversal. We walk the index, accept only matching nodes, and continue until we have ten.*
   ▸ lane 3: walk the index -> accept only matches -> continue
80. **Keling, bunga sonlar qoʻyaylik. Faraz qilaylik, filtr korpusning besh foizini qoldiradi, bizga esa oʻnta natija kerak. Keyin filtrlash usuli eng yuqoridagi oʻntalikni olib, mos kelmaganlarini tashlaydi, shuning uchun oʻrtacha oʻn karra nol butun yuzdan besh, yaʼni yarimta natija qoladi. Biz oʻnta soʻragan edik, lekin odatda nolta yoki bitta natija olamiz.**
   *Let's put numbers on it. Suppose the filter keeps five percent of the corpus, and we want ten results. Post-filtering takes the top ten and drops the non-matches, so on average ten times nought point nought five, half a result, survives. We asked for ten and will usually get zero or one.*
   ▸ ten cards, five percent of them green, the rest dropped; "0.5 left"
81. **Zaxira bilan koʻproq olishimiz mumkin: ikki yuzta soʻraymiz, shunda taxminan oʻntasi qoladi. Lekin foydalanuvchi torroq kodeksni tanlashi bilanoq, bu usul yana jimgina buziladi.**
   *We can over-fetch: ask for two hundred, and about ten survive. But the moment a user picks a narrower code, the trick silently breaks again.*
   ▸ 200 x 0.05 = 10; then a narrower filter: 200 x 0.01 = 2
82. **Oldindan filtrlash toʻgʻri natija beradi. Yetti ming uch yuz oltmish sakkizta moddaning besh foizi uch yuz oltmish sakkizta vektor boʻladi, ularni koʻrib chiqish juda oson. Lekin bir milliardning besh foizi ellik million boʻladi, va biz nolinchi qismda hal qilgan muammoni qaytadan yaratgan boʻlamiz.**
   *Pre-filtering is correct. At five percent of seven thousand three hundred sixty-eight articles, that is three hundred sixty-eight vectors, trivial to scan. But at five percent of a billion, it is fifty million, and we have re-created the problem that part zero solved.*
   ▸ 5% of 7,368 = 368 as a tiny block; 5% of 10^9 = 50,000,000 as a huge one
83. **Filtrlangan qidiruv graf boʻylab yuradi, lekin nomzod sifatida faqat mos keladigan tugunlarni qabul qiladi. Muammo shundaki, eych-en-es-dablyu ning bogʻlanganligi barcha tugunlar mavjud degan farazga tayanadi. Filtr torayishi bilan qolgan qism-graf bir-biridan uzilgan qismlarga ajralib ketadi va toʻliqlik pasayadi.**
   *Filtered search traverses the graph but admits only matching nodes as candidates. The catch is that HNSW's connectivity assumed that all nodes were present. As the filter narrows, the surviving subgraph fragments, and recall falls.*
   ▸ a graph with non-matching nodes greyed out; the remaining nodes lose their links, islands appear
84. **Bizning korpusimizda allaqachon shunday filtr bor. Bir yuz sakson ikkinchi modda ish vaqti haqidagi bobda turadi, bu bobda besh yuz sakson bitta moddadan yigirmatasi bor, yaʼni taxminan uch foiz.**
   *Our own corpus already has such a filter. Article 182 sits in the chapter on working time, which holds twenty of the five hundred eighty-one articles: about three percent.*
   ▸ the real chapter of Article 182: its name, its article count and its share of the 581, from the corpus; REC R3 note: no filtered query is recorded yet
85. **Shu ulushning oʻn barobari — keyin filtrlash usuli eng yuqoridagi oʻntalikdan qoldiradigan natijalar soni. Bu bob uchun bu taxminan uchdan bir natija, oʻnta natija olishni kutish uchun esa taxminan ikki yuz toʻqsonta olishimiz kerak boʻlardi.**
   *Ten times that share is what a post-filter keeps from the top ten: for this chapter, about a third of a result, and to expect ten we would have to fetch about two hundred ninety.*
   ▸ 10 x 3.4% = 0.34; 10 / 3.4% = 290
86. **Keling, toʻxtab oʻylab koʻraylik: filtr korpusning bir foizini qoldiradi. Indeks qaytargan eng yuqoridagi oʻntalikdan nechtasi keyin filtrlashdan oʻtadi, va oʻntasini kutish uchun qanchalik koʻp zaxira bilan olishimiz kerak?**
   *Let's stop and think: a filter keeps one percent of the corpus. Of the top ten that the index returns, how many survive a post-filter, and how far must we over-fetch to expect ten?*
   ▸ pause card
87. **Oʻn karra nol butun yuzdan bir — bu oʻndan bir natija, shuning uchun keyin filtrlash usuli deyarli har doim hech narsa qaytarmaydi. Oʻnta natija qolishini kutish uchun bir mingta olishimiz kerak boʻlardi. Filtr qanchalik tor boʻlsa, tuzoq shunchalik xavfli boʻladi.**
   *Ten times nought point nought one is a tenth of a result, so a post-filter almost always returns nothing. To expect ten survivors we would have to fetch a thousand. The narrower the filter, the worse the trap.*
   ▸ 10 x 0.01 = 0.1; 10 / 0.01 = 1,000

### 14-boʻlim · Section 14 — Nega filtrlashning universal yechimi yoʻq? · Why filtering has no universal answer
88. **Toʻgʻri strategiya selektivlikka bogʻliq, selektivlik esa tizimning emas, balki soʻrovning xususiyatidir.**
   *The right strategy depends on selectivity, and selectivity is a property of the query, not of the system.*
   ▸ a number line from "keeps almost nothing" to "keeps almost everything"
89. **Filtr juda selektiv boʻlganda, masalan, bitta modda yoki bitta bobni qoldirganda, biz oldindan filtrlaymiz. Nomzodlar toʻplami aniq koʻrib chiqish uchun yetarlicha kichik boʻladi, va biz birga teng toʻliqlikni tekin olamiz.**
   *When the filter is very selective, a single article or one chapter, we pre-filter. The candidate set is small enough to scan exactly, and we get recall one for free.*
   ▸ the left zone lit: pre-filter, recall 1.0
90. **Filtr deyarli selektiv boʻlmaganda, masalan, shu oʻn yillikdagi hujjatlarni qoldirganda, kichik zaxira bilan koʻproq olib, keyin filtrlaymiz. Deyarli hamma narsa filtrdan oʻtadi, shuning uchun kam narsa behuda ketadi.**
   *When it is barely selective, documents from this decade, we post-filter with a modest over-fetch. Almost everything passes, so little is wasted.*
   ▸ the right zone lit: post-filter
91. **Ularning oraligʻida, real soʻrovlarning koʻpchiligi aynan shu yerda boʻladi, biz filtrlangan qidiruvdan foydalanamiz va u beradigan toʻliqlikni albatta oʻlchashimiz kerak, chunki aynan shu oraliqda u yomonlashadi.**
   *In between, which is most real queries, we use filtered search, and we must measure the recall it gives, because this is the regime in which it degrades.*
   ▸ the middle zone lit: filtered search, a warning mark: measure recall
92. **Amaliy yoʻl shundan iboratki, soʻrov paytida saqlangan sanoqlardan selektivlikni baholaymiz va har bir soʻrov uchun alohida strategiya tanlaymiz. Buni yaxshi bajaradigan tizimlar soʻrovni rejalashtirish bilan shugʻullanadi, berilganlar bazalari esa azaldan aynan shu ish uchun mavjud.**
   *The practical move is to estimate selectivity from stored counts at query time, and pick a strategy per query. Systems that do this well are doing query planning, which is exactly what a database has always been for.*
   ▸ a planner box reading counts and routing the query to one of three lanes

### 15-boʻlim · Section 15 — Nega graf indekslaridan oʻchirish qiyin? · Why graph indexes resist deletion
93. **Eych-en-es-dablyu ga yangi tugun qoʻshish tabiiy jarayon. Uni qurish algoritmining oʻzi ketma-ket qoʻshishdan iborat, shuning uchun yangi modda oʻz darajasida grafga qoʻshiladi va qoʻshnilariga bogʻlanadi.**
   *Inserting into HNSW is natural. The construction algorithm is repeated insertion, so a new article joins at its own level and links to its neighbours.*
   ▸ a new node joins the graph with links
94. **Oʻchirish esa unday emas. Tugun ayni paytda yoʻl hamdir: boshqa tugunlar oʻz qoʻshnilariga u orqali oʻtib boradi. Uni olib tashlash oʻchirilgan vektorga hech qanday aloqasi boʻlmagan graf qismlarini ham bir-biridan uzib qoʻyishi mumkin.**
   *Deleting is not. A node is also a route: other nodes reach their neighbours by passing through it. Removing it can disconnect parts of the graph that had nothing to do with the deleted vector.*
   ▸ a graph; removing the middle node cuts it in two
95. **Odatiy yechim — oʻchirilganlik belgisi. Tugunni oʻchirilgan deb belgilaymiz, uni oʻtish nuqtasi sifatida saqlab qolamiz va natijalardan filtrlab tashlaymiz. Bu toʻgʻri ishlaydi, lekin indeks oʻsishda davom etadi, qidiruv esa hech kim koʻrmaydigan vektorlar uchun toʻlashda davom etadi.**
   *The standard workaround is a tombstone. We mark the node deleted, keep it as a stepping stone, and filter it from the results. It is correct, but the index keeps growing, and search keeps paying for vectors that nobody can see.*
   ▸ the node greyed with a cross: still a stepping stone, hidden from results
96. **Shuning uchun vaqti-vaqti bilan ixchamlash kerak: indeksni amaldagi vektorlardan qayta quramiz va eskisining oʻrniga qoʻyamiz. Qonunchilikda moddaga oʻzgartirish kiritilishi kamdan-kam uchraydigan hodisa emas. Shuning uchun indeksni qayta qurish yoʻlini rejalashtirmagan kurs loyihasi jamoasida dasturdagi xato emas, balki loyihalashdagi kamchilik bor.**
   *Hence periodic compaction: rebuild the index from the live vectors and swap it in. An amended article is not a rare event in legislation, so a capstone team that plans no rebuild path has a design gap, not a bug.*
   ▸ old index -> rebuild from live vectors -> swap

### 16-boʻlim · Section 16 — Sharding va replikatsiya · Sharding and replication
97. **Replikatsiya bitta shardni bir nechta tugunga nusxalaydi. U uzluksiz ishlash va oʻqish oʻtkazuvchanligini taʼminlaydi, lekin bitta tugunga sigʻmaydigan korpusga yordam bermaydi.**
   *Replication copies a shard to several nodes. It buys availability and read throughput, but it does not help a corpus that does not fit on one node.*
   ▸ one shard copied three times
98. **Sharding esa korpusni tugunlar boʻyicha taqsimlaydi. Har bir shard oʻz qismidan qidiradi, muvofiqlashtiruvchi esa har bir shard qaytargan eng yuqoridagi key ta natijani birlashtirib, umumiy eng yuqoridagi key ta natijani hosil qiladi.**
   *Sharding splits the corpus across nodes. Each shard searches its own slice, and a coordinator merges the per-shard top k into a global top k.*
   ▸ three shards each returning their top 3; the coordinator merging them
99. **Bu birlashtirish faqat eng yuqoridagi key ta natija qismlarga ajraladigan boʻlgani uchun toʻgʻri ishlaydi: umumiy eng yaxshi key ta natija albatta shardlarning har biridagi eng yaxshi key ta natijalar orasida boʻladi. Biroq toʻliqlik saqlanmaydi. Har bir shardda taqribiy qidiruvning oʻz toʻliqligi bor, va shard ichida oʻtkazib yuborilgan haqiqiy qoʻshni umumiy natijada ham yoʻqoladi.**
   *That merge is only correct because top k is decomposable: the global best k must be among the per-shard best k. Recall, however, is not preserved. Each shard's ANN search has its own recall, and a true neighbour missed locally is missed globally.*
   ▸ a true neighbour lost inside one shard, the coordinator never seeing it
100. **Shunday qilib, yodda tutishga arziydigan oqibat shuki: korpusni shardlarga boʻlish, hatto birorta parametr oʻzgarmasa ham, butun tizim boʻyicha toʻliqlikni pasaytiradi. Shardlarga boʻlgandan keyin toʻliqlikni qayta oʻlchaymiz.**
   *So here is a consequence worth remembering: sharding a corpus lowers end-to-end recall even with every parameter unchanged. We re-measure after we shard.*
   ▸ the words "re-measure after you shard" on the recall dial

### 17-boʻlim · Section 17 — Indeksni tanlash · Choosing an index
101. **Endi maʼruzani xulosalaydigan jadvalni oʻqiy olamiz. Oʻttiz uch ming vektordan kam boʻlsa, aniq koʻrib chiqishni tanlaymiz, chunki u allaqachon oʻn millisekund yoki undan kam vaqt oladi, birga teng toʻliqlik esa tekin. Oʻttiz uch mingdan oʻn milliongacha boʻlsa, eych-en-es-dablyu ni tanlaymiz, chunki u har bir millisekundga eng yaxshi toʻliqlikni beradi, xotira esa hali yetadi.**
   *Now we can read the table that summarises the lecture. Below thirty-three thousand vectors: an exact scan, because it already takes ten milliseconds or less and recall one is free. Between thirty-three thousand and ten million: HNSW, with the best recall per millisecond, while memory still fits.*
   ▸ the table of four rows, the first two appear: corpus, index, why
102. **Oʻn million vektordan koʻp boʻlib, asosiy cheklov xotira boʻlganda IVFPQ ni tanlaymiz, chunki siqish aynan shu cheklovga taʼsir qiladigan richagdir. Yuz milliondan koʻp boʻlganda esa shardlarga boʻlingan IVFPQ ni tanlaymiz, chunki birorta tugun uni yolgʻiz sigʻdira olmaydi.**
   *Above ten million vectors, when memory is the binding constraint: IVFPQ, because compression is the lever that addresses it. And above a hundred million: IVFPQ, sharded, because no single node holds it.*
   ▸ the last two rows appear
103. **Jadvalni qaysi resurs birinchi tugashiga qarab oʻqiymiz. Oʻttiz uch mingdan kam boʻlganda hech narsa tanqis emas. Oʻrtada vaqt tanqis, xotira esa tanqis emas. Oʻn milliondan oshganda xotira tanqis boʻla boshlaydi, va koʻpaytmali kvantlash bu cheklovga taʼsir qiladigan yagona richagdir.**
   *We read the table by what runs out first. Below thirty-three thousand, nothing is scarce. In the middle, time is scarce and memory is not. Past ten million, memory becomes scarce, and product quantization is the only lever that addresses it.*
   ▸ a resource bar per row: what runs out first
104. **Va jadvalning har bir qatori biz toʻliqlikni soʻrovlar tanlanmasida toʻliq qidiruvdan olingan etalonga nisbatan oʻlchaganimizni nazarda tutadi. Bu son boʻlmasa, tanlovimiz qaror emas, balki shunchaki afzallik boʻlib qoladi.**
   *And every row assumes that we measured recall against exhaustive ground truth on a query sample. Without that number, the choice is a preference, not a decision.*
   ▸ a recall number stamped on each row
105. **Keling, toʻxtab oʻylab koʻraylik: yigirma ming vektorli korpus uchun, ikki million vektorli korpus uchun va ikki yuz million vektorli korpus uchun qaysi indeksni tanlaymiz?**
   *Let's stop and think: which index do we choose for a corpus of twenty thousand vectors, for one of two million, and for one of two hundred million?*
106. **Yigirma ming vektor uchun aniq koʻrib chiqishni tanlaymiz. Ikki million uchun eych-en-es-dablyu ni tanlaymiz. Ikki yuz million uchun esa shardlarga boʻlingan IVFPQ ni tanlaymiz. Har bir javob jadvalning birinchi boʻlib tugaydigan resursni koʻrsatgan qatoridir.**
   *Twenty thousand: an exact scan. Two million: HNSW. Two hundred million: IVFPQ, sharded. Each answer is the row of the table that names the resource running out first.*
   ▸ pause card

### 18-boʻlim · Section 18 — Nega bu muhim: ikkinchi bosqich · Why this matters: Sprint 2
107. **Ikkinchi bosqich qidirib topish tizimining key dagi toʻliqligi bilan, birinchi bosqichdagi tayanch natijaga nisbatan baholanadi. Bu maʼruza oʻsha hisobotga aynan bitta halol jumla qoʻshadi.**
   *Sprint two is scored as recall at k on the retrieval stack, against the Sprint one baseline. This lecture contributes exactly one honest sentence to that report.*
   ▸ the sprint timeline, Sprint 2 highlighted
108. **Yetti ming uch yuz oltmish sakkizta moddada bu jumla shunday boʻladi: biz hammasini koʻrib chiqamiz, shuning uchun qidirib topishdagi toʻliqlik birga teng, va yoʻqotgan har bir ballimiz boʻlaklarga ajratishda yoki embeddingda yoʻqotilgan. Bu tan olish emas, balki kuchli natija, chunki u ballni haqiqatan oʻzgartiradigan ikki komponentni ajratib koʻrsatadi.**
   *At seven thousand three hundred sixty-eight articles, that sentence is: we scan exhaustively, so retrieval recall is one, and every point we lose is lost in chunking or embedding. That is a strong result, not an admission, because it isolates the two components that actually move the score.*
   ▸ the sentence on a card; the pipeline chunking -> embedding -> scan with the scan's recall fixed at 1.0
109. **Gap boʻyicha boʻlaklash bu chiziqdan oʻtib ketadi. Toʻqqiz yuz yetmish bir ming soʻz, har bir gapda taxminan yigirma soʻzdan hisoblaganda, taxminan qirq sakkiz ming besh yuz ellikta vektor boʻladi: bu har bir aniq koʻrib chiqish uchun taxminan oʻn besh millisekund demakdir. Bu oʻlchangan tezlikdan chiqarilgan taxminiy baho boʻlib, bizning oʻn millisekundlik chizigʻimizdan yuqori. Bu indeksni majburiy qiladimi yoki yoʻqmi, javob vaqti chegarasiga bogʻliq.**
   *Sentence-level chunking crosses the line. Nine hundred seventy-one thousand words, at roughly twenty words per sentence, is about forty-eight thousand five hundred fifty vectors: about fifteen milliseconds per exact scan, an estimate from the measured rate, and above our ten-millisecond line. Whether that forces an index depends on the latency budget.*
   ▸ 971,000 / 20 = 48,550 against the 33,000 line; about 15 ms (an estimate)
110. **Loyiha spetsifikatsiyasidagi kattaroq lex.uz variantida ellik toʻrt ming bir yuz yetmish uchta modda qatori bor, bu shu korpusdan yetti butun oʻndan toʻrt marta koʻp: xuddi shu baho boʻyicha taxminan oʻn olti millisekund. Aynan shu yerda indeks oʻzini oqlay boshlaydi. Filtrlash haqidagi muhokama esa har qanday holatda oʻzini oqlaydi: «faqat Mehnat kodeksidan qidirish» — bu haqiqiy soʻrov shakli, va uni keyin filtrlash usuli bilan bajarsak, u jimgina juda kam modda qaytaradi.**
   *The larger lex.uz variant in the project spec has fifty-four thousand one hundred seventy-three article rows, seven point four times this corpus: about sixteen milliseconds by the same estimate. That is where an index starts to earn its place. And the filter discussion earns its place in any case: "search only the Labor Code" is a real query shape, and post-filtering it silently returns too few articles.*
   ▸ 54,173 / 7,368 = 7.4; about 16 ms; the filter query shape; REC R4 note: the recall at k table against the Sprint 1 baseline is not recorded yet
## Closing
111. **Mana shu bilan yettinchi maʼruzamizni tugatamiz. Nolinchi qismda koʻrdikki, aniq qidiruvning narxi en karra di ga teng, va taxminan oʻttiz uch ming vektordan kam boʻlganda u haqiqatan ham yetarli. Ay-vi-ef hisoblashni tejash uchun kataklarni oʻtkazib yuboradi, koʻpaytmali kvantlash xotirani tejash uchun qism-fazolarni siqadi, eych-en-es-dablyu esa qatlamli yaqinlik grafi boʻylab taxminan log en ta sakrashda yuradi. Har biri toʻliqlikni oʻziga xos, nomini aytib boʻladigan yoʻl bilan yoʻqotadi. Eych-en-es-dablyu ning qatlamlari esa geometrik, chunki em-el ni birni em ning natural logarifmiga boʻlganimizga teng olsak, har bir qatlamda em ta tugundan bittasi qoladi.**
   *With this we finish our seventh lecture. In part zero we saw that exact search costs n times d and is genuinely fine below about thirty-three thousand vectors. IVF skips cells to save computation, product quantization compresses subspaces to save memory, and HNSW walks a layered proximity graph in about log n hops. Each loses recall in a different, nameable way, and HNSW's layers are geometric because m-l equal to one over the natural log of m keeps one node in m.*
   ▸ recap rows: exact scan below 33,000; IVF / PQ / HNSW with where each loses recall; geometric layers
112. **Birinchi qismda koʻrdikki, vektorlar bazasi — bu indeks hamda biriktirilgan berilganlar, filtrlash, oʻzgaruvchanlik va chidamlilik. Filtrlash taqribiy qidiruv bilan yaxshi mos kelmaydi, toʻgʻri strategiya esa selektivlikka bogʻliq. Va nihoyat, toʻliqlikni faqat toʻliq qidiruvdan olingan etalonga nisbatan oʻlchash mumkin: uni bir marta, tanlanmada hisoblaymiz va hech qachon standart sozlamani koʻr-koʻrona qabul qilmaymiz.**
   *In part one we saw that a vector database is the index plus payloads, filtering, mutability and durability. Filtering interacts badly with approximation, and the right strategy depends on selectivity. And recall is measurable only against exhaustive ground truth: we compute it once, on a sample, and never inherit a default.*
   ▸ recap rows: four capabilities; three filter strategies by selectivity; recall against ground truth
113. **Bu maʼruza uchun oʻqiladigan ishlar: Malkov va Yashuninning eych-en-es-dablyu haqidagi ishi, Jegu va uning hamkasblarining koʻpaytmali kvantlash haqidagi ishi, Guo va uning hamkasblarining anizotrop kvantlash haqidagi ishi hamda Jonson va uning hamkasblarining FAISS haqidagi ishi. Keyingi maʼruzada bularning barchasi umuman ishlaydimi, degan savolni koʻramiz: traektoriya darajasida baholash, prompt inyeksiyasi va izolyatsiyalangan muhit. Koʻrishguncha!**
   *The reading for this lecture is Malkov and Yashunin on HNSW, Jégou and colleagues on product quantization, Guo and colleagues on anisotropic quantization, and Johnson and colleagues on FAISS. In the next lecture we ask whether any of this works: trajectory-level evaluation, prompt injection, and the sandbox. See you!*
   ▸ closing card "Lecture 8" and the reading list
