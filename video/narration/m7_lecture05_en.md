# Module 7, Lecture 5 — Retrieval-augmented generation: architecture end to end — video narration (English, UK law, stage 1)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's rule, 2026-10-17). The Uzbek version
stays on the Labor Code (`m7_lecture05.md`). The sections and the line numbers are the same in both, so the scenes are shared;
every line that states a corpus fact or a recorded run differs, and the rest differ only in saying provision for article. The agent
on screen is our class agent with `--law uk` (`agents/class_agent/corpus_uk.py`, 118 provisions of the Working Time Regulations
1998 and the National Minimum Wage Act 1998), its recorded runs in `traces/uk/`.

**One video for the lecture**, in two parts like the slides: Part 0 (The RAG pipeline) = sections 1–10, Part 1 (Improving
retrieval quality) = sections 11–19. A lecture opening, then nineteen sections, each with a short section card, then the closing (lines
123–125, in section 19's key range, as in Lectures 2 and 3). Each section: problem first -> concept as the answer -> the real agent -> a
hands-on pause where the slide asks a question -> the question the next section answers. Built from
`agents/lectures/lecture05_rag_pipeline.tex` (Part 0) and `lecture05_retrieval_quality.tex` (Part 1), in their order. Lines 0–1 open from
Lecture 4's closing (`lecture04_frameworks_recovery.tex`, "Next lecture: retrieval-augmented generation end to end — what the retriever
subagent was actually doing, and how the corpus becomes something searchable"); Lecture 4's own narration is being written in parallel.

**Real on screen:** the corpus (both laws), the recorded runs `q2_under18` and `q2_under18_notools` of each law (Lecture 1's), the real
search the agent made, and everything computed from the corpus text: the layout of the under-18 answer, the answering article cut four
ways, paragraph and reference counts, the crude search's scores. The class agent's retrieval steps (Lectures 5–7 in
`agents/class_agent/README.md`) are **not built**, so everything below is drawn from the slides' own examples with the grey "recording
needed" note or the dashed "illustrative shape" frame (`rec_needed`, `hypothetical`): never invented output.

**Recordings needed** (each a new run to record with `agent.py --record` once the step exists, then assert in `test_class_agent.py`):
- R1, sections 3, 10, 19: the chunked index of the corpus under each strategy (fixed-size, sentence, semantic, hierarchical) and its recall@k
  on a held-out query set: the four-row table the slide asks for, and the ablation table (recall@5 and recall@50). Shown as empty dashed tables.
- R2, section 6: a semantic cut (needs an embedding pass over the corpus); the video's third row is the heading merged by hand.
- R3, section 13: a cross-encoder's scores for the first-stage candidates. Nothing is scored on screen; only which candidate speaks of the
  young workers' hours is shown, from the corpus text.
- R4, section 15: two real rankings (keyword and dense) to fuse; the ranks of the worked example are the slide's, with the provisions of this
  video's law in the slide's roles (frame: illustrative ranks). The arithmetic is exact.
- R5, section 16: a HyDE passage written by the model for the under-18 question and the ranking it produces.
- R6, section 17: a recorded run whose second hop follows a cross-reference. (The recorded UK run does take a second hop, from a defined term.)

**Slide corrections (instructor, 2026-11-12).** Six slide claims did not match the corpus, the recorded runs or the papers; the slides now state
what the data give, and the video says the same (asserted in `m7/test_l05.py`, which reads the .tex):
- "Worked Example: Where the Under-18 Limit Actually Lives": the agent did not abstain. With no tools the model gave 36 and 24 hours but cited
  Art. 183; with the search tool it got five candidates (182, 184, 397, 415, 427), fetched 182 and 415 and cited 415.
- Same frame: Art. 183 lists who gets reduced hours (under 18 among them) and points to Art. 415 by number, but states no hours; the weekly
  hours are in Art. 415 alone (Art. 416 gives the daily limit).
- "Four Ways to Cut One Article": the figure now draws the real Art. 415, a heading and two paragraphs, 579 characters, fixed-size cuts every 150
  (it showed three numbered clauses).
- "The Retrieve-then-Rerank Funnel": 7,368 are articles (chunks only at the coarsest cut; a hierarchical index has more).
- "Multi-Hop Retrieval": the course project's corpus stores `cross_references`; the class agent's Labor Code data does not, there the text cites
  articles by number.
- "Fusion-in-Decoder": 44.5 %, not 47.5 %, for RAG on Natural Questions (Izacard & Grave 2021, Table 1: FiD large 51.4, RAG 44.5; Lewis et al.
  2020, Table 1: RAG-Sequence 44.5).

**Voice:** "we", never "you"; only the pause card says *Pause the video*. Names kept as written: Lewis, Gao, Asai, Izacard, Grave,
Nogueira, Cho, Cormack, Liu, HyDE, Self-RAG, Fusion-in-Decoder.

**Numbers and their sources** (spoken numbers only; the screen shows digits; every row is asserted in `video/m7/test_l05.py`,
computed in `video/m7/capture_l05.py` -> `video/m7/raw/l05_numbers.json`, which holds the Labor Code's numbers under `uz` and the
UK laws' under `uk`):

| What is said | Source |
|---|---|
| 7,368 articles in the course project, roughly a million words | `course-map.md` (7,368 articles, ~971k words); `test_the_corpus_sizes` |
| 581 articles (Labor Code) / 118 provisions (UK) | `corpus.ARTICLES` / `corpus_uk.ARTICLES` |
| the layout of the under-18 answer: Art. 182 forty hours, 183 no number and a pointer to 415, 185 eight hours, 415 thirty-six and twenty-four; UK: WTR 4 forty-eight hours, WTR 2 the age band 15 to 18, WTR 6A no hours, WTR 5A eight a day and forty a week | string checks on the corpus text (`test_the_layout_of_the_answer`) |
| 233 articles between 182 and 415, chapters 13 and 25 (UK: Parts One and Two) | corpus fields (`test_where_the_answer_lives`) |
| the recorded search (182, 184, 397, 415, 427; UK: WTR 4, 5A, 20, 11, 30B), the gold set from the answer's citations, recall at 3 / 5 (UK: at 1 / 5) | `traces/q2_under18.json`, `traces/uk/q2_under18.json` (`test_recall_from_the_recorded_search`) |
| the crude search scores (415 fourteen, 183 ten, fifth; UK: 5A nine, WTR 4 six, second) | `corpus.search` / `corpus_uk.search` (`test_the_crude_search_ranks`) |
| Article 415 (UK: WTR 5A) cut four ways: 579 (815) characters, fixed-size 150, which chunks answer; sizes 100-200 with and without a 50-character overlap (3 and 6 of 11; UK 2 and 5) | computed from the corpus text (`test_the_four_cuts`, `test_sizes_and_overlap`) |
| 3,006 paragraphs (UK: 524); 118 of 581 articles cite another by number, 216 references (UK: 76 of 118, 187 mentions, some to other Acts) | corpus text (`test_paragraphs_and_references`) |
| 7,368 -> 50 -> 5; 147 times fewer passes | slide "The Retrieve-then-Rerank Funnel"; `test_the_funnel` |
| reciprocal rank fusion, k = 60: the scores 0.0164, 0.0320, 0.0323, 0.0318; 0.0328 for first in both; 1/61 against 1/63 (0.0164, 0.0159); half | slide "Worked Example: Fusing Two Rankings"; `test_rrf` |
| Fusion-in-Decoder: 100 passages, 51.4 %, 44.5 % | slide "Fusion-in-Decoder", pinned to the papers' Table 1 values; `test_fid_figures_are_the_slides` |
| eleven turns against sixty-two, 5.6 times | Lecture 3's `capture_l03.py` (`test_lecture_3_numbers`) |
| 2020, 2019, 2009, 2022, 2023, 2021, 2023 (the papers) | the slides' references (`test_years`) |
| sprint two | the slide "Why This Matters: Chunking Is the Sprint 2 Lever" |

**Terms for the Uzbek pass** (new in this lecture): retrieval, RAG, parametric / non-parametric memory, chunk, chunking, context,
retrieve / augment / generate, top k, recall@k, gold article, decoy, fixed-size / sentence / semantic / hierarchical chunking, parent /
child, overlap, reranker, cross-encoder, bi-encoder (first-stage retriever), reciprocal rank fusion, HyDE, multi-hop, cross-reference,
Self-RAG, reflection token, Fusion-in-Decoder, ablation, ceiling / floor, held-out query set, baseline. Lecture 1–3 terms are reused.

Format per line: **EN (UK law)** · ▸ visual.

---

## Lecture opening
0. **Hello, dear friends, and welcome to the fifth lecture of module seven. In the last lecture we saw that a subagent is a tool that runs its own loop. Splitting the work reduces tokens but raises the bill and lowers reliability, and only the verifier pays for itself, because it is the agent that can say no.**
   ▸ title card "Module 7 · Lecture 5" -> "Retrieval-augmented generation"; chips: subagent, bill and reliability, verifier
1. **The last lecture ended with a promise: what the retriever subagent was actually doing, and how the corpus becomes something searchable. Today we answer both. The lecture has two parts: in part zero we build the pipeline and look at how the corpus is cut, in part one we improve what the pipeline retrieves.**
   ▸ the Lecture 4 closing card (retriever subagent) -> a box 'retriever' opens into the four stages -> two chips: the pipeline and the cut / the retrieval quality

## Part 0 — The RAG pipeline

### Section 1 — Why do we need retrieval at all?
2. **Let's start with where a model's knowledge lives. Everything it knows was frozen into its weights at training time. That store is large, it cannot say where a fact came from, and it cannot be corrected without training the model again.**
   ▸ a model box with its weights; a frozen stamp; three red marks: large, unattributed, uncorrectable
3. **A legal agent needs the opposite properties. The corpus changes when the law changes, and every claim must name the provision it came from.**
   ▸ two columns: what the weights give / what the agent needs, with the mismatch marked
4. **The fix is to stop asking the model to remember. We put the text in the prompt and ask the model to read it. Lewis and colleagues, in twenty twenty, call the weights parametric memory and the retrieved index non-parametric memory, and they show that pairing the two beats either one alone on knowledge-intensive tasks.**
   ▸ the weights labelled parametric, an index of provisions labelled non-parametric, both feeding one answer
5. **Concretely, this buys us three things. If we update the corpus, the answers change with no retraining. Every sentence can carry a provision number. And when nothing relevant is retrieved, the agent can say so.**
   ▸ three rows with ticks: update the corpus; cite the provision; say nothing found
6. **Recall the three stores from the third lecture: the document store was the corpus itself, searched by content. Today we open that store. In the course project it holds seven thousand three hundred sixty-eight articles, and our class agent's UK laws hold one hundred eighteen provisions of the Working Time Regulations and the National Minimum Wage Act.**
   ▸ the three store cards of Lecture 3 with the document store lit; the two counts beside a small window
7. **So the question is how to put just the right few provisions in front of the model. First we need a precise name for the idea.**
   ▸ a corpus stack and a small window with a question mark between them

### Section 2 — What retrieval-augmented generation is
8. **Retrieval-augmented generation, RAG for short, answers a query by first retrieving passages from a corpus, and then generating an answer conditioned on them. In our agent that means: retrieve Labor Code provisions, then write a cited sentence.**
   ▸ definition card: RAG; the two verbs retrieve, generate; the example beside it
9. **The second term is the chunk: the unit the corpus is cut into, and the unit that retrieval returns. For us a chunk is one regulation or section, or one numbered paragraph inside it. This word carries the whole lecture.**
   ▸ definition card: chunk; an provision strip cut into pieces, one piece lit
10. **The third term is the context: the retrieved chunks as they appear in the prompt. Here that is, say, three provisions pasted above the question. It is the context window of the third lecture, now filled with chosen text.**
   ▸ definition card: context; a prompt strip: three provision blocks above the question
11. **Lewis and colleagues trained the retriever and the generator jointly. Nearly every production system since keeps the two separate and swappable.**
   ▸ two boxes with a plug between them; 'swappable' lit
12. **That separability is what makes the pipeline worth drawing, so let's draw it.**
   ▸ the two boxes turn into the four-stage diagram skeleton

### Section 3 — The four stages and where each one fails
13. **A RAG pipeline has four stages. The query comes in. We retrieve from a chunked corpus. We augment the prompt with what came back. And we generate the answer.**
   ▸ the diagram of the slide: query, retrieve (fed by the chunked corpus, top k), augment (prompt), generate
14. **Retrieve ranks the chunks against the query and keeps the top k. It fails by returning nothing relevant.**
   ▸ the retrieve box lit; red mark: nothing relevant
15. **Augment pastes those chunks into the prompt with their provision numbers. It fails by losing the citation, or by overflowing the window.**
   ▸ the augment box lit; two red marks: citation lost, window overflow
16. **Generate answers using only what was pasted. It fails by answering from parametric memory anyway.**
   ▸ the generate box lit; red mark: answers from memory
17. **Our class agent already has these stages in a crude form. Its search ranks the provisions by how many word stems they share with the query, and the observation pastes the text of the provision the agent fetches. Lectures five to seven replace the crude parts and keep the interface.**
   ▸ the class agent's search and fetch_provision actions placed on the retrieve and augment boxes; REC note R1 on the replacement
18. **So there are three places to fail, and each one is repaired differently. Which provisions reach the model decides everything after, so let's look at a real question.**
   ▸ the three failure marks side by side, then the question slip appears

### Section 4 — Worked example: where the under-18 limit lives
19. **The first lecture left a loose end. We asked the class agent for the weekly limit, and whether it differs for workers under eighteen. With no tools, the same model gave the right young worker limit, forty hours a week, but it also cited paragraph one of regulation five for the opt-out, and in our corpus that paragraph is blank. With the search tool, the run took six steps and cited regulations four, two and five A. What did those steps read?**
   ▸ the two recorded runs: no tools cites WTR 4; with tools cites WTR 5A (m7_no_tools / m7_with_tools)
20. **Here is the actual layout of the corpus. Regulation four gives the general limit: an average of forty-eight hours for each seven days, and it says nothing of young workers. Regulation two, the interpretation, defines a young worker as someone who has attained fifteen but not eighteen, and gives no hours. Regulation six A is about night work by young workers and gives no weekly hours. And regulation five A gives the limit: eight hours a day and forty hours a week.**
   ▸ the table, rows 182, 183, 185, 415 with the answer column; every cell from the corpus by string search; 415 in green
21. **The answer comes in two pieces, in two parts of the regulations. The limit is in regulation five A, in Part Two, next door to the general rule in regulation four. But the meaning of young worker, which fixes who the limit is for, is in regulation two, the interpretation, in Part One.**
   ▸ a line of 581 provision ticks; 182 and 415 marked; the distance; the two chapter names
22. **Regulation four is the decoy. It matches the query's wording closely, because its title is maximum weekly working time, and it states a number, forty-eight hours. But that is the general limit. It contains no word about young workers, so it does not answer the question.**
   ▸ WTR 4's text with 'qisqartirilgan' and the reference '415-moddasi' lit; a cross on 'a number'
23. **Now the search itself. In the recorded run the agent searched for maximum weekly working time and got five provisions back: regulation four, five A, twenty, eleven and thirty B. The provision that holds the young workers' limit came second.**
   ▸ the recorded search observation, five lines; 415 lit at position four
24. **That position matters. We ask one question of a retrieval result, which we call recall at k: were the gold provisions among the k that came back? Here the gold provisions are the three the answer cites: regulations two, four and five A.**
   ▸ the five results as slots; k as a bracket; the two gold provisions marked
25. **Let's stop and think: if the search had returned only its first result, which gold provisions would we have lost, and what would the recall be?**
   ▸ pause card
26. **We would have lost regulation five A and regulation two: the young workers' limit and the definition behind it. Recall at one would be one third. At five it is two thirds, because even five results miss regulation two. The agent reached it another way: it searched again for young worker, and then fetched regulation two by its number.**
   ▸ k = 3 bracket covering 182, 184, 397: 415 outside, crossed; recall 1/2 and 1 beside; no invented answer
27. **So retrieval decides what the generator can say before any generation happens. And what retrieval returns is a chunk, so the next question is how the chunks are made.**
   ▸ the three bars: retrieve -> chunk -> say, the middle one lit

### Section 5 — Why chunking decides the ceiling
28. **Retrieval can only hand back a chunk. If the sentence that answers the question is split across two chunks, no ranking function recovers it: neither chunk contains the answer, so neither can be scored as containing it.**
   ▸ a sentence strip cut in two; each half scored low; a ranking arrow that finds nothing
29. **That makes chunking the one decision the later components cannot repair. A better reranker reorders what the first stage found. It cannot conjure a clause that was cut in half.**
   ▸ a reranker box reordering two strips, the half-clause missing from both
30. **The tension is fixed. Large chunks are retrieved reliably, but they dilute the match and waste context. Small chunks match precisely, but they lose the surrounding text that makes them interpretable.**
   ▸ a slider from small to large chunks; two columns of pros and cons
31. **The large chunk has a second price, which we know from the first lecture: it takes room in the window on every turn, and the window bill grows with the square of the length.**
   ▸ a big chunk block in the window bar; the quadratic bill curve from Lecture 1 in the corner
32. **Concretely, a young worker's working time shall not exceed, and forty hours a week, are the two halves of one clause. Put a boundary between them, and the corpus no longer answers the question.**
   ▸ the real clause of WTR 5A with the age half and the hours half coloured, a cut between them
33. **Let's cut a real provision, regulation five A, and watch this happen.**
   ▸ WTR 5A as one long strip of 579 characters

### Section 6 — Four ways to cut one article
34. **Here is regulation five A as the corpus stores it: a heading line and four numbered paragraphs, eight hundred fifteen characters in all. The first paragraph holds the limit, eight hours a day or forty hours a week, as a short list. The other three deal with several employers, the start of the week and the employer's duty. The query is how many hours may a seventeen-year-old work.**
   ▸ the provision as a strip: heading, paragraph 1, paragraph 2, with character counts; the query slip above
35. **First, fixed-size: cut every one hundred fifty characters. That gives six chunks. The first holds the words a young worker's working time shall not exceed, and the second holds the forty hours a week. The boundary falls inside the clause.**
   ▸ row 1: four equal pieces over the strip; the first lit for the ages, the second for the hours; cut marks
36. **Neither of these chunks answers the query on its own. Each holds one half of the clause, so under this cut no ranking can find the answer.**
   ▸ the two pieces in orange with a cross; the tested flag 'answers alone' false
37. **Second, sentence: cut at sentence ends. That gives five chunks: the heading alone and the four paragraphs. The first paragraph is one sentence, with its list, so it holds both halves and the query is answerable. The heading alone states no rule.**
   ▸ row 2: three pieces; paragraph 1 green, the heading and paragraph 2 orange
38. **Third, semantic: merge adjacent sentences while they stay on one topic, and cut where the topic shifts. The heading is absorbed into the clause it introduces. We have no embedding pass built yet, so this row is an illustration with the merge done by hand.**
   ▸ row 3: two pieces, heading + paragraph 1 green; dashed illustrative frame, REC R2 note
39. **Fourth, hierarchical: store each paragraph as a child with the heading placed in front of it, and keep the whole provision as its parent. Retrieval matches the small unit, and the prompt can carry the large one.**
   ▸ row 4: two children with the heading prefix, the parent bar under them
40. **One more tool is the overlapping window: let neighbouring chunks share fifty characters. At this size it rescues the fixed cut, because the second chunk now holds both halves.**
   ▸ the fixed row again with overlap: a chunk starting at 100 covers both halves, green
41. **But the rescue depends on where the boundary happens to fall. Try sizes from one hundred to two hundred characters in steps of ten: without an overlap two of the eleven sizes leave a chunk that answers, and with an overlap of fifty, five of the eleven.**
   ▸ a row of 11 size cells for each setting: 3 green, then 6 green
42. **Let's stop and think: for the query about a seventeen-year-old, which of the four cuts leave the answer inside a single chunk?**
   ▸ pause card
43. **Sentence, semantic and hierarchical do, and so does the whole provision as the parent. Fixed-size, at this size, does not. The cuts differ in what they cost, and that is the next section.**
   ▸ the four rows with a tick or a cross at the end of each, the answer chunk in green

### Section 7 — What each cut does, and costs
44. **Fixed-size is cheap, uniform and blind. It needs no model and no structure, but its boundary does not know where a clause ends. An overlap reduces the damage and does not remove it.**
   ▸ the fixed row; labels cheap / uniform / blind; the overlap grid beside it
45. **Sentence cutting keeps the clause intact, which is why the query is answerable. But the heading becomes a chunk of its own that states no rule, and a clause of two sentences still splits.**
   ▸ the sentence row; the heading chunk orange; a two-sentence clause splitting
46. **Semantic cutting absorbs the heading into the clause it introduces. Its price is an embedding pass over the corpus at build time: every sentence is turned into a vector, and then neighbours are compared.**
   ▸ the semantic row; a pass of vectors over sentences; the price tag 'build time'
47. **Hierarchical cutting stores both levels. The child is small enough to match precisely, and the parent is large enough to be read. The heading is prepended to every child, so a child never loses its scope.**
   ▸ the hierarchical row; the heading prefix highlighted on each child
48. **Whether the corpus lets us do this cheaply is the next question. For legislation, it does.**
   ▸ a question mark over the corpus record

### Section 8 — Why legal text suits hierarchical chunking
49. **Most corpora make us guess at the structure. Legislation hands it to us: every provision has a number, a heading and paragraphs, and the corpus ships them as fields rather than as formatting.**
   ▸ a messy text blob versus a record with named fields
50. **Look at one record of our corpus: the identifier, the displayed number, the title, the part and the text. So the parent and child split needs no model and no heuristic: the regulation is the parent, the numbered paragraph is the child, and the part is the grandparent.**
   ▸ the real record of WTR 5A as a field list; arrows: chapter, provision, paragraph as a three-level tree
51. **On our corpus the paragraphs are countable. The one hundred eighteen provisions hold five hundred twenty-four numbered paragraphs, so a hierarchical index has five hundred twenty-four children, each carrying its heading.**
   ▸ 581 provision blocks fanning out into 3,006 small blocks; a count beside each
52. **The heading carries the scope. Forty hours a week means nothing alone. Placed after the heading, maximum working time for young workers, it becomes retrievable by a query about young workers that never uses the word forty.**
   ▸ the bare hours clause fading in; the heading snaps on above it; a query slip matching the heading
53. **The same trick fails elsewhere. On prose with no reliable headings, a manual or a transcript, hierarchical chunking needs a model to infer the levels, and then it is only as good as that inference.**
   ▸ a heading-less text block with a question mark on each level; a model box inferring
54. **So we know what to store. Now the other half: what reaches the model when retrieval has done its work.**
   ▸ the stored tree and the prompt strip on the right

### Section 9 — Augmentation: what actually reaches the model
55. **Retrieval returns chunks. Augmentation decides how they appear in the prompt, and it makes three choices, all of which change the answer.**
   ▸ a prompt strip; three tags: identifier, order, budget
56. **First, carry the identifier. We paste the provision number beside each chunk. A citation the model cannot see is a citation it will invent, and Lecture eight grades exactly that.**
   ▸ a chunk with and without '[WTR 5A]' beside it; the observation of the recorded run that starts with the number
57. **We have already seen what a missing check costs. The run without tools cited paragraph one of regulation five for the opt-out agreement, and in our corpus that paragraph is blank. An identifier on every chunk makes such a citation checkable: we can look the cited paragraph up.**
   ▸ the no-tools answer with [WTR 4] crossed and [WTR 5A] beside it; REC note not needed: recorded runs
58. **Second, order deliberately. Liu and colleagues, in twenty twenty-three, found that accuracy drops when the needed passage sits in the middle of a long context rather than at either end. With k around five this is small. At k equal to fifty it is not.**
   ▸ the schematic from Lecture 3: ends high, middle low; two prompt strips: five chunks, fifty chunks
59. **Third, budget the window. Chunks compete with the scratchpad for space. In the third lecture capping the observation bought eleven turns against sixty-two, five and six-tenths times the length. Returning the clause with its heading instead of the whole provision is the same lever.**
   ▸ two row bars 11 and 62 from Lecture 3; a short chunk next to a whole provision
60. **That is the order of the prompt we will use: identifier on each chunk, the chunks, then the question last. Next, why all of this is what the project grades.**
   ▸ the prompt strip: [Art. N] chunk, [Art. N] chunk, question

### Section 10 — Why this matters: chunking is the Sprint 2 lever
61. **Sprint two is scored as recall at k on a held-out query set, against your sprint one baseline. Recall at k asks one thing: was the gold provision among the k chunks returned? We computed it a moment ago: a gold set of three, and a search of five.**
   ▸ the sprint timeline, sprint 2 lit; the recall bracket from the worked example with 1/2 and 1
62. **Every later component is bounded by that number. A cross-encoder reranker reorders the k we retrieved. If the gold provision is not among them, the reranker's ceiling is zero.**
   ▸ a k-slot row without the gold provision; a reranker arrow ending in zero
63. **So we change chunking first. It is the cheapest edit in the stack: no model, no training, one rebuild of the index. And it is the only edit that raises the ceiling instead of dividing it up.**
   ▸ a stack of edits ordered by cost; chunking on the bottom, lit
64. **And we measure it honestly. We rebuild the index under each strategy and report recall at k for all of them. We chose hierarchical chunking is not a result. A table with four rows is.**
   ▸ an empty four-row table: fixed-size, sentence, semantic, hierarchical, with recall at 5 column; dashed frame; REC R1 note
65. **Retrieval quality has a ceiling set when the index is built and a floor set when the query arrives. This lecture's first part was about the ceiling. The rest of the module is about closing the gap to it.**
   ▸ a ceiling line and a floor line; the gap between them labelled
66. **That finishes part zero: why retrieval, the four stages, why chunking sets the ceiling, four cuts of one provision, and what the prompt carries. Now we turn to the floor: once the chunks exist, how do we get the right ones to the top?**
   ▸ recap strip of part zero; the floor line lit

## Part 1 — Improving retrieval quality

### Section 11 — Why isn't first-stage retrieval enough?
67. **The first stage must score every chunk in the corpus, so it is built for speed. That budget buys a scoring function that looks at the query and at the chunk separately, and then compares the two summaries.**
   ▸ a query summary and a chunk summary, compared by a dot between them
68. **Scoring them separately is what makes an index possible, because chunk scores can be precomputed. It is also what loses the interaction. Take the query about young workers' working time and hours: the words working time and hours match regulation four strongly on their own. Only reading them against the regulation shows that its limit is the general one, forty-eight hours, and not the young workers' limit.**
   ▸ WTR 4 with two lit phrases matching; a cross on 'states a limit'
69. **Our crude search shows the effect. For that query it scores regulation five A nine, and regulation four six, which puts the decoy second. Here the crude search gets it right, by a margin of three, and we would not bet a sprint on that margin.**
   ▸ the real naive ranking, eight rows with scores; 415 first, 183 fifth
70. **So we use two stages. We retrieve fifty candidates cheaply, then rescore those fifty expensively. We pay the expensive model fifty times per query instead of seven thousand three hundred sixty-eight times, about one hundred forty-seven times fewer.**
   ▸ 7,368 dots narrowing to 50; the count of passes beside each; the ratio
71. **The asymmetry is the whole design. Recall is the first stage's job, and it cannot be recovered later. Precision is the second stage's job, and it is cheap to buy.**
   ▸ two labels: recall -> first stage, precision -> second stage
72. **Recall from the first part that in our recorded search two of the three gold provisions were among the five results, and the third, regulation two, was in neither search. Giving the first stage fifty places instead of five gives such a provision a chance to be in the pool at all.**
   ▸ the 5-slot row widening into a 50-slot row with 415 inside

### Section 12 — The retrieve-then-rerank funnel
73. **Here is the whole funnel. Seven thousand three hundred sixty-eight articles enter the first stage. The top fifty go to a cross-encoder. The top five go to the generator.**
   ▸ the slide's funnel: all chunks, top 50, top 5, generator; arrows named first stage and cross-encoder
74. **The cost asymmetry is the point. The first stage scores every article, chunks at the coarsest cut, so it must be cheap. The cross-encoder scores only fifty, so it can afford a forward pass for each.**
   ▸ the two arrows with cost tags: cheap, all; expensive, fifty
75. **Recall is set at the first arrow: if the gold provision is not among the fifty, nothing downstream can find it. Precision is set at the second: the reranker's job is to put the gold provision among the five the generator reads.**
   ▸ the gold provision dot passing the first arrow, then moving up inside the top 50
76. **Why five at the end? Because the generator's window is scarce and position matters, as the third lecture showed: a short, well-ordered context beats a long one.**
   ▸ the top 5 strip with the position curve in the corner
77. **Let's stop and think: the gold provision ranks fifty-first in the first stage. Can a cross-encoder rescue it?**
   ▸ pause card
78. **No. The cross-encoder only sees the fifty, so a gold provision in fifty-first place never reaches it. A reranker can promote a provision it was given. It cannot add one.**
   ▸ the gold dot outside the top 50 box, crossed; the reranker arrow skipping it

### Section 13 — Two ways to score a query against a chunk
79. **A first-stage retriever encodes the query and each chunk independently, and compares the two summaries. The chunk side is computed once, so scoring the whole corpus is cheap. Lecture six builds one.**
   ▸ definition card: two towers, query and chunk, a comparison dot; 'precomputed' on the chunk side
80. **A cross-encoder feeds the query and the chunk to the model together, as one sequence, and outputs a single relevance score. Nothing can be precomputed: every query and chunk pair costs a forward pass.**
   ▸ definition card: one sequence 'query [SEP] chunk' into one box and a score; a pass counter
81. **Think of it as the difference between two people who each summarise a page separately, and one person who reads the question and the page side by side.**
   ▸ two summaries side by side versus one reader with the question and page together
82. **Here the first stage proposes regulation four and regulation five A. The cross-encoder reads how many hours may a seventeen-year-old work alongside each one, and notices that only regulation five A speaks of young workers.**
   ▸ the two provisions with the query beside; digits scanned: 183 none, 415 two; REC R3 note and dashed frame, the scores are not invented
83. **Nogueira and Cho introduced this design for passage ranking in twenty nineteen, and it remains the standard second stage.**
   ▸ a reference line: Nogueira and Cho 2019

### Section 14 — Reciprocal rank fusion
84. **Suppose two retrievers rank the same corpus, say a keyword one and, from the next lecture, a dense one. We now have two ordered lists. How do we merge them?**
   ▸ two ranked columns A and B with an arrow to a question mark
85. **The answer works with ranks, not with scores. Two retrievers return numbers on incomparable scales: a similarity between zero and one against an unbounded sum of term weights. Ranks need no calibration.**
   ▸ two score columns with different scales; the ranks beside them
86. **Reciprocal rank fusion gives each document the sum, over every list it appears in, of one over k plus its rank in that list. The constant k is sixty by convention, from Cormack, Clarke and Buettcher in two thousand nine.**
   ▸ the formula RRF(d) = sum over lists of 1 / (k + rank); k = 60 lit
87. **Why the plus k? It flattens the top. First place gives one over sixty-one, which is zero point zero one six four, and third place gives one over sixty-three, which is zero point zero one five nine. First rather than third is worth very little.**
   ▸ the curve 1/(60+r) for r = 1..10, nearly flat; the first and third points labelled
88. **So agreement across lists beats dominance within one. A document that both retrievers like, even in middling places, outscores a document that only one of them loves.**
   ▸ two small stacks of middling places beating one tall first place
89. **Let's put numbers on it with four provisions.**
   ▸ the four provision names appear

### Section 15 — Worked example: fusing two rankings
90. **Two retrievers rank four candidate provisions for how many hours may a seventeen-year-old work. List A ranks regulation six A first, regulation four second, regulation five A third and regulation two fourth. List B ranks regulation five A first, regulation two second and regulation four third. Regulation six A is not in list B.**
   ▸ the slide's table: provisions, rank in A, rank in B; the ranks come from the slide's example; REC R4 note and dashed frame: these ranks are the slide's, not a run
91. **Regulation six A appears once, so it scores one over sixty-one: zero point zero one six four.**
   ▸ row 258: 1/61 = 0.0164
92. **Regulation four scores one over sixty-two plus one over sixty-three: zero point zero three two zero. Regulation five A scores one over sixty-three plus one over sixty-one: zero point zero three two three. And regulation two scores one over sixty-four plus one over sixty-two: zero point zero three one eight.**
   ▸ rows 183, 415, 182: each sum, then the score
93. **Regulation six A was ranked first by list A and finishes last. It appears in no other list, so it scores once, and one first place is worth about half of two middling places: zero point zero one six four against zero point zero three two zero.**
   ▸ the ranking bars sorted; 258 at the bottom; the half ratio marked
94. **Regulation five A was never first in list A, and it wins. Two retrievers that disagree about the order still agree that it is relevant, and that agreement is what fusion rewards.**
   ▸ 415 on top, green, with its two ranks 3 and 1 marked
95. **Let's stop and think: what score would a provision get if it ranked first in both lists?**
   ▸ pause card
96. **Two over sixty-one: zero point zero three two eight. That is above regulation five A's zero point zero three two three, but not by much, which shows how gently fusion separates the candidates.**
   ▸ a new bar 0.0328 above the 415 bar, the gap small

### Section 16 — HyDE: searching with an answer instead of a question
97. **Queries and documents are written in different registers. A student asks how many hours may a seventeen-year-old work. The regulation says a young worker's working time shall not exceed eight hours a day or forty hours a week. The two share a single word stem, hours, and nothing in the question says that seventeen means young worker.**
   ▸ the question slip and the statute sentence side by side with almost no matching words marked
98. **HyDE, from Gao and colleagues in twenty twenty-two, closes the gap from the query side. We ask a model to write a hypothetical answer, and we retrieve using that text instead of the question. The invented answer is in the register of the corpus even when its facts are wrong.**
   ▸ question -> model box -> a hypothetical answer in statute style -> the retriever
99. **The counter-intuitive part is that the hypothetical document does not need to be correct. It is never shown to the user and never cited. It is only a better-shaped query, and Gao and colleagues show that this works with no relevance labels at all.**
   ▸ the hypothetical answer with 'never shown, never cited' tags; no relevance labels crossed
100. **For the class agent we would record the hypothetical answer for the young worker question and the ranking it produces. That run does not exist yet.**
   ▸ an empty dashed frame: hypothetical answer, ranking; REC R5 note
101. **When does it hurt? If the model's invention is confidently off-topic, it drags the retrieval with it. So we fuse the HyDE ranking with the ranking of the original query, by reciprocal rank fusion. That keeps the upside and caps the downside.**
   ▸ two ranked lists -> RRF -> one list; the off-topic list contributing one low place

### Section 17 — Multi-hop retrieval: following a cross-reference
102. **Some questions cannot be answered by any single chunk, however well we cut the corpus. The young worker question is close to one: regulation five A states the limit, and regulation two says who a young worker is.**
   ▸ two provision cards linked: 183 'that', 415 'how many'
103. **Multi-hop retrieval runs retrieval again using what the first pass returned. It is the agent loop of the first lecture, with search as the tool. Hop one finds regulation five A, and the thought, I should confirm the definition of young worker, drives hop two. That is what the recorded run did: it searched again for young worker, and then fetched regulation two.**
   ▸ the loop diagram: search -> WTR 4 -> thought -> search -> WTR 5A
104. **The links are in the text too. Regulation four mentions regulations twenty-three, twenty-one and thirteen by number. In our recorded run the agent did not need them: its second hop came from a defined term, not from a reference. A run where a second hop follows a reference is yet to be recorded.**
   ▸ WTR 4 with its five references lit: 415, 427, 477, 184, 397; REC R6 note
105. **This is why an agent beats a pipeline here. A fixed pipeline retrieves once, and nothing in one pass over Provision one eighty-three tells a pipeline that a second search is needed.**
   ▸ a one-pass pipeline stopping at 183; the loop continuing
106. **And there is free ground truth. If provision A cites provision B, that gives a two-hop query whose gold answer set is known without an annotator. The course project's corpus ships a cross-references field. Ours does not, but the text carries the references: seventy-six of the one hundred eighteen provisions mention another regulation or section by number, one hundred eighty-seven mentions in all, some of them to other Acts.**
   ▸ a counter: 118 of 581 provisions; 216 arrows; a pair A -> B becoming a query with its gold set
107. **So we build the multi-hop evaluation from that field, and we keep it apart from the single-hop one.**
   ▸ two evaluation sets: single-hop, multi-hop

### Section 18 — Self-RAG and Fusion-in-Decoder
108. **Everything so far retrieves once per query, always. Both halves of that are wrong. Some queries need several passes, and some need none: retrieving for summarise what you just told me only adds noise.**
   ▸ three query slips: needs several passes, needs one, needs none
109. **Self-RAG, from Asai and colleagues in twenty twenty-three, trains the model to emit reflection tokens alongside its text, drawn from an expanded vocabulary. A retrieve token decides on demand whether to search at all.**
   ▸ a text stream with a [Retrieve] token inserted; yes or no
110. **Three further tokens critique what came back and what was written with it: whether the passage is relevant, whether the output is supported by it, and whether the answer is useful.**
   ▸ three tokens: relevant, supported, useful, attached to the passage and the output
111. **Why does this belong in a legal agent? Supported by the retrieved passage is exactly the property the verifier of the last lecture checks, and Lecture eight grades. Self-RAG makes the model state that judgement in the trace, where a harness can read it.**
   ▸ the trace with a 'supported' token; the verifier box reading it
112. **Now the other limit. Pasting k chunks into one prompt costs attention quadratic in the total length, and that caps k at a handful.**
   ▸ the prompt strip growing; the quadratic curve; the cap
113. **Fusion-in-Decoder, from Izacard and Grave in twenty twenty-one, encodes each retrieved passage separately, each paired with the question. Then it concatenates the encoder outputs and lets the decoder attend across all of them at once. Encoding becomes linear in the number of passages and fully parallel.**
   ▸ n encoders side by side feeding one decoder
114. **They report Fusion-in-Decoder at one hundred passages reaching fifty-one point four percent exact match on Natural Questions, against forty-four point five percent for the RAG-Sequence model of Lewis and colleagues.**
   ▸ two bars 51.4 and 47.5; the figures are the slide's; caption: figures as the slide states them
115. **The caveat for this module is that it needs an encoder-decoder we can modify, so it is unavailable behind a hosted chat API. We know it as the reason pasting more passages is not the only answer to low recall.**
   ▸ a hosted-API box with a lock; the encoder-decoder behind it
116. **Let's stop and think: a query uses different words from the statute; an answer is split across two provisions; and the user asks the agent to summarise its last answer. Which technique repairs each?**
   ▸ pause card
117. **The different words are repaired by HyDE. The answer split across two provisions is repaired by multi-hop retrieval. And the summary request is repaired by Self-RAG, which learns to retrieve nothing.**
   ▸ three arrows from the failures to the three techniques

### Section 19 — Why this matters: recall at k is the score
118. **Sprint two reports recall at k against the sprint one baseline. Each technique in this lecture moves a different term, and confusing them wastes a sprint.**
   ▸ the sprint timeline with sprint 2; five technique chips on the right
119. **Chunking raises the ceiling: it changes what can be retrieved at all. Fusion and HyDE raise first-stage recall: more gold provisions inside the fifty. Reranking raises precision: it cannot add a gold provision, only promote one that is already there.**
   ▸ three terms of the score: ceiling, first-stage recall, precision, each with its technique chips
120. **Multi-hop changes what counts as answerable at all, and it needs its own evaluation set, built from the cross-references.**
   ▸ the multi-hop evaluation set chip attached to the table
121. **We report all of this as an ablation, not as a story: one row per configuration, with recall at five and recall at fifty side by side. The gap between those two columns tells us whether to work on the retriever or on the reranker.**
   ▸ an empty ablation table: configurations as rows, recall@5 and recall@50 columns, a gap arrow; dashed frame; REC R1 note
122. **In the course project this is the second sprint. The class agent gets chunking in this lecture, the first stage in the next, and the index after that.**
   ▸ the class agent table of steps: Lectures 5 to 7 lit in turn: chunking, BM25 and embeddings, an index
123. **With this we finish our fifth lecture. In part zero we saw that retrieval replaces remembering with reading: retrieve, augment, generate. Chunking sets the ceiling, because a clause cut in half cannot be found by any ranking, and legal text hands us the parent and child structure for free. The prompt must carry the identifier, put the chunks in a deliberate order, and fit the window.**
   ▸ recap rows: four stages; the cut Article 415; hierarchical; prompt
124. **In part one we saw two stages with two jobs: the first stage owns recall and cannot be corrected later, and the cross-encoder owns precision because it sees only fifty candidates. Reciprocal rank fusion merges rankings without calibrating scores. HyDE repairs a vocabulary mismatch, multi-hop repairs an answer split across provisions, and Self-RAG repairs retrieving when we should not have.**
   ▸ recap rows: the funnel; RRF; HyDE, multi-hop, Self-RAG
125. **The reading for this lecture is Lewis and colleagues on retrieval-augmented generation, Izacard and Grave on Fusion-in-Decoder, Gao and colleagues on HyDE, and Asai and colleagues on Self-RAG. In the next lecture we look at what the first stage actually is: bi-encoders, contrastive training, and why BM25 is a baseline worth beating. See you!**
   ▸ closing card "Lecture 6" and the reading list
