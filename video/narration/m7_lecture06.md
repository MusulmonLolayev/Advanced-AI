# Module 7, Lecture 6 — Dense retrieval and embedding models — video narration (stage 2, Uzbek draft)

**Stage 2: the Uzbek narration, the scenes, the tested numbers and the labels.** The Uzbek (the bold line of every numbered
item and every section and part title) is a draft written 2026-11-13 by Opus with the `uzbek-narration` skill and a reviewer pass,
on the shared Lectures 4-8 glossary; terms still awaiting the instructor's decision use the proposed form. No line is approved: the
instructor approves every line before the final video (draft builds carry QORALAMA). The italic English line under each Uzbek line is
the gloss. The file is bilingual and `lecture_kit.parse` needs at least one character between the asterisks, so an empty bold line
(`3. ****`, the studio's "not drafted" mark) would drop out of the scene's line table. Part titles and cards are labels
(`narration/labels.yaml`). The English video reads `m7_lecture06_en.md` (UK law), line by line with the same ids.

**One video for the lecture**, in two parts like the slides: Part 0 (Bi-encoders and contrastive training) = sections 1-11, Part 1 (Model
families and hybrid retrieval) = sections 12-18. A lecture opening (lines 0-1), eighteen sections, each with a short section card, then the
closing (lines 106-108, in section 18's key range, as in Lectures 2-3). Each section: problem first -> concept as the answer -> the real agent
-> a hands-on pause where the slide asks a question -> the question the next section answers. Built from
`agents/lectures/lecture06_bi_encoders.tex` (Part 0) and `lecture06_hybrid_retrieval.tex` (Part 1), in their order, and from the figure script
`agents/scripts/generate_retrieval_graphics.py`. Lines 0-1 pick up Lecture 5's closing ("Next lecture: what the first stage actually is --
bi-encoders, contrastive training, and why BM25 is a baseline worth beating"); Lecture 5 itself is being written in parallel, so its summary
(first stage owns recall, cross-encoder owns precision, RRF, HyDE, multi-hop, Self-RAG) is taken from the slides, not from its video.
The hands-on pauses (lines 4.20, 9.46, 10.53, 16.88) are made from each slide's own formula; the slides have no pause questions of their own,
and the answers are derived and tested.

**Two laws** (the instructor's rule of 2026-10-17, as in Lecture 1): the Uzbek video shows the Labor Code (581 articles,
`agents/class_agent/corpus.py`, `traces/q1_week.json`), the English video two UK laws (118 provisions, `corpus_uk.py`,
`traces/uk/q1_week.json`). The lines that differ are 1.4, 2.11, 3.12-3.15, 5.22-5.24, 5.26, 6.27-6.31, 8.38, 11.56, 15.81 and 17.92; every other line is
word for word the same. **Neither video shows invented sample text**: both run BM25 on five REAL provisions of their law (title and text, as the class agent
indexes them) with the query of the recorded run, and the screen shows their real titles (corpus text, not labels).
- **Uzbek video, Labor Code:** articles 182 (Ish vaqtining normal davomiyligi), 183 (Ish vaqtining qisqartirilgan davomiyligi), 77, 105, 109, with the first search of
  `traces/q1_week.json`, "ish vaqtining normal davomiyligi". Scores: 182 = 6.73, 183 = 3.29 (the look-alike, and the real hard negative of section 11), 77, 105 and 109 = 0.00.
  IDF: normal 1.386 (1 of 5 articles), ish / vaqtining / davomiyligi 0.875 (2 of 5); average length 57.6 tokens; 182 is 24 tokens and 183 is 126. The paraphrase
  is "haftalik chegara" (weekly limit), absent from all five, every score 0.00.
- **English video, UK laws:** WTR 4, WTR 5A, WTR 13, WTR 19, NMWA 9 with the recorded UK query "maximum weekly working time": WTR 4 = 4.50, WTR 5A = 4.16 (a provision a third
  as long, which is length normalisation at work, and the real hard negative of section 11), three zeros; paraphrase "how long is the standard workweek".
The slide's old English stand-in sample is gone from the slides too (corrected 2026-11-12: the slides now carry the Labor Code sample above).
The apostrophe trap (section 6) is Uzbek's U+02BB in the Uzbek video, and the same bug with the UK laws' curly apostrophe U+2019 in the English one.
Everything else (the encoders, training, models, late interaction, hybrid, the capstone corpus of 7,368 articles) is law-independent.

**The agent on screen is our class agent**, and what is real on screen: the corpus (counted), the recorded first step of `q1_week` (the keyword
search of Lecture 1), the apostrophe fold in `corpus.py` / `corpus_uk.py`, and BM25 computed by `m7/capture_l06.py` on five real provisions of each law (a script
result, tested, not a recording of the agent). The retrieval steps (Lectures 5-7) are **not built yet**: the class agent has only Lecture 1's stem-counting
search, no BM25, no embeddings, no fusion, no index. Everything about them that is not computed is drawn from the slides and carries the grey "recording
needed" note or the dashed "illustrative shape" frame (`rec_needed`, `hypothetical`).

**Recordings needed** (nothing here is invented; each is a new run to record with `agent.py --record` once the retrieval step exists, then assert in
`test_class_agent.py`):
- R1, sections 1 and 5 (lines 1.4, 5.25-5.26): the class agent searching its real corpus with BM25 (not Lecture 1's stem count): the keyword query, and the
  paraphrase query that returns zero everywhere. Today the paraphrase failure is shown only on the five-provision sample.
- R2, sections 14 and 18 (lines 14.74-14.75, 18.100): the recall@k table of BM25, two or three embedding models and a hybrid on the class agent's corpus
  (recall@5 and recall@50, one row per configuration). No embedding model has run on it.
- R3, section 18 (lines 18.102, 18.105): the first stage working inside the class agent (BM25 index + embedding model + fusion -> top fifty), with the
  real encode time and index size of its corpus. The slide's "roughly an hour on a laptop CPU" for 1.4 million tokens is an estimate, never measured here.

**Voice:** "we", never "you"; only the pause cards say *Pause the video*. Names kept as written: BM25, IDF, MTEB, DPR, ColBERT, BGE-M3, E5, GTE, Karpukhin, Khattab.

**Numbers and their sources** (spoken numbers only; the screen shows digits; every row is asserted in `video/m7/test_l06.py`, computed in
`video/m7/capture_l06.py` -> `video/m7/raw/l06_numbers.json`):

| What is said | Line | Source |
|---|---|---|
| BM25 scores, IDFs, average length, zero scores (both real samples) | 3.12-3.15 | `capture_l06.bm25`, recomputed by a second implementation in `test_the_*_ranking_by_hand`; the slide prints the Uzbek sample's numbers |
| keyword query scores 6.73 (Uzbek) / 4.50 (UK); the paraphrase scores zero | 5.22-5.23 | same; `test_the_paraphrase_scores_zero` |
| first, second, tenth occurrence 0.45, 0.63, 0.89 at k1 = 1.2 | 4.18 | recomputed (`sat_2dp`, round half up); the slide now prints the same (`test_the_slides_say_what_the_data_say`) |
| third occurrence 0.71, adds 0.09 | 4.21 | derived from the slide's formula (pause); `test_the_pause_saturation` |
| 56 of 581 articles with oʻrtacha; none found by the typed spelling | 6.29 | counted on `corpus.ARTICLES`; `test_the_apostrophe_on_the_labor_code` |
| 39 of 118 provisions with worker’s (curly), 1 with the straight mark | 6.29 | counted on `corpus_uk.ARTICLES`; `test_the_apostrophe_on_the_uk_laws` |
| code points and Unicode categories (Lm, Lm, Po; Pf) | 6.27 | `unicodedata`; `test_codepoints_and_categories` |
| 7,368 model passes against one; a million; about 136 times more | 7.35, 9.44, 9.47 | slide ("7,368", "a million"); 136 = 1,000,000 / 7,368 (`test_passes`) |
| batch of 64: 128 passes, 63 negatives; 128: 256 passes, 127 negatives | 10.50-10.54 | slide (64 pairs, 128 passes, 63 others); the pause is derived (`test_batches`) |
| nine to nineteen points of top-20 accuracy; years 2020-2024 | 11.57, 12.61-12.63, 15.80, 16.86 | cited bibliographic facts, checked against the slide text, not the papers |
| eight task families; 512 tokens; over a hundred languages; four times the dimension | 13.66-13.70, 14.73 | the slides' wording (`test_mteb_facts`) |
| 971,000 words / 7,368 = about 132 words per article | 16.83 | `course-map.md` (~971k words), slide (`test_late_interaction_arithmetic`) |
| 15 MB (7,368 x 1,024 x 2 bytes); 1.4 million vectors at 1.4 tokens per word; 2.8 GB; about 185 times | 16.84-16.87 | recomputed; the slide now states the 1.4 tokens per word |
| doubled d: 30 MB, 5.6 GB, the ratio unchanged | 16.89 | derived (pause); `test_the_pause_doubled_dimension` |
| 581 articles / 118 provisions; Article 182 or WTR 4 first | 1.4 | `corpus.ARTICLES`, `corpus_uk.ARTICLES`; the recorded `q1_week` first step (`test_the_recorded_search`) |

**Slide corrections** (the instructor approved them on 2026-11-12; the slides, the figure script and the video now agree, asserted in `test_l06.py`):
1. "Why Does BM25 Damp Repeated Terms?": the first occurrence buys 0.45 of the maximum at k1 = 1.2 (1/2.2 = 0.4545), not 0.46 (a double rounding).
2. "What Late Interaction Costs": the slide now states the 1.4 tokens per word behind "1.4 million vectors" (971,000 x 1.4 = 1,359,400), 2.8 GB and 185 times.
3. "Choosing a Model for the Capstone": "roughly an hour on a laptop CPU" and "should cost cents" are marked as estimates (not measured here).
4. The BM25 sample of "BM25", "Worked Example", "Real Event" and the figure `retrieval_lexical_gap` is now the real Labor Code sample the Uzbek video uses
   (articles 182, 183, 77, 105, 109; query "ish vaqtining normal davomiyligi"; 6.73 / 3.29 / 0.00 / 0.00 / 0.00; paraphrase "haftalik chegara"), replacing the English stand-in text.
5. Not computed anywhere: Karpukhin et al.'s 9-19 points, the BGE-M3 language claim, MTEB's eight families (cited).

**Terms for the Uzbek pass** (new in this lecture; Lectures 1-3's are reused): sparse / dense retrieval, keyword search, BM25, IDF (rarity), term frequency,
saturation (damping), document length normalisation, stopword, lexical gap, tokenizer / token, code point, Unicode category, normalisation (NFC ...), folding,
tutuq belgisi, bi-encoder, cross-encoder, embedding, vector, dot product, cosine similarity, forward pass, tower, contrastive training, in-batch negatives,
hard negatives, cross-entropy, gold article, batch, DPR, embedding model families (E5, GTE, BGE-M3, hosted API), MTEB, leaderboard, sequence limit,
domain gap, language gap, recall at k, late interaction, ColBERT, MaxSim, float16, index size, hybrid retrieval, reciprocal rank fusion, rerank, ablation,
pin a model, sprint. Latin names the screen shows (BM25, IDF, MTEB, DPR, k, N, d) must be said as terms or spelled as spoken in the cloned voice.

Format per line (bilingual file): **UZ** (your voice) · *EN* (gloss, the Uzbek video's law) · ▸ visual.


---

## Lecture opening
▸ title card "Module 7 · Lecture 6" → "Dense retrieval and embedding models"
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning oltinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada birinchi qidiruvdan keyin nima boʻlishini koʻrdik: kross-enkoder ellikta nomzodni qayta tartiblaydi, oʻrinlarning teskari qiymatlari boʻyicha birlashtirish usuli bir nechta tartiblangan roʻyxatni bittaga jamlaydi, HyDE, koʻp qadamli qidirib topish va Self-RAG esa har biri bittadan muayyan xatoni tuzatadi. Bularning hammasi bizga oʻsha ellikta nomzodni tayyorlab beradigan birinchi pogʻona bor, degan farazga tayangan edi.**
   *Hello, dear friends, and welcome to the sixth lecture of module seven. In the last lecture we saw what happens after the first search: a cross-encoder reorders the fifty candidates, reciprocal rank fusion combines rankings, and HyDE, multi-hop retrieval and Self-RAG each repair one particular failure. All of it assumed a first stage that hands us those fifty.*
   ▸ title card "Module 7 · Lecture 6" -> "Dense retrieval and embedding models"; the Lecture 5 pipeline: first stage -> fifty candidates -> cross-encoder, the first stage box lit
1. **Oʻtgan maʼruza bir vaʼda bilan yakunlangan edi: bugun birinchi pogʻona aslida nimadan iborat ekanini soʻraymiz. Bi-enkoderlar va kontrastiv oʻqitish bilan tanishamiz, hamda nega BM25 ortda qoldirishga arziydigan tayanch natija ekanini muhokama qilamiz. Maʼruza ikki qismdan iborat: nolinchi qismda BM25 dan boshlab oʻqitish signaligacha bi-enkoderni quramiz, birinchi qismda esa model oilalarini solishtiramiz hamda siyrak va zich qidiruvni birlashtiramiz.**
   *The last lecture ended with a promise: today we ask what the first stage actually is. We meet bi-encoders and contrastive training, and we ask why BM25 is a baseline worth beating. The lecture has two parts: in part zero we build the bi-encoder, from BM25 up to the training signal, and in part one we compare the model families and combine sparse and dense retrieval.*
   ▸ the first stage box opens into three chips: BM25, bi-encoder, contrastive training; then the two parts as chips: bi-encoders / model families and hybrid

## Part 0 — Bi-enkoderlar va kontrastiv oʻqitish · Bi-encoders and contrastive training
▸ part card "Part 0 · Bi-encoders and contrastive training"

### 1-boʻlim · Section 1 — Nega kalit soʻzlar boʻyicha qidiruvdan boshlaymiz? · Why start with keyword search?
2. **Ilmiy adabiyot zich qidiruvga oʻtgan, shuning uchun siyrak tayanch natijani tashlab ketish vasvasasi paydo boʻladi. Biz bunday qilmaymiz. Qonun matnida kalit soʻzlar indeksi tez ishlaydi, unga oʻqitish ham, videokarta ham, modelni yuklab olish ham kerak emas, va uni ortda qoldirish koʻpincha qiyin.**
   *The literature moved to dense retrieval, so it is tempting to skip the sparse baseline. We do not. On statute text a keyword index is fast, it needs no training, no GPU and no model download, and it is often hard to beat.*
   ▸ two columns: sparse (fast, no training, no GPU, no download) and dense (the literature's direction); the sparse column ticked
3. **Qonun matnlari maʼlum bir qolip asosida yoziladi. Ish vaqti haqidagi moddada haqiqatan ham «ish vaqti», «haftasiga» va «soat» degan soʻzlar uchraydi, chunki matnni tuzuvchi uni bir maʼnoli yozishga majbur boʻlgan.**
   *Legal drafting is formulaic. A provision about working hours really does contain the words working time and hours per week, because the drafter was required to be unambiguous.*
   ▸ a slip with the words 'working time' and 'hours per week' lit inside a sentence of Article 182 (the sample text)
4. **Birinchi maʼruzadagi sinf agentimiz allaqachon kalit soʻzlar boʻyicha qidiradi. Yozib olingan yurishda uning ish vaqtining normal davomiyligi haqidagi qidiruvi besh yuz sakson bitta modda ichidan bir yuz sakson ikkinchi moddani birinchi oʻringa chiqardi. Bugun biz bu qoʻpol sanashni puxta asoslangan usul bilan almashtiramiz.**
   *Our class agent from the first lecture already searches by keywords. In the recorded run, its search for the normal duration of working time put Article one hundred eighty-two first, out of five hundred eighty-one articles. Today we replace that crude count with something principled.*
   ▸ the recorded first step of q1_week: the search action and the first observation line, Art. 182 first; the real-run tag; 581 articles
5. **Demak, BM25 bu maʼruzaning qasddan zaif raqibi emas. U embedding modeli pipeline ichida oʻz oʻrnini egallashidan oldin ortda qoldirishi kerak boʻlgan sondir.**
   *So BM25 is not the straw man of this lecture. It is the number the embedding model has to beat before it has earned its place in the pipeline.*
   ▸ a bar labelled BM25 with a finish line; 'to beat' on it
6. **Bundan tashqari, u halol boshlangʻich nuqta: biz uni yarim kunda qurib, oʻlchab olamiz, va faqat shundan keyin qiyin qismga kirishishga arziydimi yoki yoʻqmi, buni bilib olamiz. Xoʻp, endi BM25 qanday ball qoʻyishini koʻraylik.**
   *And it is the honest starting point: we can build it in an afternoon, measure it, and only then find out whether the hard part is worth doing. So let's see how BM25 scores.*
   ▸ a timeline: build, measure, then decide; the third step greyed

### 2-boʻlim · Section 2 — BM25: noyoblik va susaytirilgan chastotaning koʻpaytmasi · BM25: rarity times damped frequency
7. **BM25 hujjatga soʻrov boʻyicha ball qoʻyadi: soʻrovdagi har bir soʻz uchun ikki narsani hisobga olib, ularni qoʻshib boradi. Birinchisi — bu soʻz korpusda qanchalik noyob, ikkinchisi — u shu hujjatda necha marta uchraydi.**
   *BM25 scores a document against a query by adding up, for each query term, two things: how rare the term is across the corpus, and how often it appears in this document.*
   ▸ the score formula appears as a sum over query terms; two braces under it: how rare, how often
8. **Noyoblik — bu teskari hujjat chastotasi. U natural logarifmga teng: logarifm ichida bir qoʻshuv kasr turadi, kasrning suratida katta en minus kichik en qoʻshuv yarim, maxrajida esa kichik en qoʻshuv yarim. Bu yerda katta en — moddalar soni, kichik en esa ulardan nechtasida shu soʻz uchrashini bildiradi.**
   *The rarity is the IDF, the inverse document frequency. It is the natural logarithm of one plus N minus n of q plus a half, over n of q plus a half, where N is the number of articles and n of q is how many of them contain the term.*
   ▸ the IDF formula; N and n(q) lit; a rare term vs a common term as two bars
9. **Chastota qismi ham kasr koʻrinishida boʻladi. Uning suratida ef, yaʼni soʻzning shu hujjatda necha marta uchrashi, key bir qoʻshuv birga koʻpaytiriladi, maxrajida esa ef qoʻshuv key bir karra uzunlik koeffitsiyenti turadi. Uzunlik koeffitsiyenti esa bir minus bi, qoʻshuv bi karra hujjat uzunligining oʻrtacha uzunlikka nisbatiga teng.**
   *The frequency part is f of q and D, the number of times the term occurs here, times k one plus one, over f plus k one times a length factor. The length factor is one minus b, plus b times the length of the document over the average length.*
   ▸ the frequency fraction; the length factor boxed
10. **Bu yerda ikkita sozlash parametri muhim. Birinchisi, key bir, takrorlar qanchalik tez foyda bermay qolishini boshqaradi, va odatda u bir butun oʻndan ikki bilan ikki orasida boʻladi. Ikkinchisi, bi, uzun hujjatlarni qanchalik jazolashimizni boshqaradi, va odatda u nol butun yuzdan yetmish beshga teng.**
   *Two knobs matter. The first, k one, controls how fast repeats stop helping, and it is typically between one point two and two. The second, b, controls how much we punish long documents, and it is typically zero point seven five.*
   ▸ two dials: k1 with the range, b with its typical value
11. **Aniqroq boʻlishi uchun Mehnat kodeksining beshta haqiqiy moddasidan iborat tanlanma olamiz. «Normal» soʻzi faqat bir yuz sakson ikkinchi moddada uchraydi. Keling, beshta moddaning hammasini tartiblab chiqaylik.**
   *To make it concrete, we take a sample of five real articles of the Labor Code. The word normal occurs only in Article one hundred eighty-two. Let's rank all five.*
   ▸ the five real provisions as five slips (id and real title); the query word lit in the first one

### 3-boʻlim · Section 3 — Misol: beshta moddani tartiblash · Worked example: ranking five articles
12. **Tanlanmamiz Mehnat kodeksining beshta haqiqiy moddasidan iborat boʻlib, ularning oʻrtacha uzunligi ellik yetti butun oʻndan olti token. Soʻrov esa «ish vaqtining normal davomiyligi».**
   *Our sample is five real articles from the Labor Code with an average length of fifty-seven point six tokens, and the query is ish vaqtining normal davomiyligi.*
   ▸ the query slip; five article slips with their topics; average length 15.2
13. **Birinchi oʻrinda bir yuz sakson ikkinchi modda, yaʼni ish vaqtining normal davomiyligi haqidagi modda turadi: u olti butun yuzdan yetmish uch ball oladi. Ikkinchi oʻrinda bir yuz sakson uchinchi modda, yaʼni ish vaqtining qisqartirilgan davomiyligi haqidagi modda turadi: u uch butun yuzdan yigirma toʻqqiz ball olib, ancha ortda qoladi. Qolgan uchtasi, yaʼni yetmish yettinchi, bir yuz beshinchi va bir yuz toʻqqizinchi moddalar nol ball oladi.**
   *First, Article one hundred eighty-two, the normal duration of working time, scores six point seven three. Second, Article one hundred eighty-three, the reduced duration of working time, scores three point two nine, well behind. The other three, articles seventy-seven, one hundred five and one hundred nine, score zero.*
   ▸ a ranked bar chart of the scores, three bars rising from the bottom
14. **Nega bir yuz sakson ikkinchi modda yutadi, va nega bunchalik katta farq bilan yutadi? Yana noyoblik tufayli: «normal» soʻzining teskari hujjat chastotasi bir butun mingdan uch yuz sakson olti, chunki uni faqat bir yuz sakson ikkinchi modda oʻz ichiga oladi. «Ish», «vaqtining» va «davomiyligi» soʻzlarining teskari hujjat chastotasi esa nol butun mingdan sakkiz yuz yetmish besh, chunki ular beshta moddadan ikkitasida uchraydi. Bundan tashqari, bir yuz sakson ikkinchi modda ancha qisqa: uning uzunligi bir yuz sakson uchinchi moddaning beshdan biridan ham kam, uzunlik koeffitsiyenti esa buni ragʻbatlantiradi.**
   *Why does Article one hundred eighty-two win, and by a wide margin? Rarity again: the IDF of normal is one point three eight six, because only Article one hundred eighty-two contains it, and the IDF of ish, vaqtining and davomiyligi is zero point eight seven five, because two of the five articles contain them. And Article one hundred eighty-two is far shorter, under a fifth of the length of Article one hundred eighty-three, which the length factor rewards.*
   ▸ two IDF bars (week, working) with the counts of articles containing each (1 of 5, 3 of 5)
15. **Uchta modda, yaʼni yetmish yettinchi, bir yuz beshinchi va bir yuz toʻqqizinchi moddalar aynan nol ball oladi, chunki ularda soʻrovdagi birorta ham soʻz yoʻq. Siyrak indeks ularni yomon tartiblamaydi. U ularni umuman koʻrmaydi.**
   *Three articles, seventy-seven, one hundred five and one hundred nine, score exactly zero, because they share no query term at all. A sparse index does not rank them badly. It never sees them.*
   ▸ the two zero bars flagged; 'never sees them'
16. **Bu oxirgi gapni eslab qolaylik, chunki u keyingi boʻlimning asosiy gʻoyasi. Unga oʻtishdan oldin formulaga yana bir bor qaraymiz: nega BM25 takrorlangan soʻzlarni susaytiradi?**
   *Remember that last sentence, because it is the heart of the next section. Before we get there, one more look at the formula: why does BM25 damp repeated terms?*
   ▸ the ranking stays; the saturation question mark

### 4-boʻlim · Section 4 — Nega BM25 takrorlangan soʻzlarni susaytiradi? · Why does BM25 damp repeated terms?
17. **«Ish vaqti» iborasini oʻn marta takrorlagan modda ish vaqti haqida oʻn baravar koʻproq gapirmaydi. Agar oddiy sanoqdan foydalansak, bitta uzun va takrorlarga boy hujjat har bir soʻrovda ustun kelib qolardi.**
   *An article that says working time ten times is not ten times more about working time. Raw counts would let one long, repetitive document dominate every query.*
   ▸ a long repetitive article slip outscoring a short precise one under raw counts
18. **Shuning uchun key bir qatnashgan had toʻyinadi. Key bir qiymati bir butun oʻndan ikkiga teng boʻlganda, birinchi uchrash maksimumning nol butun yuzdan qirq besh ulushini beradi, ikkinchisi uni nol butun yuzdan oltmish uchga, oʻninchisi esa faqat nol butun yuzdan sakson toʻqqizga yetkazadi.**
   *So the k one term saturates. At k one equal to one point two, the first occurrence buys zero point four five of the maximum, the second takes it to zero point six three, and the tenth only to zero point eight nine.*
   ▸ a saturation curve against the raw-count line; points at the first, second and tenth occurrence with the slide's three values
19. **Bi esa uzunlik uchun xuddi shunday vazifani bajaradi: biz hujjat uzunligining oʻrtacha uzunlikka nisbatiga boʻlamiz, shuning uchun uzun modda faqat hajmi hisobiga yuta olmaydi.**
   *And b does the matching job for length: we divide by the length of the document over the average length, so a long article cannot win on sheer size.*
   ▸ a long article slip and a short one; the length ratio dividing the score
20. **Keling, toʻxtab oʻylab koʻraylik: key bir qiymati bir butun oʻndan ikkiga teng boʻlganda, uchinchi uchrash maksimumning qancha ulushini beradi, va u ikkinchisiga nisbatan qancha qoʻshadi?**
   *Let's stop and think: at k one equal to one point two, what share of the maximum does the third occurrence buy, and how much does it add over the second?*
   ▸ pause card
21. **Uchni uch qoʻshuv bir butun oʻndan ikkiga boʻlsak, nol butun yuzdan yetmish bir chiqadi. Demak, uchinchi uchrash ikkinchisiga nisbatan taxminan yuzdan toʻqqiz ulush qoʻshadi, xolos. Har bir takror oʻzidan oldingisiga qaraganda biroz kamroq yordam beradi, va susaytirish aynan shuni anglatadi.**
   *Three over three plus one point two is zero point seven one, so the third occurrence adds only about nine hundredths over the second. Each repeat helps a little less than the one before, and that is exactly what damping means.*
   ▸ the curve with the third point and the step from the second marked

### 5-boʻlim · Section 5 — Haqiqiy hodisa: hech narsa qaytarmaydigan soʻrov · Real event: the query that returns nothing
22. **Endi xuddi shu tanlanmani va maʼnosi bir xil boʻlgan ikkita soʻrovni olamiz. Birinchisi — «ish vaqtining normal davomiyligi», va bunda bir yuz sakson ikkinchi modda olti butun yuzdan yetmish uch ball bilan birinchi oʻrinda turadi.**
   *Now the same sample and two queries with the same meaning. The first is ish vaqtining normal davomiyligi, and Article one hundred eighty-two comes first, at six point seven three.*
   ▸ two query slips; the first one's score bars with 182 on top
23. **Ikkinchisi — «haftalik chegara». Bu yerda ikkala soʻz ham allaqachon mazmunli soʻzlar: «haftalik» va «chegara». Ularning hech biri tanlanmaning hech bir joyida uchramaydi, shuning uchun har bir modda aynan nol ball oladi.**
   *The second is haftalik chegara, the weekly limit. Both are content words already: haftalik and chegara. Neither appears anywhere in the sample, so every article scores exactly zero.*
   ▸ the second query; stopwords struck out; the two content words; five zero bars
24. **Bu yerda bir yuz sakson ikkinchi modda yomon tartiblangani yoʻq. Unga umuman yetib boʻlmaydi: indeks nol ball qoʻygan hujjatni chegara qiymat ham, qayta saralovchi ham yuzaga chiqara olmaydi, key ni qanchalik oshirmaylik, natija oʻzgarmaydi.**
   *Article one hundred eighty-two is not ranked badly here. It is unreachable: no threshold, no reranker and no amount of k will surface a document the index scored zero.*
   ▸ Art. 182 behind a wall; threshold, reranker, k as three crossed-out keys
25. **Bu siyrak indeksning yagona, lekin halokatli kamchiligi. Birinchi pogʻona esa toʻliqlik uchun javob beradi, yaʼni u nimani oʻtkazib yuborsa, keyingi hech bir pogʻona uni tuzata olmaydi. Biz buni faqat beshta moddadan iborat tanlanmada koʻrsatdik, shuning uchun nima yetishmayotganini halol aytaylik.**
   *This is the one fatal gap of the sparse index, and the first stage owns recall, which means what it misses, nothing later can repair. We have only shown it on a five-article sample, so let's be honest about what is missing.*
   ▸ the pipeline of Lecture 5: first stage lit, a missing arrow to the reranker; REC note R1
26. **Sinf agentimizning haqiqiy Mehnat kodeksida bu soʻrovni hozircha koʻrsata olmaymiz, chunki agentda BM25 indeksi yoʻq. Bu yurish biz yozib olishimiz kerak boʻlgan birinchi yozuv, hozircha esa bu fikrni beshta moddadan iborat tanlanma asoslab turadi.**
   *On the class agent's real Labor Code, we cannot show this query yet, because the agent has no BM25 index. That run is the first recording we need, and for now the five-article sample carries the argument.*
   ▸ the grey 'recording needed' note R1 over an empty run frame

### 6-boʻlim · Section 6 — Indeksni buzadigan apostrof · The apostrophe that breaks your index
27. **Nol ball olishning ikkinchi yoʻli ham bor, va bu yoʻl jimgina ishlaydi. Oʻzbek lotin yozuvida oʻ va gʻ harflaridagi belgi yu plyus nol-ikki-bi-bi bilan, tutuq belgisi esa yu plyus nol-ikki-bi-si bilan yoziladi. Ikkalasi ham Yunikod harflari boʻlib, ularning toifasi el-em. Aski apostrofi, yaʼni yu plyus nol-nol-ikki-yetti esa tinish belgisi, uning toifasi pi-o.**
   *There is a second way to score zero, and this one is silent. Uzbek Latin writes the letters o and g with the mark U plus zero-two-B-B, and the tutuq belgisi with U plus zero-two-B-C. Both are Unicode letters, category L m. The ASCII apostrophe, U plus zero-zero-two-seven, is punctuation, category P o.*
   ▸ three marks with their code points and categories: two Lm in green, the ASCII one Po in red
28. **Bir-biriga oʻxshab koʻrinadigan uchta belgi bor, lekin ularning kod nuqtalari uch xil. Agar «oʻrtacha» soʻzini aski apostrofi bilan yozsak, standart soʻz shabloni uni ikkita tokenga ajratadi: «o» va «rtacha». Word dan nusxalab qoʻyilgan egri apostrof bilan ham xuddi shunday boʻladi.**
   *Three marks that look alike, and three different code points. Typed with the ASCII apostrophe, the word oʻrtacha is split by the standard word pattern into two tokens, o and rtacha, and the same happens to the curly mark pasted from Word.*
   ▸ the word written three ways and the tokens each gives: one, two, two; the matches column
29. **Haqiqiy Mehnat kodeksimizda «oʻrtacha» soʻzi besh yuz sakson bitta moddaning ellik oltitasida yaxlit token sifatida uchraydi. Apostrof bilan yozilib, shu tarzda boʻlinib ketsa, u ularning birortasini ham topmaydi.**
   *On our real Labor Code the word oʻrtacha, average, is a whole token in fifty-six of the five hundred eighty-one articles. Typed with an apostrophe and split like this, it finds none of them.*
   ▸ 581 article squares, 56 lit for the corpus spelling; 0 lit for the typed one; the real-corpus tag
30. **Normallashtirish buni tuzatmaydi. En-ef-si, en-ef-di, en-ef-key-si va en-ef-key-di — toʻrttalasi ham bu belgini aynan avvalgidek qoldiradi, chunki u biror harfning bezatilgan shakli emas, balki mustaqil harfdir.**
   *Normalisation does not fix this. NFC, NFD, NFKC and NFKD all leave that mark exactly as it was, because it is a letter in its own right, not a decorated form of anything.*
   ▸ four normal forms as four chips, each returning the same word unchanged
31. **Xatolik korpus bilan soʻrovni turlicha normallashtirishdan kelib chiqadi. Sinf agentimiz corpus.py faylida ikkala tomonni allaqachon bitta belgiga keltiradi, shuning uchun klaviaturada yozilgan soʻrov ham oʻz moddasini topadi. Biz ikkala tomonni bitta qoida bilan bitta belgiga keltiramiz va buni test bilan tekshiramiz.**
   *The bug is normalising the corpus and the query differently. Our class agent already folds both sides to one character in corpus.py, and a query typed on a keyboard still finds its article. We fold both sides with one rule, and we test it.*
   ▸ a fold box taking the three spellings to one; the corpus side and the query side both through it
32. **Demak, tayanch natija beradigan bu usul ikki holatda ishlamay qoladi: boshqacha ifodada va imloda. Birinchisi — aynan zich qidiruv yopish uchun yaratilgan boʻshliq. Keling, bi-enkoder buni qanday qilishini koʻraylik.**
   *So the baseline has two ways to fail: a paraphrase, and a spelling. The first is the gap that dense retrieval exists to close. Let's see how a bi-encoder does it.*
   ▸ the two failures as two chips; the first one lit

### 7-boʻlim · Section 7 — Bi-enkoder nega kerak? · Why do we need a bi-encoder?
33. **Soʻzlarning mos kelmasligini tuzatishning birinchi xayolga keladigan, eng tabiiy yoʻli shunday: soʻrov va moddani modelga birga beramiz, u ikkalasini birga oʻqib, ularning mosligini baholaydi. Bu kross-enkoder deb ataladi, va u biz qura oladigan eng aniq usuldir.**
   *The obvious fix for the lexical gap is to let a model read the query and the article together and judge the match. That is a cross-encoder, and it is the most accurate thing we know how to build.*
   ▸ query and article slips side by side entering one encoder box, a score out
34. **Biroq birinchi pogʻona sifatida undan foydalanib boʻlmaydi. Bitta juftlikni baholash uchun modeldan bir marta oʻtkazish kerak, juftlik esa har bir soʻrov bilan oʻzgaradi, shuning uchun hech narsani oldindan hisoblab boʻlmaydi.**
   *It is also unusable as a first stage. Judging a pair takes one forward pass, and the pair changes with every query, so nothing can be precomputed.*
   ▸ the query changes; every pair box turns red; nothing stored
35. **Kurs loyihasi korpusi uchun bu bitta savolga yetti ming uch yuz oltmish sakkiz marta modeldan oʻtkazish degani, foydalanuvchi esa shu paytda javobni kutib turibdi.**
   *For the capstone corpus that is seven thousand three hundred sixty-eight model passes for one question, and a user is waiting.*
   ▸ a counter running to 7,368 passes beside a clock
36. **Bi-enkoder bundan ataylab voz kechadi. Biz soʻrov va moddani alohida kodlaymiz, shuning uchun har bir modda faqat bir marta, oflayn kodlanadi, soʻrov esa modeldan bir marta oʻtkazish va bir talay skalyar koʻpaytmaga aylanadi.**
   *A bi-encoder gives that up on purpose. We encode the query and the article separately, so every article is encoded once, offline, and a query becomes one pass plus a pile of dot products.*
   ▸ the articles pass through an encoder once into a stored shelf of vectors; the query passes once; dot products
37. **Mana ikki yondashuv yonma-yon. Bu maʼruzadagi qolgan hamma narsa ular orasidagi shu farqdan kelib chiqadi.**
   *Here are the two designs side by side. Everything else in this lecture follows from that gap.*
   ▸ the slide's picture: bi-encoder (two towers, dot product) above, cross-encoder (concatenated, times N) below

### 8-boʻlim · Section 8 — Embedding, bi-enkoder, kosinus oʻxshashlik · Embedding, bi-encoder, cosine similarity
38. **Uchta atama bilan tanishamiz. Embedding, yaʼni vektor tasvir — bu matn parchasini ifodalaydigan, uzunligi qatʼiy belgilangan vektor. U shunday quriladiki, vektor fazosidagi yaqinlik maʼnodagi yaqinlikni bildiradi. Bizning misolimizda bir yuz sakson ikkinchi modda di ta sondan iborat bitta vektorga aylanadi.**
   *Three words. An embedding is a fixed-length vector that stands for a piece of text, built so that nearness in the vector space means nearness in meaning. Here, Article one hundred eighty-two becomes one vector of d numbers.*
   ▸ Article 182 slip -> a column of d numbers; a small map where near texts are near
39. **Bi-enkoder enkoderdan ikki marta alohida oʻtkazishdan iborat boʻlib, bu ikki oʻtkazish bir-birining kirishini hech qachon koʻrmaydi, natija esa skalyar koʻpaytma bilan baholanadi. Bizning misolimizda bitta enkoder savollarni, ikkinchisi esa moddalarni kodlaydi.**
   *A bi-encoder is two encoder passes that never see each other's input, scored by a dot product. Here, one tower encodes questions and one tower encodes articles.*
   ▸ two towers labelled question and article, a dot product between their outputs
40. **Kosinus oʻxshashlik — bu birlik vektorlarning skalyar koʻpaytmasi, yaʼni uzunlikni hisobga olmagan holda ular orasidagi burchak. Nega uzunlikni hisobga olmaymiz? Chunki uzun modda faqat uzunligi tufayli qisqa moddadan yuqori ball olmasligi kerak.**
   *Cosine similarity is the dot product of unit-length vectors: the angle between them, ignoring length. Why ignore length? Because a long article should not outscore a short one for being long.*
   ▸ two vectors with the angle marked; the formula; a long and a short vector with the same angle
41. **Agar indekslash paytida vektorlarni bir marta normallashtirsak, kosinus skalyar koʻpaytmaning oʻziga aylanadi, shuning uchun kutubxonalar bizdan birlik vektorlarni saqlashni soʻraydi. Xoʻp, endi har bir yondashuvning narxini koʻraylik.**
   *If we normalise once at index time, cosine is the dot product, which is why libraries ask us to store unit vectors. So now the cost of each design.*
   ▸ vectors scaled to the unit circle; cosine = dot product

### 9-boʻlim · Section 9 — Har bir yondashuvning narxi · The cost of each design
42. **Bi-enkoder enkoderdan en marta oʻtkazishni bir marta, oflayn bajaradi, soʻngra har bir soʻrov uchun modeldan bir marta oʻtkazish va en ta skalyar koʻpaytmani bajaradi. Skalyar koʻpaytma esa model emas, oddiy arifmetika.**
   *A bi-encoder runs N encoder passes once, offline, and then, for every query, one pass plus N dot products. A dot product is arithmetic, not a model.*
   ▸ two rows: offline (N passes once), per query (1 pass + N dot products)
43. **Kross-enkoder esa har bir soʻrov uchun enkoderdan en marta oʻtkazadi, va bu har bir soʻrovda, cheksiz takrorlanadi.**
   *A cross-encoder runs N encoder passes per query, for every query, forever.*
   ▸ the same rows for the cross-encoder; the per-query cell repeats
44. **Yetti ming uch yuz oltmish sakkizta moddada bu bir marta oʻtkazishga qarshi yetti ming uch yuz oltmish sakkiz marta oʻtkazish degani. Million moddada esa birga qarshi million.**
   *At seven thousand three hundred sixty-eight articles, that is one pass against seven thousand three hundred sixty-eight. At a million articles, it is one against a million.*
   ▸ the slide's log-log cost picture redrawn: a flat bi-encoder line, a rising cross-encoder line, the two sizes marked
45. **Shuning uchun ikkalasidan ham foydalanamiz. Bi-enkoder eng yuqoridagi bir necha oʻnta moddani topadi, kross-enkoder esa faqat ularni qayta tartiblaydi: bu oʻtgan maʼruzadagi qayta saralash pogʻonasi. Shunday qilib, aniqlikka narxi bizga maqbul boʻlgan joyda erishamiz.**
   *So we use both. A bi-encoder retrieves the top few dozen, and a cross-encoder reorders only those: that is the reranking stage of the last lecture. We get accuracy where it is affordable.*
   ▸ the two-stage pipeline: bi-encoder top k -> cross-encoder -> final
46. **Keling, toʻxtab oʻylab koʻraylik: korpus yetti ming uch yuz oltmish sakkizta moddadan bir million moddagacha oʻssa, har bir yondashuvda bitta soʻrov uchun modeldan oʻtkazishlar soni qanchaga koʻpayadi?**
   *Let's stop and think: when the corpus grows from seven thousand three hundred sixty-eight articles to a million, how many more passes does one query cost each design?*
   ▸ pause card
47. **Bi-enkoder uchun hech narsa oʻzgarmaydi: baribir bir marta oʻtkazish, faqat skalyar koʻpaytmalar koʻpayadi. Kross-enkoder uchun esa yetti ming uch yuz oltmish sakkiz oʻrniga million marta oʻtkazish kerak, yaʼni taxminan bir yuz oʻttiz olti baravar koʻproq.**
   *For the bi-encoder, nothing changes: still one pass, plus more dot products. For the cross-encoder, a million passes instead of seven thousand three hundred sixty-eight, about one hundred thirty-six times more.*
   ▸ the two answers: 1 -> 1 pass; 7,368 -> 1,000,000 with x136

### 10-boʻlim · Section 10 — Kontrastiv oʻqitish nega ishlaydi? · Why does contrastive training work?
48. **Oʻqitilmagan enkoderda savolni unga javob beradigan moddaning yoniga qoʻyish uchun hech qanday sabab yoʻq, chunki ular bir-biriga oʻxshamaydi. Bu bogʻliqlikni modelga oʻrgatish kerak.**
   *An untrained encoder has no reason to put a question near the article that answers it, because they do not look alike. That correspondence has to be taught.*
   ▸ a question slip and its article far apart in a scatter of random points
49. **Oʻqitish signali — bu juftliklar, yaʼni savol va unga javob beradigan modda. Har bir juftlikni bir-biriga yaqinlashtiramiz, qolgan hamma narsani esa uzoqlashtiramiz. Bunda moslik darajalari ham, tartib boʻyicha belgilanganlar ham kerak emas.**
   *The training signal is pairs: a question and the article that answers it. We pull each pair together and push everything else apart. No relevance grades and no ranking labels are needed.*
   ▸ pairs drawn together by arrows, others pushed away
50. **Paket ichidagi manfiy misollar qolgan hamma narsani bepul qilib beradi. Oltmish toʻrt juftlikdan iborat paketda har bir savolning oʻz moddasi bor, bundan tashqari, xuddi shu paketda yana oltmish uchta boshqa modda turibdi. Biz oltmish toʻrttasining hammasiga ball qoʻyamiz, kross-entropiyani qoʻllaymiz, va toʻgʻri modda yutishi kerak.**
   *In-batch negatives make everything else free. In a batch of sixty-four pairs, each question already has its own article, plus sixty-three others sitting in the same batch. We score all sixty-four, apply cross-entropy, and the correct one must win.*
   ▸ a 64-by-64 score grid, a bright diagonal and one row highlighted; 63 negatives
51. **Demak, oltmish toʻrt juftlikli paket enkoderdan bir yuz yigirma sakkiz marta oʻtkazishni talab qiladi, va natijada oltmish toʻrtta tasniflash masalasi hosil boʻladi, ularning har birida oltmish toʻrttadan nomzod bor.**
   *So a batch of sixty-four costs one hundred twenty-eight encoder passes, and yields sixty-four classification problems over sixty-four candidates each.*
   ▸ two counts: 128 passes, 64 problems of 64 candidates
52. **Bu yerda kattaroq paket yaxshiroq oʻqitish demakdir: har bir qadamda manfiy misollar koʻproq boʻladi, har bir juftlik uchun kodlash xarajati esa oshmaydi. Keling, tushunganimizni tekshirib koʻraylik.**
   *Bigger batches are better training here: more negatives per step, with no extra encoding cost per pair. So let's check our understanding.*
   ▸ the batch grows; negatives per question grow with it
53. **Keling, toʻxtab oʻylab koʻraylik: agar paketni ikki baravar, yaʼni bir yuz yigirma sakkiz juftlikkacha kattalashtirsak, bu enkoderdan necha marta oʻtkazish boʻladi, va har bir savol nechta manfiy misol oladi?**
   *Let's stop and think: if we double the batch to one hundred twenty-eight, how many encoder passes is that, and how many negatives does each question get?*
   ▸ pause card
54. **Ikki yuz ellik olti marta oʻtkazish, va har bir savol uchun bir yuz yigirma yettita manfiy misol. Oʻtkazishlar ikki baravar koʻpayadi, manfiy misollar soni ham deyarli aynan ikki baravar oshadi.**
   *Two hundred fifty-six passes, and one hundred twenty-seven negatives for each question: twice the passes, and the number of negatives doubles as well, almost exactly.*
   ▸ the new counts beside the old ones

### 11-boʻlim · Section 11 — Qiyin manfiy misollar nega muhim? · Why hard negatives matter
55. **Bepul manfiy misollarning bitta kamchiligi bor. Paketdagi tasodifiy boshqa modda yillik taʼtil yoki mehnat shartnomasining shakli haqida boʻladi, ularni ish vaqti haqidagi savoldan ajratish esa juda oson. Shuning uchun maʼlum vaqtdan keyin gradient deyarli hech narsa tashimaydi.**
   *There is a flaw in free negatives. A random other article in the batch is about annual leave or contract form, and telling those apart from a working-hours question is trivial, so after a while the gradient carries almost nothing.*
   ▸ the question against easy negatives, far away, a tiny loss bar
56. **Qiyin manfiy misollar — bu toʻgʻridek koʻrinadigan, lekin aslida notoʻgʻri boʻlgan moddalar. Savol uchun BM25 ning eng yuqori natijalarini olamiz va ulardan etalon modda boʻlmaganlarini qoldiramiz. Bir yuz sakson uchinchi modda, yaʼni ish vaqtining qisqartirilgan davomiyligi haqidagi modda, uch butun yuzdan yigirma toʻqqiz ball olib, bir yuz sakson ikkinchi moddadan ancha ortda qolgan edi: bizning soʻrovimiz uchun aynan shu modda qiyin manfiy misoldir.**
   *Hard negatives are articles that look right and are not. We fetch the BM25 top results for the question and keep the ones that are not the gold article. Article one hundred eighty-three, the reduced duration of working time, scored three point two nine, well behind Article one hundred eighty-two: it is exactly this for our query.*
   ▸ BM25 top list for the question: 182 gold, 183 marked as the hard negative; the sample scores beside them
57. **Karpuxin va uning hamkasblari ikki ming yigirmanchi yilda DPR modelini aynan shunday oʻqitgan: etalon juftlik, BM25 dan olingan bitta qiyin manfiy misol, hamda paket ichidagi manfiy misollar. Ularning maʼlum qilishicha, ochiq sohali savollarga javob berish benchmarklarida bu model eng yuqoridagi yigirmatalik boʻyicha aniqlikda BM25 ni toʻqqizdan oʻn toʻqqiz foiz punktigacha ortda qoldirgan.**
   *Karpukhin and colleagues trained DPR this way in twenty twenty: the gold pair, one BM25 hard negative, plus the in-batch negatives. They report beating BM25 by nine to nineteen points of top-twenty retrieval accuracy across open-domain question-answering benchmarks.*
   ▸ the DPR training example: gold + one hard negative + in-batch; a range bar 9 to 19 points; the paper citation
58. **Bu biz uchun nimani anglatishiga eʼtibor beraylik: biz birinchi boʻlib qurgan siyrak indeks zich modelni oʻqitganimizda tashlab yuborilmaydi. U oʻqitish uchun berilganlarni hosil qiladi.**
   *Note what that implies for us: the sparse index we built first is not thrown away when we train a dense model. It generates the training data.*
   ▸ the BM25 box feeding the training set of the dense model
59. **Mana shu bilan nolinchi qismni tugatamiz: unda bi-enkoderni koʻrib chiqdik. Biroq bi-enkoder bir andoza boʻlib, har bir model oilasi uni oʻzicha toʻldiradi. Bu birinchi qismning mavzusi.**
   *That is the bi-encoder in part zero. But it is a template, and every model family fills it differently. That is part one.*
   ▸ the template box with four family names around it

## Part 1 — Model oilalari va gibrid qidiruv · Model families and hybrid retrieval
▸ part card "Part 1 · Model families and hybrid retrieval"

### 12-boʻlim · Section 12 — Nega embedding modellari shuncha koʻp? · Why are there so many embedding models?
60. **Nolinchi qismdagi retsept, yaʼni alohida kodlash va kontrastiv oʻqitish, bitta model emas. U bir andoza boʻlib, har bir model oilasi uni oʻzicha toʻldiradi.**
   *The recipe of part zero, encode separately and train contrastively, is not one model. It is a template, and every family fills it differently.*
   ▸ the template: encode apart + contrastive; four slots to fill
61. **E5 modelini Vang va uning hamkasblari ikki ming yigirma ikkinchi yilda taklif qilgan. U katta hajmda yigʻilgan zaif nazoratli juftliklarda oʻqitiladi va bizdan kirishlarning oldiga «query» yoki «passage» soʻzini qoʻshishni soʻraydi, shunda bitta model ikkala enkoder vazifasini ham bajara oladi.**
   *E5, from Wang and colleagues in twenty twenty-two, trains on weakly supervised pairs mined at scale, and asks us to prefix inputs with query or passage, so one model can play both towers.*
   ▸ E5 card: weak pairs at scale; the two prefixes query: and passage: on two slips
62. **GTE modelini Li va uning hamkasblari ikki ming yigirma uchinchi yilda taklif qilgan. U koʻp bosqichli kontrastiv oʻqitishdan foydalanadi: avval keng qamrovli dastlabki oʻqitish, soʻngra nazoratli qoʻshimcha oʻqitish (fine-tuning).**
   *GTE, from Li and colleagues in twenty twenty-three, uses multi-stage contrastive training: broad pretraining, followed by supervised fine-tuning.*
   ▸ GTE card: two stages, broad then supervised
63. **BGE-M3 modelini Chen va uning hamkasblari ikki ming yigirma toʻrtinchi yilda taklif qilgan. U koʻp tilli va koʻp funksiyali model boʻlib, bir vaqtning oʻzida zich vektor, siyrak soʻz vaznlari va koʻp vektorli chiqishni beradi. Shunday qilib, gibrid qidirib topish uchun uchta emas, bitta model kifoya qiladi.**
   *BGE-M3, from Chen and colleagues in twenty twenty-four, is multilingual and multi-functional: one model that emits a dense vector, sparse term weights and multi-vector output at once. So hybrid retrieval needs one model, instead of three.*
   ▸ BGE-M3 card: one encoder, three outputs (dense, sparse, multi-vector)
64. **Tashqi xizmat sifatida ishlaydigan modellar, jumladan OpenAI ning embedding modellari, qulaylik uchun nazoratdan voz kechadi: oʻzimiz ishga tushiradigan vaznlar yoʻq, lekin oflayn rejim ham yoʻq, va versiyalar orasida nima oʻzgarganini tekshirib boʻlmaydi.**
   *Hosted APIs, OpenAI's embedding models among them, trade control for convenience: there are no weights to run, but there is no offline mode, and no way to inspect what changed between versions.*
   ▸ hosted card: convenience ticked; offline mode and inspection crossed
65. **Tanlov shuncha koʻp boʻlsa, qaysi birini qanday tanlaymiz? Odatiy javob — reyting jadvali, shuning uchun keling, uni oʻqishni oʻrganaylik.**
   *With so many choices, how do we pick? The usual answer is a leaderboard, so let's learn to read one.*
   ▸ four cards side by side; a leaderboard icon

### 13-boʻlim · Section 13 — MTEB reyting jadvalini qanday oʻqiymiz? · How to read MTEB
66. **MTEB, yaʼni Myunnigof va uning hamkasblari ikki ming yigirma ikkinchi yilda yaratgan katta hajmli matn embeddinglari benchmarki, sakkizta vazifalar oilasini qamrab oladigan yagona reyting jadvalidir. Bu oilalar orasida qidirib topish, klasterlash, tasniflash va semantik oʻxshashlik bor, va ular oʻnlab berilganlar toʻplamlari hamda koʻplab tillarni oʻz ichiga oladi.**
   *MTEB, the Massive Text Embedding Benchmark of Muennighoff and colleagues from twenty twenty-two, is one leaderboard that covers eight task families, including retrieval, clustering, classification and semantic similarity, across dozens of datasets and many languages.*
   ▸ a leaderboard table with eight task-family columns; four names lit
67. **Bu jadval nega kerak? Semantik oʻxshashlik uchun sozlangan model qidirib topishda oʻrtamiyona natija koʻrsatishi mumkin, yagona oʻrtacha qiymat esa buni yashirib qoʻyadi.**
   *Why does it exist? A model tuned for semantic similarity can be mediocre at retrieval, and a single average hides that.*
   ▸ two models with the same average, different retrieval columns
68. **Shuning uchun biz oʻrtacha qiymatni emas, qidirib topish ustunini oʻqiymiz. Biz qidirib topuvchi quryapmiz, qolgan yettita vazifalar oilasi esa boshqalarning muammosi.**
   *So we read the retrieval column, not the average. We are building a retriever, and the other seven task families are someone else's problem.*
   ▸ the retrieval column lit, the other seven dimmed
69. **Ketma-ketlik uzunligi chegarasini ham tekshiramiz. Besh yuz oʻn ikki tokendan keyingisini kesib tashlaydigan model uzun moddalarni jimgina ikkiga boʻlib qoʻyadi, u saqlab qolgan yarmi esa savolga javob beradigan yarmi boʻlmasligi mumkin.**
   *We check the sequence limit. A model that truncates at five hundred twelve tokens silently cuts long articles in half, and the half it keeps may not be the half that answers the question.*
   ▸ an article bar cut at 512 tokens; the kept half and the lost half
70. **Bir ballning narxini ham tekshiramiz. Bir ball yaxshiroq, lekin oʻlchami toʻrt baravar katta model indeks uchun toʻrt baravar koʻp xotira talab qiladi. Keyingi maʼruzada buni aniq son bilan hisoblaymiz.**
   *And we check the cost of a point. A model one point better but with four times the dimension costs four times the index memory. The next lecture puts a number on that.*
   ▸ two bars of index memory: the better model's is four times taller

### 14-boʻlim · Section 14 — Nega MTEB bizning savolimizga javob bera olmaydi? · Why MTEB cannot answer your question
71. **Reyting jadvali oʻz ichiga olgan berilganlar toʻplamlarini oʻlchaydi, bizning korpusimiz esa ular orasida yoʻq.**
   *A leaderboard measures the datasets it contains, and ours is not one of them.*
   ▸ a circle of benchmark datasets with our corpus outside
72. **Birinchisi — soha tafovuti. Qonun matni qidirib topish uchun muhim boʻlgan har bir jihatdan veb-matndan farq qiladi: qolipga tushgan iboralar, koʻp oʻzaro havolalar, uzun gaplar, hamda boshqa joyda oddiy, bu yerda esa atama boʻlgan soʻzlar.**
   *First, the domain gap. Legal drafting is unlike web text in every way that matters for retrieval: fixed phrasing, heavy cross-reference, long sentences, and words that are ordinary elsewhere and technical here.*
   ▸ four chips: fixed phrasing, cross-reference, long sentences, technical words
73. **Ikkinchisi — til tafovuti. BGE-M3 mualliflari yuzdan ortiq tilni qoʻllab-quvvatlashini maʼlum qiladi. Bu qoʻllab-quvvatlash oʻzbek tili uchun yaxshimi yoki yoʻqmi, bu savolga hech bir chop etilgan baholash javob bermaydi, chunki oʻzbek tiliga xos qidirib topish benchmarki mavjud emas.**
   *Second, the language gap. BGE-M3 reports support for over a hundred languages. Whether that support is good for Uzbek is something no published evaluation answers, because no Uzbek-specific retrieval benchmark exists.*
   ▸ a languages list with Uzbek and a question mark; 'no benchmark'
74. **Demak, buni oʻzimiz oʻlchaymiz. Oʻzbek tilidagi huquqiy korpusda ikki yoki uchta embedding modeli uchun key dagi toʻliqlikni hisoblab bergan jamoa hali hech kim chop etmagan sonni olgan boʻladi. Bu haqiqiy ilmiy hissa, va bu bitta bosqichning ishi.**
   *So we measure it. A team that reports recall at k for two or three embedding models on an Uzbek legal corpus has produced a number nobody has published. That is a genuine contribution, and it is a sprint's work.*
   ▸ an empty recall table: rows for models, columns for k; REC note R2
75. **Sinf agentimiz uchun bunday jadval hali mavjud emas, va biz uni oʻylab topmaymiz. Bu biz yozib olishimiz kerak boʻlgan ikkinchi yozuv.**
   *That table does not exist yet for our class agent, and we will not make one up. It is the second recording we need.*
   ▸ the grey 'recording needed' note R2 on the empty table

### 15-boʻlim · Section 15 — Kechiktirilgan oʻzaro taʼsir: ColBERT · Late interaction: ColBERT
76. **Nega har bir moddaga bitta vektor berish axborotni yoʻqotadi? Bi-enkoder savolni bilishidan oldin butun moddani di ta songa siqadi. Savol uchun muhim boʻlgan hamma narsa shu siqishdan omon chiqishi kerak edi.**
   *Why does one vector per article lose information? A bi-encoder compresses a whole article into d numbers before it knows the question. Everything the question cared about had to survive that compression.*
   ▸ an article with three topics squeezed into one point
77. **Ish vaqti, ish beruvchining ish jadvalini tuzish majburiyati va istisnolarni qamrab oladigan modda bitta nuqtaga aylanadi. Shu uchtadan istalgan biri haqidagi savol uchalasining oʻrtachasi bilan solishtiriladi.**
   *An article that covers working hours, the employer's scheduling duty and exceptions becomes one point. A question about any one of those three is compared against the average of all three.*
   ▸ three coloured topic arrows averaged into one; a question aimed at one of them
78. **Kross-enkoderda bunday muammo yoʻq, chunki u avval savolni oʻqiydi. Lekin nolinchi qismda koʻrdikki, u birinchi pogʻona boʻla olmaydi.**
   *A cross-encoder has no such problem, because it reads the question first. But part zero showed that it cannot be a first stage.*
   ▸ the cross-encoder box with a cross on 'first stage'
79. **Kechiktirilgan oʻzaro taʼsir — bu murosali yechim: har bir token uchun bittadan vektor saqlaymiz, ular hamon alohida kodlanadi, solishtirishni esa keyinga, shu vektorlar ustida bajariladigan arzon amalga qoldiramiz.**
   *Late interaction is the compromise: we keep one vector per token, still encoded independently, and postpone the comparison to a cheap operation over those vectors.*
   ▸ an article row of token vectors, a query row of token vectors, a comparison step in the middle
80. **ColBERT modelini Xattob va Zaxariya ikki ming yigirmanchi yilda taklif qilgan. U MaxSim yordamida ball qoʻyadi: soʻrovdagi har bir token uchun hujjatning istalgan joyidan unga eng yaxshi mos keladiganini olamiz va bularni qoʻshib chiqamiz.**
   *ColBERT, by Khattab and Zaharia in twenty twenty, scores with MaxSim: for each query token, we take its best match anywhere in the document, and add those up.*
   ▸ the MaxSim formula; each query token with an arrow to its best document token
81. **Bizning misolimizda soʻrovdagi «vaqtining» tokeni bir yuz sakson ikkinchi moddadagi «vaqtining» tokenini toʻgʻridan-toʻgʻri topadi. Moddaning yagona oʻrtacha vektori shu tomonga ogʻgan boʻlishiga umid qilishimizga hojat qolmaydi.**
   *Here, the query token vaqtining finds vaqtining in Article one hundred eighty-two directly, instead of hoping that the article's one average vector leaned that way.*
   ▸ query tokens working, hours, week with arrows to the same tokens in the Art. 182 sentence; the illustrative-shape frame
82. **Muhim joyida u hamon bi-enkoder: hujjat tomoni soʻrovni hech qachon koʻrmaydi, shuning uchun u bir marta, oldindan hisoblanadi. Faqat solishtirish keyinga qoldiriladi, nomidagi «kechiktirilgan» soʻzi ham shundan. Xoʻsh, buni saqlash qanchaga tushadi?**
   *It is still a bi-encoder where it counts: the document side never sees the query, so it is precomputed once. Only the comparison is deferred, hence the word late. And what does it cost to store?*
   ▸ the document side precomputed, the query side live; the 'late' step marked

### 16-boʻlim · Section 16 — Kechiktirilgan oʻzaro taʼsirning narxi · What late interaction costs
83. **Keling, hisoblab koʻraylik. Kurs loyihasi korpusida yetti ming uch yuz oltmish sakkizta modda va taxminan toʻqqiz yuz yetmish bir ming soʻz bor, yaʼni har bir moddaga taxminan bir yuz oʻttiz ikki soʻzdan toʻgʻri keladi.**
   *Let's do the arithmetic. The capstone corpus has seven thousand three hundred sixty-eight articles and about nine hundred seventy-one thousand words, which is roughly one hundred thirty-two words per article.*
   ▸ three numbers: articles, words, words per article; the division
84. **Har bir moddaga bitta vektor beramiz: di bir ming yigirma toʻrtga teng, sonlar float oʻn olti formatida, har biri ikki bayt. Bunda yetti ming uch yuz oltmish sakkizni bir ming yigirma toʻrtga va ikki baytga koʻpaytiramiz, va taxminan oʻn besh megabayt chiqadi. Bu har qanday joyga sigʻadi.**
   *One vector per article, with d equal to one thousand twenty-four numbers in float sixteen, two bytes each, takes seven thousand three hundred sixty-eight times one thousand twenty-four times two bytes, about fifteen megabytes. That fits anywhere.*
   ▸ the product written out; a small block of 15 MB
85. **Har bir tokenga bitta vektor bersak esa, xuddi shu korpus va xuddi shu di uchun, har bir soʻzga taxminan bir butun oʻndan toʻrt token hisobidan, taxminan bir butun oʻndan toʻrt million vektor boʻladi. Bu taxminan ikki butun oʻndan sakkiz gigabayt, yaʼni xuddi shu matn uchun qariyb bir yuz sakson besh baravar koʻp.**
   *One vector per token, on the same corpus and the same d, is roughly one point four million vectors, at about one point four tokens a word. That is about two point eight gigabytes, around one hundred eighty-five times more, for the same text.*
   ▸ a huge block of 2.8 GB beside the small one; x185; the tokens-per-word note
86. **Butun murosa bir qatorda shunday: kechiktirilgan oʻzaro taʼsir yagona vektor tashlab yuborgan tafsilotlarni qaytarib oladi va buning uchun indeks hajmi bilan toʻlaydi. ColBERTv2 modelini Santanam va uning hamkasblari ikki ming yigirma ikkinchi yilda taklif qilgan, va u asosan shu narxni siqish orqali kamaytirish uchun yaratilgan.**
   *That is the trade in one line: late interaction buys back the detail a single vector threw away, and pays for it in index size. ColBERTv2, by Santhanam and colleagues in twenty twenty-two, exists mainly to make that bill smaller through compression.*
   ▸ the trade: detail up, size up; ColBERTv2 shrinking the block
87. **Bu oʻlchamdagi korpus uchun ikkalasini ham koʻtara olamiz. Biz sezgiga qarab emas, oʻlchangan toʻliqlikka qarab tanlaymiz, va bir yuz sakson besh baravar farq korpus kattalashgan zahoti hal qiluvchi boʻlib qolishini qayd etamiz.**
   *For a corpus this size, either is affordable. We choose on measured recall, not on instinct, and we note that one hundred eighty-five times becomes decisive the moment the corpus does.*
   ▸ both blocks ticked affordable; the corpus grows and the big block overflows
88. **Keling, toʻxtab oʻylab koʻraylik: agar di ni ikki baravar, yaʼni ikki ming qirq sakkizgacha oshirsak, ikkala indeks hajmi bilan nima boʻladi, va ularning nisbati bilan nima boʻladi?**
   *Let's stop and think: if we doubled d to two thousand forty-eight, what happens to the two index sizes, and what happens to their ratio?*
   ▸ pause card
89. **Ikkala hajm ham ikki baravar oshadi, yaʼni taxminan oʻttiz megabaytgacha va taxminan besh butun oʻndan olti gigabaytgacha. Nisbat esa oʻzgarmaydi: u hamon taxminan bir yuz sakson besh, chunki di ikkalasida ham qatnashadi.**
   *Both sizes double, to about thirty megabytes and about five point six gigabytes, and the ratio does not move: it is still about one hundred eighty-five, because d appears in both.*
   ▸ the doubled blocks and the unchanged ratio

### 17-boʻlim · Section 17 — Gibrid qidiruv: siyrak va zich usul birgalikda · Hybrid retrieval: sparse and dense together
90. **Nega bizga ham siyrak, ham zich usul kerak? Bu ikki usul turli narsalarda xato qiladi, va bu xatolarning hech biri kam uchramaydi.**
   *Why do we need both sparse and dense? The two methods fail at different things, and neither failure is rare.*
   ▸ two circles, sparse failures and dense failures, barely overlapping
91. **Siyrak usul boshqacha ifodada xato qiladi. Nolinchi qismdagi ikkinchi soʻrov har bir moddada nol ball olgan edi, chunki foydalanuvchining soʻzlari qonun matnini tuzuvchining soʻzlari bilan bir xil emas edi.**
   *Sparse fails on paraphrase. The second query of part zero scored zero on every article, because the user's words were not the drafter's words.*
   ▸ the paraphrase query with five zero bars again; 'sparse fails'
92. **Zich usul esa aniq tokenlarda xato qiladi: «bir yuz sakson ikkinchi modda», sana, qonun raqami, kam uchraydigan qoʻshma soʻz. Bir ming yigirma toʻrt oʻlchamli oʻrtacha aynan shularni saqlab qolishga eng noqobil, huquqiy soʻrovda esa aynan shular eng koʻp uchraydi.**
   *Dense fails on exact tokens: Article one hundred eighty-two, a date, a statute number, a rare compound. These are precisely what a thousand-twenty-four-dimensional average is worst at preserving, and precisely what a legal query is most likely to contain.*
   ▸ an exact token 'Art. 182' squeezed into an average blob; 'dense fails'
93. **Ular bir-biridan mustaqil ravishda xato qiladi, va aynan shu foydali. Ulardan biri uddalay olmagan soʻrovni odatda ikkinchisi uddalaydi, shuning uchun ularning eng yuqoridagi key ta natijadan iborat roʻyxatlari birlashmasining toʻliqligi har biriniki alohida olingandagidan sezilarli darajada yuqori boʻladi.**
   *They also fail independently, which is the useful part. A query that defeats one is usually handled by the other, so the union of their top k lists has markedly better recall than either alone.*
   ▸ two top-k lists and their union covering the gold article
94. **Ikki tartiblangan roʻyxatni qanday birlashtiramiz? Eng oddiy yoʻl ishlamaydi. BM25 teskari hujjat chastotalari yigʻindisidan tuzilgan, chegaralanmagan ball qaytaradi, kosinus esa minus birdan birgacha boʻlgan qiymat qaytaradi. Ularni qoʻshsak, vaznlarni korpus statistikasi belgilaydi, va har bir soʻrov uchun turlicha belgilaydi.**
   *How do we combine two rankings? The obvious approach does not work. BM25 returns an unbounded score built from IDF sums, cosine returns something between minus one and one, and adding them lets the corpus statistics decide the weighting, differently for every query.*
   ▸ two score axes with different ranges; a plus sign crossed out
95. **Shuning uchun biz ballarni emas, oʻrinlarni birlashtiramiz. Oʻtgan maʼruzadagi oʻrinlarning teskari qiymatlari boʻyicha birlashtirish faqat hujjat har bir roʻyxatda egallagan oʻrindan foydalanadi: unda kalibrlash ham, sozlash ham kerak emas, eskirib qoladigan hech narsa ham yoʻq.**
   *So we fuse ranks, not scores. Reciprocal rank fusion, from the last lecture, uses only the position a document reached in each list: no calibration, no tuning, nothing to go stale.*
   ▸ two ranked lists -> positions only -> one fused list
96. **Yoki avval ball qoʻyib, keyin qayta saralaymiz: ikkala eng yuqoridagi key ta roʻyxatning birlashmasini olamiz, saralashdan oʻtganlarni esa kross-enkoder tartiblab chiqadi. Bu har bir hujjat uchun qimmat, lekin endi ular bor-yoʻgʻi bir necha oʻnta.**
   *Or we score, then rerank: we take the union of both top k lists and let a cross-encoder order the survivors. It is expensive per document, but now there are only a few dozen.*
   ▸ union list -> cross-encoder -> ordered; 'a few dozen'
97. **BGE-M3 ning hammasini bitta modelda bajarish haqidagi asosiy fikri shuki, uning zich va siyrak chiqishlari bitta enkoderdan keladi, shuning uchun ular hech boʻlmaganda birga oʻqitilgan, keyinchalik bir-biriga yopishtirib qoʻyilmagan.**
   *BGE-M3's argument for doing all this in one model is that its dense and sparse outputs come from the same encoder, so they are at least trained together, rather than bolted together.*
   ▸ BGE-M3 box with dense and sparse outputs from one encoder

### 18-boʻlim · Section 18 — Nega bu muhim: BM25 — ortda qoldirish kerak boʻlgan son; modelni tanlash · Why this matters: BM25 is the number to beat; choosing a model
98. **Kurs loyihasining ikkinchi bosqichi birinchi bosqichdagi tayanch natijamizga nisbatan key dagi toʻliqlik bilan baholanadi. Bu tayanch natija siyrak indeksdan olinadi, va qonun matnida u yaxshi boʻladi.**
   *Sprint two of the capstone is scored as recall at k against our sprint one baseline. That baseline is a sparse index, and on statute text it will be good.*
   ▸ the sprint timeline, sprint 2 lit; a recall@k comparison frame: sprint 1 baseline vs sprint 2
99. **Avvaliga zich qidiruv yutqazishini kutishimiz kerak. Bu yerda tayyor koʻp tilli model qolipga solingan huquqiy matnda, oʻzi deyarli oʻqitilmagan tilda ishlaydi, va u qonun matnini tuzuvchi soʻzlarni ataylab tanlagan korpusdagi kalit soʻzlar indeksiga qarshi chiqadi. Shunday sharoitda BM25 ning yutishi kodimizdagi xato emas, balki odatiy natija.**
   *Expect dense retrieval to lose at first. An off-the-shelf multilingual model, on formulaic legal text in a language it was barely trained on, against a keyword index on a corpus where the drafter chose the words deliberately: BM25 winning is the normal result, not a bug in our code.*
   ▸ BM25 bar ahead of a dense bar, labelled 'normal result'; shape only
100. **Topilgan natijaning oʻzi topshiriladigan ish boʻladi. «Bu yerda zich qidiruv BM25 ni ortda qoldirmadi, mana toʻliqlik jadvali» degan hisobot oʻlchanmagan «ortda qoldirdi» degan daʼvodan yaxshiroq. Gibrid usul esa odatda halol javob: u ehtiyot uchun qilingan yarim chora emas, balki ikki xil xato turi taqozo qiladigan yechim.**
   *The finding is the deliverable. Dense retrieval did not beat BM25 here, and here is the recall table, is a better report than an unmeasured claim that it did. And hybrid is usually the honest answer: not a hedge, but the design the two failure modes imply.*
   ▸ a report line and an ablation table skeleton: one row per configuration, recall@5 and recall@50 columns; REC note R2
101. **Embedding modelini tanlash generatsiya modelini tanlashdan alohida qaror. Agentimizning til modeli tashqi xizmat sifatida ishlaydi, lekin embedding modeli shunday boʻlishi shart emas.**
   *Choosing a model is a separate decision from generation. The agent's language model is a hosted API, but the embedding model need not be.*
   ▸ two boxes: generation model (hosted) and embedding model (open choice)
102. **Mahalliy variant ham maqbul. Yetti ming uch yuz oltmish sakkizta moddani, yaʼni taxminan bir butun oʻndan toʻrt million tokenni kodlash bir martalik ish boʻlib, biz uni noutbuk protsessorida taxminan bir soat deb baholaymiz. Biz buni oʻlchamaganmiz. Shundan keyin soʻrovlar bepul, oflayn boʻladi, va ularga boshqa birovning versiya oʻzgarishlari taʼsir qilmaydi.**
   *Local is viable. Encoding seven thousand three hundred sixty-eight articles, about one point four million tokens, is a one-time job that we estimate at roughly an hour on a laptop CPU. We have not measured that. After it, queries are free, offline and unversioned by anyone else.*
   ▸ a local box: one-time encode, about an hour (the slide's estimate, not measured: REC note R3); then free queries
103. **Tashqi xizmat sifatida ishlaydigan embedding modeli xuddi shu korpus uchun bir necha sent turishi kerak, bu ham oʻlchov emas, taxminiy baho, va u modelni yuklab olish zaruratini bartaraf etadi. Biroq bu indeksimiz jimgina boshqa birovning model versiyasiga bogʻliq boʻlib qolishini ham anglatadi.**
   *A hosted embedding API should cost cents for the same corpus, again an estimate and not a measurement, and it removes the download. It also means our index silently depends on someone else's model version.*
   ▸ a hosted box: cents, no download; a hidden version dependency
104. **Qaysi birini tanlamaylik, uning versiyasini qotirib qoʻyamiz va qayd etamiz. Embedding modelining oʻzgarishi indeksdagi har bir vektorni yaroqsiz qiladi, boshqa model bilan hisoblangan toʻliqlik qiymatini esa oʻtgan bosqichdagisi bilan solishtirib boʻlmaydi.**
   *Whatever we pick, we pin it and record it. An embedding model change invalidates every vector in the index, and a recall number computed under a different model is not comparable to last sprint's.*
   ▸ the index with a model-name stamp; a changed stamp turns every vector red
105. **Sinf agentimizda aynan shu qadamda birinchi pogʻona haqiqatga aylanadi: BM25 indeksi, embedding modeli va ikkalasining birlashtirilishi. U hali qurilmagan, shuning uchun biz uni faqat chizib koʻrsatamiz, kerak boʻlgan yozuv esa aynan uning ishlayotganini koʻrsatadigan yozuv boʻladi.**
   *In the class agent, this is the step where the first stage becomes real: a BM25 index, an embedding model, and a fusion of the two. It is not built yet, so we only draw it, and the recording needed is the one that shows it working.*
   ▸ the first-stage diagram: BM25 + embedding model -> fusion -> top fifty; dashed illustrative-shape frame; REC note R3

## Closing
106. **Mana shu bilan oltinchi maʼruzamizni tugatamiz. Nolinchi qismda koʻrdikki, BM25 kuchli tayanch natija boʻlib, uning ikki zaif joyi bor: boshqacha ifoda va imlo. Bi-enkoder esa korpus har bir soʻrov uchun emas, faqat bir marta kodlanadigan yagona yondashuvdir. Kontrastiv oʻqitish bepul solishtirishlar uchun paket ichidagi manfiy misollardan, hali ham biror narsa oʻrgatadigan solishtirishlar uchun esa BM25 dan olingan qiyin manfiy misollardan foydalanadi.**
   *With this we finish our sixth lecture. In part zero we saw that BM25 is a strong baseline with two ways to fail, a paraphrase and a spelling, that a bi-encoder is the only design where the corpus is encoded once instead of once per query, and that contrastive training uses in-batch negatives for free comparisons and BM25's hard negatives for the ones that still teach something.*
   ▸ recap rows: BM25 + two failures; bi-encoder 1 pass vs N; in-batch and hard negatives
107. **Birinchi qismda koʻrdikki, model oilalari bitta andozani toʻldiradi, reyting jadvali model bizning korpusimizda qanday ishlashini ayta olmaydi, kechiktirilgan oʻzaro taʼsir tafsilotlarni taxminan bir yuz sakson besh baravar katta indeks hajmi evaziga qaytarib oladi, gibrid qidirib topish esa odatiy tanlov, chunki siyrak va zich usullar turli soʻrovlarda xato qiladi.**
   *In part one we saw that the model families fill one template, that a leaderboard cannot say how a model does on our corpus, that late interaction recovers detail at about one hundred eighty-five times the index size, and that hybrid retrieval is the default, because sparse and dense fail on different queries.*
   ▸ recap rows: families and MTEB; late interaction x185; hybrid
108. **Bu maʼruza uchun adabiyotlar: Robertson va Zaragozaning BM25 haqidagi ishi, Karpuxin va uning hamkasblarining zich parchalarni qidirib topish haqidagi ishi, Xattob va Zaxariyaning ColBERT haqidagi ishi, Chen va uning hamkasblarining BGE-M3 haqidagi ishi, hamda Myunnigof va uning hamkasblarining MTEB haqidagi ishi. Keyingi maʼruzada koʻramizki, bu vektorlarning millionini millisekundlar ichida qidira olmagunimizcha, ulardan hech qanday foyda yoʻq: HNSW, IVF va koʻpaytmali kvantlash haqida gaplashamiz. Koʻrishguncha!**
   *The reading for this lecture is Robertson and Zaragoza on BM25, Karpukhin and colleagues on dense passage retrieval, Khattab and Zaharia on ColBERT, Chen and colleagues on BGE-M3, and Muennighoff and colleagues on MTEB. In the next lecture those vectors are useless until we can search a million of them in milliseconds: HNSW, IVF and product quantization. See you!*
   ▸ closing card "Lecture 7" and the reading list
