# Module 7, Lecture 6 — Dense retrieval and embedding models — English narration (draft 1, UK law, for approval)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's decision, 2026-10-17). The Uzbek version stays on the
Labor Code (`m7_lecture06.md`, its own approval, whose header holds the numbers table, the recordings needed R1-R3 and the slide discrepancies). The lecture,
its sections and its line numbers are the same in both, so the scenes are shared. Lines that differ from the Uzbek video's English gloss: 1.4, 2.11,
3.12-3.15, 5.22-5.24, 5.26, 6.27-6.31, 8.38, 11.56, 15.81, 17.92; every other line is word for word the same.

**The agent on screen is our class agent with `--law uk`** (`agents/class_agent/corpus_uk.py`) on the Working Time Regulations 1998 (WTR) and the National Minimum
Wage Act 1998 (NMWA), 118 provisions. Real on screen: the corpus, the recorded first step of `traces/uk/q1_week.json` (`search[maximum weekly working time]`,
WTR 4 first), BM25 computed on five real provisions (WTR 4, WTR 5A, WTR 13, WTR 19, NMWA 9), the curly-apostrophe count over the 118 provisions. The retrieval
steps are not built: R1-R3 carry the grey "recording needed" note. The narration spells numbers; the screen shows digits.

**Voice:** "we", never "you"; only the pause cards address the viewer.


---

## Lecture opening
▸ title card "Module 7 · Lecture 6" → "Dense retrieval and embedding models"
0. **Hello, dear friends, and welcome to the sixth lecture of module seven. In the last lecture we saw what happens after the first search: a cross-encoder reorders the fifty candidates, reciprocal rank fusion combines rankings, and HyDE, multi-hop retrieval and Self-RAG each repair one particular failure. All of it assumed a first stage that hands us those fifty.**
   ▸ title card "Module 7 · Lecture 6" -> "Dense retrieval and embedding models"; the Lecture 5 pipeline: first stage -> fifty candidates -> cross-encoder, the first stage box lit
1. **The last lecture ended with a promise: today we ask what the first stage actually is. We meet bi-encoders and contrastive training, and we ask why BM25 is a baseline worth beating. The lecture has two parts: in part zero we build the bi-encoder, from BM25 up to the training signal, and in part one we compare the model families and combine sparse and dense retrieval.**
   ▸ the first stage box opens into three chips: BM25, bi-encoder, contrastive training; then the two parts as chips: bi-encoders / model families and hybrid

## Part 0 — Bi-encoders and contrastive training
▸ part card "Part 0 · Bi-encoders and contrastive training"

### Section 1 — Why start with keyword search?
2. **The literature moved to dense retrieval, so it is tempting to skip the sparse baseline. We do not. On statute text a keyword index is fast, it needs no training, no GPU and no model download, and it is often hard to beat.**
   ▸ two columns: sparse (fast, no training, no GPU, no download) and dense (the literature's direction); the sparse column ticked
3. **Legal drafting is formulaic. A provision about working hours really does contain the words working time and hours per week, because the drafter was required to be unambiguous.**
   ▸ a slip with the words 'working time' and 'hours per week' lit inside a sentence of WTR 4 (the sample text)
4. **Our class agent from the first lecture already searches by keywords. In the recorded run, its search for maximum weekly working time put regulation four of the Working Time Regulations first, out of one hundred eighteen provisions. Today we replace that crude count with something principled.**
   ▸ the recorded first step of q1_week: the search action and the first observation line, WTR 4 first; the real-run tag; 118 provisions
5. **So BM25 is not the straw man of this lecture. It is the number the embedding model has to beat before it has earned its place in the pipeline.**
   ▸ a bar labelled BM25 with a finish line; 'to beat' on it
6. **And it is the honest starting point: we can build it in an afternoon, measure it, and only then find out whether the hard part is worth doing. So let's see how BM25 scores.**
   ▸ a timeline: build, measure, then decide; the third step greyed

### Section 2 — BM25: rarity times damped frequency
7. **BM25 scores a document against a query by adding up, for each query term, two things: how rare the term is across the corpus, and how often it appears in this document.**
   ▸ the score formula appears as a sum over query terms; two braces under it: how rare, how often
8. **The rarity is the IDF, the inverse document frequency. It is the natural logarithm of one plus N minus n of q plus a half, over n of q plus a half, where N is the number of articles and n of q is how many of them contain the term.**
   ▸ the IDF formula; N and n(q) lit; a rare term vs a common term as two bars
9. **The frequency part is f of q and D, the number of times the term occurs here, times k one plus one, over f plus k one times a length factor. The length factor is one minus b, plus b times the length of the document over the average length.**
   ▸ the frequency fraction; the length factor boxed
10. **Two knobs matter. The first, k one, controls how fast repeats stop helping, and it is typically between one point two and two. The second, b, controls how much we punish long documents, and it is typically zero point seven five.**
   ▸ two dials: k1 with the range, b with its typical value
11. **To make it concrete, we take a sample of five real provisions of our UK laws. The word weekly occurs once in regulation four, in its title. Let's rank all five.**
   ▸ the five real provisions as five slips (id and real title); the query word lit in the first one

### Section 3 — Worked example: ranking five articles
12. **Our sample is five real provisions from our two UK laws with an average length of two hundred seventy-four point six tokens, and the query is maximum weekly working time.**
   ▸ the query slip; five article slips with their topics; average length 15.2
13. **First, regulation four, maximum weekly working time, scores four point five. Second, regulation five A, the working time of young workers, scores four point one six, close behind. The other three, annual leave, domestic service and employers' records, score zero.**
   ▸ a ranked bar chart of the scores, three bars rising from the bottom
14. **Why does regulation four win, and only narrowly? Rarity again: the IDF of weekly is one point three eight six, because only regulation four contains it, and the IDF of working, time and maximum is zero point eight seven five, because two of the five provisions contain them. And regulation five A is far shorter, under a third of the length of regulation four, which is why its score is so close.**
   ▸ two IDF bars (week, working) with the counts of articles containing each (1 of 5, 3 of 5)
15. **Three provisions, annual leave, domestic service and employers' records, score exactly zero, because they share no query term at all. A sparse index does not rank them badly. It never sees them.**
   ▸ the two zero bars flagged; 'never sees them'
16. **Remember that last sentence, because it is the heart of the next section. Before we get there, one more look at the formula: why does BM25 damp repeated terms?**
   ▸ the ranking stays; the saturation question mark

### Section 4 — Why does BM25 damp repeated terms?
17. **An article that says working time ten times is not ten times more about working time. Raw counts would let one long, repetitive document dominate every query.**
   ▸ a long repetitive article slip outscoring a short precise one under raw counts
18. **So the k one term saturates. At k one equal to one point two, the first occurrence buys zero point four five of the maximum, the second takes it to zero point six three, and the tenth only to zero point eight nine.**
   ▸ a saturation curve against the raw-count line; points at the first, second and tenth occurrence with the slide's three values
19. **And b does the matching job for length: we divide by the length of the document over the average length, so a long article cannot win on sheer size.**
   ▸ a long article slip and a short one; the length ratio dividing the score
20. **Let's stop and think: at k one equal to one point two, what share of the maximum does the third occurrence buy, and how much does it add over the second?**
   ▸ pause card
21. **Three over three plus one point two is zero point seven one, so the third occurrence adds only about nine hundredths over the second. Each repeat helps a little less than the one before, and that is exactly what damping means.**
   ▸ the curve with the third point and the step from the second marked

### Section 5 — Real event: the query that returns nothing
22. **Now the same sample and two queries with the same meaning. The first is maximum weekly working time, and regulation four comes first, at four point five.**
   ▸ two query slips; the first one's score bars with WTR 4 on top
23. **The second is how long is the standard workweek. After stopwords are removed, the content words are standard and workweek. Neither appears anywhere in the sample, so every article scores exactly zero.**
   ▸ the second query; stopwords struck out; the two content words; five zero bars
24. **Regulation four is not ranked badly here. It is unreachable: no threshold, no reranker and no amount of k will surface a document the index scored zero.**
   ▸ WTR 4 behind a wall; threshold, reranker, k as three crossed-out keys
25. **This is the one fatal gap of the sparse index, and the first stage owns recall, which means what it misses, nothing later can repair. We have only shown it on a five-article sample, so let's be honest about what is missing.**
   ▸ the pipeline of Lecture 5: first stage lit, a missing arrow to the reranker; REC note R1
26. **On the class agent's real UK laws, we cannot show this query yet, because the agent has no BM25 index. That run is the first recording we need, and for now the five-article sample carries the argument.**
   ▸ the grey 'recording needed' note R1 over an empty run frame

### Section 6 — The apostrophe that breaks your index
27. **There is a second way to score zero, and this one is silent. Our UK laws are typeset with the curly apostrophe, U plus two-zero-one-nine, in worker's and employer's. Both are single characters, and Unicode files the curly one as category P f. The ASCII apostrophe that a keyboard types, U plus zero-zero-two-seven, is category P o.**
   ▸ two marks with their code points and categories: the curly one (the corpus) and the straight one (the keyboard)
28. **Two marks that look alike, and two different code points. A tokenizer that keeps an apostrophe inside the word sees the corpus spelling and the typed spelling of worker's as two tokens, so a match on one never finds the other.**
   ▸ the word worker's written with each mark, the tokens each gives, the matches column
29. **In our UK laws the word worker's, with the curly mark, is a token in thirty-nine of the one hundred eighteen provisions, and with the straight mark in just one. A query typed on a keyboard finds that one, and misses the other thirty-nine.**
   ▸ 118 provision squares, 39 lit for the corpus spelling and 1 for the straight one; the real-corpus tag
30. **Normalisation does not fix this. NFC, NFD, NFKC and NFKD all leave the curly mark exactly as it was, because it is a character in its own right, not a decorated form of the straight one.**
   ▸ four normal forms as four chips, each returning the same word unchanged
31. **The bug is normalising the corpus and the query differently. Our class agent already folds both sides to one character in corpus_uk.py, and a query typed on a keyboard still finds its provision. We fold both sides with one rule, and we test it.**
   ▸ a fold box taking both spellings to one; the corpus side and the query side both through it
32. **So the baseline has two ways to fail: a paraphrase, and a spelling. The first is the gap that dense retrieval exists to close. Let's see how a bi-encoder does it.**
   ▸ the two failures as two chips; the first one lit

### Section 7 — Why do we need a bi-encoder?
33. **The obvious fix for the lexical gap is to let a model read the query and the article together and judge the match. That is a cross-encoder, and it is the most accurate thing we know how to build.**
   ▸ query and article slips side by side entering one encoder box, a score out
34. **It is also unusable as a first stage. Judging a pair takes one forward pass, and the pair changes with every query, so nothing can be precomputed.**
   ▸ the query changes; every pair box turns red; nothing stored
35. **For the capstone corpus that is seven thousand three hundred sixty-eight model passes for one question, and a user is waiting.**
   ▸ a counter running to 7,368 passes beside a clock
36. **A bi-encoder gives that up on purpose. We encode the query and the article separately, so every article is encoded once, offline, and a query becomes one pass plus a pile of dot products.**
   ▸ the articles pass through an encoder once into a stored shelf of vectors; the query passes once; dot products
37. **Here are the two designs side by side. Everything else in this lecture follows from that gap.**
   ▸ the slide's picture: bi-encoder (two towers, dot product) above, cross-encoder (concatenated, times N) below

### Section 8 — Embedding, bi-encoder, cosine similarity
38. **Three words. An embedding is a fixed-length vector that stands for a piece of text, built so that nearness in the vector space means nearness in meaning. Here, Regulation four becomes one vector of d numbers.**
   ▸ WTR 4 slip -> a column of d numbers; a small map where near texts are near
39. **A bi-encoder is two encoder passes that never see each other's input, scored by a dot product. Here, one tower encodes questions and one tower encodes articles.**
   ▸ two towers labelled question and article, a dot product between their outputs
40. **Cosine similarity is the dot product of unit-length vectors: the angle between them, ignoring length. Why ignore length? Because a long article should not outscore a short one for being long.**
   ▸ two vectors with the angle marked; the formula; a long and a short vector with the same angle
41. **If we normalise once at index time, cosine is the dot product, which is why libraries ask us to store unit vectors. So now the cost of each design.**
   ▸ vectors scaled to the unit circle; cosine = dot product

### Section 9 — The cost of each design
42. **A bi-encoder runs N encoder passes once, offline, and then, for every query, one pass plus N dot products. A dot product is arithmetic, not a model.**
   ▸ two rows: offline (N passes once), per query (1 pass + N dot products)
43. **A cross-encoder runs N encoder passes per query, for every query, forever.**
   ▸ the same rows for the cross-encoder; the per-query cell repeats
44. **At seven thousand three hundred sixty-eight articles, that is one pass against seven thousand three hundred sixty-eight. At a million articles, it is one against a million.**
   ▸ the slide's log-log cost picture redrawn: a flat bi-encoder line, a rising cross-encoder line, the two sizes marked
45. **So we use both. A bi-encoder retrieves the top few dozen, and a cross-encoder reorders only those: that is the reranking stage of the last lecture. We get accuracy where it is affordable.**
   ▸ the two-stage pipeline: bi-encoder top k -> cross-encoder -> final
46. **Let's stop and think: when the corpus grows from seven thousand three hundred sixty-eight articles to a million, how many more passes does one query cost each design?**
   ▸ pause card
47. **For the bi-encoder, nothing changes: still one pass, plus more dot products. For the cross-encoder, a million passes instead of seven thousand three hundred sixty-eight, about one hundred thirty-six times more.**
   ▸ the two answers: 1 -> 1 pass; 7,368 -> 1,000,000 with x136

### Section 10 — Why does contrastive training work?
48. **An untrained encoder has no reason to put a question near the article that answers it, because they do not look alike. That correspondence has to be taught.**
   ▸ a question slip and its article far apart in a scatter of random points
49. **The training signal is pairs: a question and the article that answers it. We pull each pair together and push everything else apart. No relevance grades and no ranking labels are needed.**
   ▸ pairs drawn together by arrows, others pushed away
50. **In-batch negatives make everything else free. In a batch of sixty-four pairs, each question already has its own article, plus sixty-three others sitting in the same batch. We score all sixty-four, apply cross-entropy, and the correct one must win.**
   ▸ a 64-by-64 score grid, a bright diagonal and one row highlighted; 63 negatives
51. **So a batch of sixty-four costs one hundred twenty-eight encoder passes, and yields sixty-four classification problems over sixty-four candidates each.**
   ▸ two counts: 128 passes, 64 problems of 64 candidates
52. **Bigger batches are better training here: more negatives per step, with no extra encoding cost per pair. So let's check our understanding.**
   ▸ the batch grows; negatives per question grow with it
53. **Let's stop and think: if we double the batch to one hundred twenty-eight, how many encoder passes is that, and how many negatives does each question get?**
   ▸ pause card
54. **Two hundred fifty-six passes, and one hundred twenty-seven negatives for each question: twice the passes, and the number of negatives doubles as well, almost exactly.**
   ▸ the new counts beside the old ones

### Section 11 — Why hard negatives matter
55. **There is a flaw in free negatives. A random other article in the batch is about annual leave or contract form, and telling those apart from a working-hours question is trivial, so after a while the gradient carries almost nothing.**
   ▸ the question against easy negatives, far away, a tiny loss bar
56. **Hard negatives are articles that look right and are not. We fetch the BM25 top results for the question and keep the ones that are not the gold article. Regulation five A, the working time of young workers, scored four point one six just behind regulation four: it is exactly this for our query.**
   ▸ BM25 top list for the question: WTR 4 gold, WTR 5A marked as the hard negative; the sample scores beside them
57. **Karpukhin and colleagues trained DPR this way in twenty twenty: the gold pair, one BM25 hard negative, plus the in-batch negatives. They report beating BM25 by nine to nineteen points of top-twenty retrieval accuracy across open-domain question-answering benchmarks.**
   ▸ the DPR training example: gold + one hard negative + in-batch; a range bar 9 to 19 points; the paper citation
58. **Note what that implies for us: the sparse index we built first is not thrown away when we train a dense model. It generates the training data.**
   ▸ the BM25 box feeding the training set of the dense model
59. **That is the bi-encoder in part zero. But it is a template, and every model family fills it differently. That is part one.**
   ▸ the template box with four family names around it

## Part 1 — Model families and hybrid retrieval
▸ part card "Part 1 · Model families and hybrid retrieval"

### Section 12 — Why are there so many embedding models?
60. **The recipe of part zero, encode separately and train contrastively, is not one model. It is a template, and every family fills it differently.**
   ▸ the template: encode apart + contrastive; four slots to fill
61. **E5, from Wang and colleagues in twenty twenty-two, trains on weakly supervised pairs mined at scale, and asks us to prefix inputs with query or passage, so one model can play both towers.**
   ▸ E5 card: weak pairs at scale; the two prefixes query: and passage: on two slips
62. **GTE, from Li and colleagues in twenty twenty-three, uses multi-stage contrastive training: broad pretraining, followed by supervised fine-tuning.**
   ▸ GTE card: two stages, broad then supervised
63. **BGE-M3, from Chen and colleagues in twenty twenty-four, is multilingual and multi-functional: one model that emits a dense vector, sparse term weights and multi-vector output at once. So hybrid retrieval needs one model, instead of three.**
   ▸ BGE-M3 card: one encoder, three outputs (dense, sparse, multi-vector)
64. **Hosted APIs, OpenAI's embedding models among them, trade control for convenience: there are no weights to run, but there is no offline mode, and no way to inspect what changed between versions.**
   ▸ hosted card: convenience ticked; offline mode and inspection crossed
65. **With so many choices, how do we pick? The usual answer is a leaderboard, so let's learn to read one.**
   ▸ four cards side by side; a leaderboard icon

### Section 13 — How to read MTEB
66. **MTEB, the Massive Text Embedding Benchmark of Muennighoff and colleagues from twenty twenty-two, is one leaderboard that covers eight task families, including retrieval, clustering, classification and semantic similarity, across dozens of datasets and many languages.**
   ▸ a leaderboard table with eight task-family columns; four names lit
67. **Why does it exist? A model tuned for semantic similarity can be mediocre at retrieval, and a single average hides that.**
   ▸ two models with the same average, different retrieval columns
68. **So we read the retrieval column, not the average. We are building a retriever, and the other seven task families are someone else's problem.**
   ▸ the retrieval column lit, the other seven dimmed
69. **We check the sequence limit. A model that truncates at five hundred twelve tokens silently cuts long articles in half, and the half it keeps may not be the half that answers the question.**
   ▸ an article bar cut at 512 tokens; the kept half and the lost half
70. **And we check the cost of a point. A model one point better but with four times the dimension costs four times the index memory. The next lecture puts a number on that.**
   ▸ two bars of index memory: the better model's is four times taller

### Section 14 — Why MTEB cannot answer your question
71. **A leaderboard measures the datasets it contains, and ours is not one of them.**
   ▸ a circle of benchmark datasets with our corpus outside
72. **First, the domain gap. Legal drafting is unlike web text in every way that matters for retrieval: fixed phrasing, heavy cross-reference, long sentences, and words that are ordinary elsewhere and technical here.**
   ▸ four chips: fixed phrasing, cross-reference, long sentences, technical words
73. **Second, the language gap. BGE-M3 reports support for over a hundred languages. Whether that support is good for Uzbek is something no published evaluation answers, because no Uzbek-specific retrieval benchmark exists.**
   ▸ a languages list with Uzbek and a question mark; 'no benchmark'
74. **So we measure it. A team that reports recall at k for two or three embedding models on an Uzbek legal corpus has produced a number nobody has published. That is a genuine contribution, and it is a sprint's work.**
   ▸ an empty recall table: rows for models, columns for k; REC note R2
75. **That table does not exist yet for our class agent, and we will not make one up. It is the second recording we need.**
   ▸ the grey 'recording needed' note R2 on the empty table

### Section 15 — Late interaction: ColBERT
76. **Why does one vector per article lose information? A bi-encoder compresses a whole article into d numbers before it knows the question. Everything the question cared about had to survive that compression.**
   ▸ an article with three topics squeezed into one point
77. **An article that covers working hours, the employer's scheduling duty and exceptions becomes one point. A question about any one of those three is compared against the average of all three.**
   ▸ three coloured topic arrows averaged into one; a question aimed at one of them
78. **A cross-encoder has no such problem, because it reads the question first. But part zero showed that it cannot be a first stage.**
   ▸ the cross-encoder box with a cross on 'first stage'
79. **Late interaction is the compromise: we keep one vector per token, still encoded independently, and postpone the comparison to a cheap operation over those vectors.**
   ▸ an article row of token vectors, a query row of token vectors, a comparison step in the middle
80. **ColBERT, by Khattab and Zaharia in twenty twenty, scores with MaxSim: for each query token, we take its best match anywhere in the document, and add those up.**
   ▸ the MaxSim formula; each query token with an arrow to its best document token
81. **Here, the query token hours finds hours in regulation four directly, instead of hoping that the article's one average vector leaned that way.**
   ▸ query tokens working, hours, week with arrows to the same tokens in the WTR 4 sentence; the illustrative-shape frame
82. **It is still a bi-encoder where it counts: the document side never sees the query, so it is precomputed once. Only the comparison is deferred, hence the word late. And what does it cost to store?**
   ▸ the document side precomputed, the query side live; the 'late' step marked

### Section 16 — What late interaction costs
83. **Let's do the arithmetic. The capstone corpus has seven thousand three hundred sixty-eight articles and about nine hundred seventy-one thousand words, which is roughly one hundred thirty-two words per article.**
   ▸ three numbers: articles, words, words per article; the division
84. **One vector per article, with d equal to one thousand twenty-four numbers in float sixteen, two bytes each, takes seven thousand three hundred sixty-eight times one thousand twenty-four times two bytes, about fifteen megabytes. That fits anywhere.**
   ▸ the product written out; a small block of 15 MB
85. **One vector per token, on the same corpus and the same d, is roughly one point four million vectors, at about one point four tokens a word. That is about two point eight gigabytes, around one hundred eighty-five times more, for the same text.**
   ▸ a huge block of 2.8 GB beside the small one; x185; the tokens-per-word note
86. **That is the trade in one line: late interaction buys back the detail a single vector threw away, and pays for it in index size. ColBERTv2, by Santhanam and colleagues in twenty twenty-two, exists mainly to make that bill smaller through compression.**
   ▸ the trade: detail up, size up; ColBERTv2 shrinking the block
87. **For a corpus this size, either is affordable. We choose on measured recall, not on instinct, and we note that one hundred eighty-five times becomes decisive the moment the corpus does.**
   ▸ both blocks ticked affordable; the corpus grows and the big block overflows
88. **Let's stop and think: if we doubled d to two thousand forty-eight, what happens to the two index sizes, and what happens to their ratio?**
   ▸ pause card
89. **Both sizes double, to about thirty megabytes and about five point six gigabytes, and the ratio does not move: it is still about one hundred eighty-five, because d appears in both.**
   ▸ the doubled blocks and the unchanged ratio

### Section 17 — Hybrid retrieval: sparse and dense together
90. **Why do we need both sparse and dense? The two methods fail at different things, and neither failure is rare.**
   ▸ two circles, sparse failures and dense failures, barely overlapping
91. **Sparse fails on paraphrase. The second query of part zero scored zero on every article, because the user's words were not the drafter's words.**
   ▸ the paraphrase query with five zero bars again; 'sparse fails'
92. **Dense fails on exact tokens: regulation four, a date, a statute number, a rare compound. These are precisely what a thousand-twenty-four-dimensional average is worst at preserving, and precisely what a legal query is most likely to contain.**
   ▸ an exact token 'WTR 4' squeezed into an average blob; 'dense fails'
93. **They also fail independently, which is the useful part. A query that defeats one is usually handled by the other, so the union of their top k lists has markedly better recall than either alone.**
   ▸ two top-k lists and their union covering the gold article
94. **How do we combine two rankings? The obvious approach does not work. BM25 returns an unbounded score built from IDF sums, cosine returns something between minus one and one, and adding them lets the corpus statistics decide the weighting, differently for every query.**
   ▸ two score axes with different ranges; a plus sign crossed out
95. **So we fuse ranks, not scores. Reciprocal rank fusion, from the last lecture, uses only the position a document reached in each list: no calibration, no tuning, nothing to go stale.**
   ▸ two ranked lists -> positions only -> one fused list
96. **Or we score, then rerank: we take the union of both top k lists and let a cross-encoder order the survivors. It is expensive per document, but now there are only a few dozen.**
   ▸ union list -> cross-encoder -> ordered; 'a few dozen'
97. **BGE-M3's argument for doing all this in one model is that its dense and sparse outputs come from the same encoder, so they are at least trained together, rather than bolted together.**
   ▸ BGE-M3 box with dense and sparse outputs from one encoder

### Section 18 — Why this matters: BM25 is the number to beat; choosing a model
98. **Sprint two of the capstone is scored as recall at k against our sprint one baseline. That baseline is a sparse index, and on statute text it will be good.**
   ▸ the sprint timeline, sprint 2 lit; a recall@k comparison frame: sprint 1 baseline vs sprint 2
99. **Expect dense retrieval to lose at first. An off-the-shelf multilingual model, on formulaic legal text in a language it was barely trained on, against a keyword index on a corpus where the drafter chose the words deliberately: BM25 winning is the normal result, not a bug in our code.**
   ▸ BM25 bar ahead of a dense bar, labelled 'normal result'; shape only
100. **The finding is the deliverable. Dense retrieval did not beat BM25 here, and here is the recall table, is a better report than an unmeasured claim that it did. And hybrid is usually the honest answer: not a hedge, but the design the two failure modes imply.**
   ▸ a report line and an ablation table skeleton: one row per configuration, recall@5 and recall@50 columns; REC note R2
101. **Choosing a model is a separate decision from generation. The agent's language model is a hosted API, but the embedding model need not be.**
   ▸ two boxes: generation model (hosted) and embedding model (open choice)
102. **Local is viable. Encoding seven thousand three hundred sixty-eight articles, about one point four million tokens, is a one-time job that we estimate at roughly an hour on a laptop CPU. We have not measured that. After it, queries are free, offline and unversioned by anyone else.**
   ▸ a local box: one-time encode, about an hour (the slide's estimate, not measured: REC note R3); then free queries
103. **A hosted embedding API should cost cents for the same corpus, again an estimate and not a measurement, and it removes the download. It also means our index silently depends on someone else's model version.**
   ▸ a hosted box: cents, no download; a hidden version dependency
104. **Whatever we pick, we pin it and record it. An embedding model change invalidates every vector in the index, and a recall number computed under a different model is not comparable to last sprint's.**
   ▸ the index with a model-name stamp; a changed stamp turns every vector red
105. **In the class agent, this is the step where the first stage becomes real: a BM25 index, an embedding model, and a fusion of the two. It is not built yet, so we only draw it, and the recording needed is the one that shows it working.**
   ▸ the first-stage diagram: BM25 + embedding model -> fusion -> top fifty; dashed illustrative-shape frame; REC note R3

## Closing
106. **With this we finish our sixth lecture. In part zero we saw that BM25 is a strong baseline with two ways to fail, a paraphrase and a spelling, that a bi-encoder is the only design where the corpus is encoded once instead of once per query, and that contrastive training uses in-batch negatives for free comparisons and BM25's hard negatives for the ones that still teach something.**
   ▸ recap rows: BM25 + two failures; bi-encoder 1 pass vs N; in-batch and hard negatives
107. **In part one we saw that the model families fill one template, that a leaderboard cannot say how a model does on our corpus, that late interaction recovers detail at about one hundred eighty-five times the index size, and that hybrid retrieval is the default, because sparse and dense fail on different queries.**
   ▸ recap rows: families and MTEB; late interaction x185; hybrid
108. **The reading for this lecture is Robertson and Zaragoza on BM25, Karpukhin and colleagues on dense passage retrieval, Khattab and Zaharia on ColBERT, Chen and colleagues on BGE-M3, and Muennighoff and colleagues on MTEB. In the next lecture those vectors are useless until we can search a million of them in milliseconds: HNSW, IVF and product quantization. See you!**
   ▸ closing card "Lecture 7" and the reading list
