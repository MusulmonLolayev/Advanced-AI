# Module 7, Lecture 5 — Retrieval-augmented generation: architecture end to end — video narration (stage 2, Uzbek draft)

**Stage 2: the Uzbek narration, the scenes, the tested numbers and the labels.** The Uzbek (the bold line of every numbered
item and every section title) is a draft written 2026-11-13 by Opus with the `uzbek-narration` skill and a reviewer pass, on the
shared Lectures 4-8 glossary; terms still awaiting the instructor's decision use the proposed form. No line is approved: the
instructor approves every line before the final video (draft builds carry QORALAMA). The italic English line under each Uzbek
line is the gloss, on the Labor Code. The English video does not use these glosses where a line states a corpus fact: it runs on UK law
(`m7_lecture05_en.md`, instructor's rule 2026-10-17). The file is bilingual, so `lecture_kit.parse` needs at least one character
between the asterisks: an empty bold line (`3. ****`, the studio's "not drafted" mark) would drop out of the scene's line table.
Part titles and cards are labels (`narration/labels.yaml`).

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

Format per line: **UZ** · *EN gloss (Labor Code)* · ▸ visual.

---

## Lecture opening
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning beshinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada yordamchi agent oʻz siklini ishga tushiradigan vosita ekanini koʻrdik. Ishni boʻlib berish tokenlarni kamaytiradi, lekin narxni oshirib, ishonchlilikni pasaytiradi. Faqat tekshiruvchi oʻz xarajatini oqlaydi, chunki u «yoʻq» deya oladigan agentdir.**
   *Hello, dear friends, and welcome to the fifth lecture of module seven. In the last lecture we saw that a subagent is a tool that runs its own loop. Splitting the work reduces tokens but raises the bill and lowers reliability, and only the verifier pays for itself, because it is the agent that can say no.*
   ▸ title card "Module 7 · Lecture 5" -> "Retrieval-augmented generation"; chips: subagent, bill and reliability, verifier
1. **Oʻtgan maʼruza bir vaʼda bilan yakunlangan edi: qidirib topuvchi yordamchi agent aslida nima qilayotgan edi, va korpus qanday qilib qidirsa boʻladigan holatga keladi. Bugun ikkala savolga ham javob beramiz. Maʼruza ikki qismdan iborat: nolinchi qismda pipeline quramiz va korpus qanday boʻlaklarga ajratilishini koʻrib chiqamiz, birinchi qismda esa pipeline qidirib topadigan natijalarni yaxshilaymiz.**
   *The last lecture ended with a promise: what the retriever subagent was actually doing, and how the corpus becomes something searchable. Today we answer both. The lecture has two parts: in part zero we build the pipeline and look at how the corpus is cut, in part one we improve what the pipeline retrieves.*
   ▸ the Lecture 4 closing card (retriever subagent) -> a box 'retriever' opens into the four stages -> two chips: the pipeline and the cut / the retrieval quality

## Part 0 — RAG pipeline

### 1-boʻlim · Section 1 — Qidirib topish bizga umuman nima uchun kerak? · Why do we need retrieval at all?
2. **Keling, model bilimi qayerda saqlanishidan boshlaylik. Model biladigan hamma narsa oʻqitish paytida uning vaznlariga muzlatib qoʻyilgan. Bu ombor katta, u faktning qayerdan kelganini ayta olmaydi, va uni modelni qaytadan oʻqitmasdan tuzatib boʻlmaydi.**
   *Let's start with where a model's knowledge lives. Everything it knows was frozen into its weights at training time. That store is large, it cannot say where a fact came from, and it cannot be corrected without training the model again.*
   ▸ a model box with its weights; a frozen stamp; three red marks: large, unattributed, uncorrectable
3. **Huquqiy agentga esa buning aksi boʻlgan xossalar kerak. Qonun oʻzgarganda korpus ham oʻzgaradi, va har bir daʼvo oʻzi olingan moddani koʻrsatishi shart.**
   *A legal agent needs the opposite properties. The corpus changes when the law changes, and every claim must name the article it came from.*
   ▸ two columns: what the weights give / what the agent needs, with the mismatch marked
4. **Yechim shundaki, modeldan eslab qolishni talab qilmaymiz. Matnni promptga qoʻyamiz va modeldan uni oʻqishni soʻraymiz. Lyuis va uning hamkasblari ikki ming yigirmanchi yilda vaznlarni parametrik xotira, qidirib topish amalga oshiriladigan indeksni esa noparametrik xotira deb atadilar. Ular koʻp bilim talab qiladigan vazifalarda bu ikkalasini birga ishlatish ularning har biridan alohida foydalanishdan yaxshiroq natija berishini koʻrsatdilar.**
   *The fix is to stop asking the model to remember. We put the text in the prompt and ask the model to read it. Lewis and colleagues, in twenty twenty, call the weights parametric memory and the retrieved index non-parametric memory, and they show that pairing the two beats either one alone on knowledge-intensive tasks.*
   ▸ the weights labelled parametric, an index of articles labelled non-parametric, both feeding one answer
5. **Aniqroq aytsak, bu bizga uchta narsa beradi. Korpusni yangilasak, javoblar qayta oʻqitishsiz oʻzgaradi. Har bir gap modda raqamini oʻz ichiga olishi mumkin. Mos hech narsa topilmaganda esa agent shuni ayta oladi.**
   *Concretely, this buys us three things. If we update the corpus, the answers change with no retraining. Every sentence can carry an article number. And when nothing relevant is retrieved, the agent can say so.*
   ▸ three rows with ticks: update the corpus; cite the article; say nothing found
6. **Uchinchi maʼruzadagi uchta omborni eslaylik: hujjatlar ombori korpusning oʻzi boʻlib, unda mazmun boʻyicha qidiriladi. Bugun aynan shu omborni ochamiz. Kurs loyihasida unda yetti ming uch yuz oltmish sakkizta modda bor, sinf agentimizning Mehnat kodeksida esa besh yuz sakson bitta modda bor.**
   *Recall the three stores from the third lecture: the document store was the corpus itself, searched by content. Today we open that store. In the course project it holds seven thousand three hundred sixty-eight articles, and our class agent's Labor Code holds five hundred eighty-one.*
   ▸ the three store cards of Lecture 3 with the document store lit; the two counts beside a small window
7. **Demak, savol shundaki, modelning oldiga aynan kerakli bir nechta moddani qanday qoʻyamiz. Avval bu gʻoyaga aniq nom berishimiz kerak.**
   *So the question is how to put just the right few articles in front of the model. First we need a precise name for the idea.*
   ▸ a corpus stack and a small window with a question mark between them

### 2-boʻlim · Section 2 — Qidirib topishga asoslangan generatsiya nima? · What retrieval-augmented generation is
8. **Qidirib topishga asoslangan generatsiya, qisqacha RAG, soʻrovga shunday javob beradi: avval korpusdan parchalarni qidirib topadi, keyin esa shu parchalarga tayangan holda javob hosil qiladi. Bizning agentimizda bu quyidagini anglatadi: Mehnat kodeksining moddalarini qidirib topamiz, keyin havolasi koʻrsatilgan gap yozamiz.**
   *Retrieval-augmented generation, RAG for short, answers a query by first retrieving passages from a corpus, and then generating an answer conditioned on them. In our agent that means: retrieve Labor Code articles, then write a cited sentence.*
   ▸ definition card: RAG; the two verbs retrieve, generate; the example beside it
9. **Ikkinchi atama — boʻlak. Boʻlak korpus ajratiladigan birlik boʻlib, qidirib topish aynan shu birlikni qaytaradi. Biz uchun boʻlak — bitta modda yoki uning ichidagi bitta raqamlangan band. Butun maʼruza shu soʻzga tayanadi.**
   *The second term is the chunk: the unit the corpus is cut into, and the unit that retrieval returns. For us a chunk is one article, or one numbered clause inside it. This word carries the whole lecture.*
   ▸ definition card: chunk; an article strip cut into pieces, one piece lit
10. **Uchinchi atama — kontekst, yaʼni topilgan boʻlaklarning promptda koʻrinadigan holati. Bizning misolimizda bu, masalan, savolning ustiga qoʻyilgan uchta modda. Bu uchinchi maʼruzadagi kontekst oynasining oʻzi, faqat endi u tanlab olingan matn bilan toʻldirilgan.**
   *The third term is the context: the retrieved chunks as they appear in the prompt. Here that is, say, three articles pasted above the question. It is the context window of the third lecture, now filled with chosen text.*
   ▸ definition card: context; a prompt strip: three article blocks above the question
11. **Lyuis va uning hamkasblari qidirib topuvchi bilan generatorni birgalikda oʻqitgan edilar. Shundan beri amalda ishlatiladigan deyarli har bir tizim bu ikkalasini alohida saqlaydi, va ularning har birini boshqasiga tegmasdan almashtirish mumkin.**
   *Lewis and colleagues trained the retriever and the generator jointly. Nearly every production system since keeps the two separate and swappable.*
   ▸ two boxes with a plug between them; 'swappable' lit
12. **Ularni bir-biridan ajratish mumkinligi tufayli pipelineʼni chizib koʻrishga arziydi. Keling, uni chizaylik.**
   *That separability is what makes the pipeline worth drawing, so let's draw it.*
   ▸ the two boxes turn into the four-stage diagram skeleton

### 3-boʻlim · Section 3 — Toʻrt pogʻona va ularning har biri qayerda xato qiladi · The four stages and where each one fails
13. **RAG pipeline toʻrt pogʻonadan iborat. Avval soʻrov keladi. Keyin boʻlaklarga ajratilgan korpusdan qidirib topamiz. Soʻng qaytgan natijalar bilan promptni boyitamiz. Va nihoyat, javobni hosil qilamiz.**
   *A RAG pipeline has four stages. The query comes in. We retrieve from a chunked corpus. We augment the prompt with what came back. And we generate the answer.*
   ▸ the diagram of the slide: query, retrieve (fed by the chunked corpus, top k), augment (prompt), generate
14. **Qidirib topish pogʻonasi boʻlaklarni soʻrovga qarab tartiblaydi va eng yuqoridagi key tasini qoldiradi. Bu pogʻona mos hech narsa qaytarmaganda xato qiladi.**
   *Retrieve ranks the chunks against the query and keeps the top k. It fails by returning nothing relevant.*
   ▸ the retrieve box lit; red mark: nothing relevant
15. **Boyitish pogʻonasi oʻsha boʻlaklarni modda raqamlari bilan birga promptga qoʻyadi. U havolani yoʻqotganda yoki oyna sigʻimidan oshib ketganda xato qiladi.**
   *Augment pastes those chunks into the prompt with their article numbers. It fails by losing the citation, or by overflowing the window.*
   ▸ the augment box lit; two red marks: citation lost, window overflow
16. **Generatsiya pogʻonasi faqat promptga qoʻyilgan matndan foydalanib javob beradi. U baribir parametrik xotiradan javob berganda xato qiladi.**
   *Generate answers using only what was pasted. It fails by answering from parametric memory anyway.*
   ▸ the generate box lit; red mark: answers from memory
17. **Sinf agentimizda bu pogʻonalar allaqachon bor, faqat sodda shaklda. Uning qidiruvi moddalarni soʻrov bilan nechta umumiy soʻz oʻzagi borligiga qarab tartiblaydi, kuzatuv esa agent olib kelgan moddaning matnini promptga qoʻyadi. Beshinchidan yettinchi maʼruzagacha sodda qismlarni almashtiramiz, interfeysni esa saqlab qolamiz.**
   *Our class agent already has these stages in a crude form. Its search ranks the articles by how many word stems they share with the query, and the observation pastes the text of the article the agent fetches. Lectures five to seven replace the crude parts and keep the interface.*
   ▸ the class agent's search and fetch_article actions placed on the retrieve and augment boxes; REC note R1 on the replacement
18. **Demak, xato yuz berishi mumkin boʻlgan uchta joy bor, va ularning har biri turlicha tuzatiladi. Modelga qaysi moddalar yetib borishi undan keyingi hamma narsani hal qiladi, shuning uchun keling, haqiqiy savolni koʻrib chiqaylik.**
   *So there are three places to fail, and each one is repaired differently. Which articles reach the model decides everything after, so let's look at a real question.*
   ▸ the three failure marks side by side, then the question slip appears

### 4-boʻlim · Section 4 — Misol: 18 yoshgacha boʻlganlar uchun chegara qayerda yozilgan · Worked example: where the under-18 limit lives
19. **Birinchi maʼruzada bir masala ochiq qolgan edi. Sinf agentimizdan ish haftasi va oʻn sakkiz yoshga toʻlmagan xodimlar uchun chegara haqida soʻragan edik. Vositalarsiz xuddi shu model soatlarni toʻgʻri aytdi, yaʼni oʻttiz olti va yigirma toʻrt, lekin bir yuz sakson uchinchi moddaga havola qildi. Qidiruv vositasi bilan esa u toʻrt yuz oʻn beshinchi moddaga havola qildi. Birinchi havola nega notoʻgʻri edi?**
   *The first lecture left a loose end. We asked the class agent for the working week, and for the limit for employees under eighteen. With no tools, the same model gave the right hours, thirty-six and twenty-four, but cited Article one hundred eighty-three. With the search tool, it cited Article four hundred fifteen. Why was the first citation wrong?*
   ▸ the two recorded runs: no tools cites Art. 183; with tools cites Art. 415 (m7_no_tools / m7_with_tools)
20. **Mana korpusda bu qoidalar aslida qanday joylashgan. Bir yuz sakson ikkinchi modda ish vaqtining normal davomiyligini belgilaydi, yaʼni haftasiga qirq soat. Bir yuz sakson uchinchi modda qisqartirilgan ish vaqti haqida gapiradi, lekin hech qanday son aytmaydi. Bir yuz sakson beshinchi modda kunlik chegarani belgilaydi: besh kunlik ish haftasida sakkiz soat. Toʻrt yuz oʻn beshinchi modda esa oʻn oltidan oʻn sakkiz yoshgacha boʻlganlar uchun oʻttiz olti soatni, oʻn beshdan oʻn olti yoshgacha boʻlganlar uchun esa yigirma toʻrt soatni belgilaydi.**
   *Here is the actual layout of the corpus. Article one hundred eighty-two gives the normal working time, forty hours a week. Article one hundred eighty-three speaks of reduced hours and states no number. Article one hundred eighty-five gives the daily limit: eight hours in a five-day week. And Article four hundred fifteen gives thirty-six hours for sixteen to eighteen, and twenty-four for fifteen to sixteen.*
   ▸ the table, rows 182, 183, 185, 415 with the answer column; every cell from the corpus by string search; 415 in green
21. **Javob ish vaqtiga bagʻishlangan bobda umuman yoʻq. Toʻrt yuz oʻn beshinchi modda bir yuz sakson ikkinchi moddadan ikki yuz oʻttiz uchta modda keyin, yigirma beshinchi bobda, yaʼni ijtimoiy va huquqiy jihatdan kuchli himoyaga muhtoj shaxslar, jumladan voyaga yetmaganlar mehnatiga bagʻishlangan bobda turadi. Ish vaqtiga oid moddalar esa oʻn uchinchi bobda joylashgan.**
   *The answer is not in the working-time chapter at all. Article four hundred fifteen is two hundred thirty-three articles after Article one hundred eighty-two, in chapter twenty-five, on the work of people who need strong social and legal protection, minors among them, while the working-time articles sit in chapter thirteen.*
   ▸ a line of 581 article ticks; 182 and 415 marked; the distance; the two chapter names
22. **Bir yuz sakson uchinchi modda — chalgʻituvchi modda. U soʻrovning soʻzlariga juda yaqin keladi, chunki unda qisqartirilgan ish vaqti haqida gap boradi, va shu bilan birga unda birorta ham son yoʻq. Unda qisqartirilgan ish vaqti belgilanadigan toifalar sanab oʻtilgan, jumladan oʻn sakkiz yoshga toʻlmagan xodimlar ham, va u toʻrt yuz oʻn beshinchi moddaga ishora qiladi. Biroq necha soat ekanini aytmaydi.**
   *Article one hundred eighty-three is a decoy. It matches the query's wording closely, because it speaks of reduced working time, and it contains no number. It does list the categories that get shorter hours, including employees under eighteen, and it points to Article four hundred fifteen, but it does not say how many.*
   ▸ Art. 183's text with 'qisqartirilgan' and the reference '415-moddasi' lit; a cross on 'a number'
23. **Endi qidiruvning oʻziga oʻtamiz. Yozib olingan yurishda agent ish haftasini qidirdi va beshta modda qaytdi: bir yuz sakson ikkinchi, bir yuz sakson toʻrtinchi, uch yuz toʻqson yettinchi, toʻrt yuz oʻn beshinchi va toʻrt yuz yigirma yettinchi. Javob yozilgan modda toʻrtinchi oʻrinda chiqdi.**
   *Now the search itself. In the recorded run the agent searched for the working week and got five articles back: one hundred eighty-two, one hundred eighty-four, three ninety-seven, four fifteen and four twenty-seven. The article that holds the answer came fourth.*
   ▸ the recorded search observation, five lines; 415 lit at position four
24. **Bu oʻrin muhim. Qidirib topish natijasiga bitta savol beramiz, va uni key dagi toʻliqlik deb ataymiz: etalon moddalar qaytgan key ta natija orasida bormi? Bu yerda etalon moddalar javobda havola qilingan ikkita modda, yaʼni bir yuz sakson ikkinchi va toʻrt yuz oʻn beshinchi moddalar.**
   *That position matters. We ask one question of a retrieval result, which we call recall at k: were the gold articles among the k that came back? Here the gold articles are the two the answer cites, one eighty-two and four fifteen.*
   ▸ the five results as slots; k as a bracket; the two gold articles marked
25. **Keling, toʻxtab oʻylab koʻraylik: agar qidiruv faqat uchta modda qaytarganida, qaysi etalon moddani yoʻqotgan boʻlardik, va toʻliqlik qancha boʻlardi?**
   *Let's stop and think: if the search had returned only three articles, which gold article would we have lost, and what would the recall be?*
   ▸ pause card
26. **Toʻrt yuz oʻn beshinchi moddani, yaʼni sonlar yozilgan moddani yoʻqotgan boʻlardik. Eng yuqoridagi uchta boʻyicha toʻliqlik ikkidan bir boʻlardi, beshta boʻyicha esa u birga teng. Agentning qoʻlida bir yuz sakson ikkinchi modda boʻlardi, voyaga yetmaganlar uchun soatlarni belgilaydigan hech narsa esa boʻlmasdi.**
   *We would have lost Article four fifteen, the one with the numbers. Recall at three would be one half, and at five it is one. The agent would have had Article one hundred eighty-two and nothing that states the hours for minors.*
   ▸ k = 3 bracket covering 182, 184, 397: 415 outside, crossed; recall 1/2 and 1 beside; no invented answer
27. **Demak, generatsiya boshlanishidan oldinoq generator nima deya olishini qidirib topish hal qiladi. Qidirib topish esa boʻlak qaytaradi, shuning uchun keyingi savol — boʻlaklar qanday hosil qilinadi.**
   *So retrieval decides what the generator can say before any generation happens. And what retrieval returns is a chunk, so the next question is how the chunks are made.*
   ▸ the three bars: retrieve -> chunk -> say, the middle one lit

### 5-boʻlim · Section 5 — Nega shiftni boʻlaklarga ajratish belgilaydi? · Why chunking decides the ceiling
28. **Qidirib topish faqat boʻlakni qaytara oladi. Agar savolga javob beradigan gap ikkita boʻlakka boʻlinib ketgan boʻlsa, hech qanday tartiblash funksiyasi uni tiklay olmaydi: boʻlaklarning hech birida javob yoʻq, shuning uchun hech biriga javobni oʻz ichiga olgan boʻlak sifatida ball qoʻyib boʻlmaydi.**
   *Retrieval can only hand back a chunk. If the sentence that answers the question is split across two chunks, no ranking function recovers it: neither chunk contains the answer, so neither can be scored as containing it.*
   ▸ a sentence strip cut in two; each half scored low; a ranking arrow that finds nothing
29. **Shuning uchun boʻlaklarga ajratish keyingi komponentlar tuzata olmaydigan yagona qarordir. Yaxshiroq qayta saralovchi birinchi pogʻona topgan narsalarning tartibini oʻzgartiradi. Lekin u ikkiga boʻlib tashlangan qoidani yoʻqdan paydo qila olmaydi.**
   *That makes chunking the one decision the later components cannot repair. A better reranker reorders what the first stage found. It cannot conjure a clause that was cut in half.*
   ▸ a reranker box reordering two strips, the half-clause missing from both
30. **Bu ziddiyat muqarrar. Katta boʻlaklar ishonchli topiladi, lekin ular moslikni xiralashtiradi va kontekstni behuda sarflaydi. Kichik boʻlaklar aniq mos keladi, lekin ular oʻzini tushunarli qiladigan atrofdagi matnni yoʻqotadi.**
   *The tension is fixed. Large chunks are retrieved reliably, but they dilute the match and waste context. Small chunks match precisely, but they lose the surrounding text that makes them interpretable.*
   ▸ a slider from small to large chunks; two columns of pros and cons
31. **Katta boʻlakning birinchi maʼruzadan maʼlum boʻlgan ikkinchi narxi ham bor: u har bir navbatda oynadan joy egallaydi, oyna uchun toʻlanadigan narx esa uzunlikning kvadrati kabi oʻsadi.**
   *The large chunk has a second price, which we know from the first lecture: it takes room in the window on every turn, and the window bill grows with the square of the length.*
   ▸ a big chunk block in the window bar; the quadratic bill curve from Lecture 1 in the corner
32. **Aniqroq aytsak, «oʻn oltidan oʻn sakkiz yoshgacha boʻlgan xodimlar» va «haftasiga oʻttiz olti soat» — bitta qoidaning ikki yarmi. Ularning orasiga chegara qoʻysak, korpus endi savolga javob bermaydi.**
   *Concretely, employees aged sixteen to eighteen and thirty-six hours per week are the two halves of one clause. Put a boundary between them, and the corpus no longer answers the question.*
   ▸ the real clause of Art. 415 with the age half and the hours half coloured, a cut between them
33. **Keling, haqiqiy moddani, yaʼni toʻrt yuz oʻn beshinchi moddani boʻlaklarga ajratib, bu qanday yuz berishini kuzataylik.**
   *Let's cut a real article, Article four fifteen, and watch this happen.*
   ▸ Art. 415 as one long strip of 579 characters

### 6-boʻlim · Section 6 — Bitta moddani boʻlaklashning toʻrt yoʻli · Four ways to cut one article
34. **Mana toʻrt yuz oʻn beshinchi modda korpusda qanday saqlangan boʻlsa, shu koʻrinishda: bitta sarlavha qatori va ikkita qism, jami besh yuz yetmish toʻqqiz belgi. Birinchi qismda ikkala yosh oraligʻi ham, haftalik soatlar ham bor. Ikkinchi qismda esa oʻquv yili davomida ishlaydigan oʻquvchilar koʻpi bilan buning yarmicha ishlashi mumkinligi aytilgan. Soʻrovimiz shunday: oʻn yetti yoshli xodim necha soat ishlashi mumkin?**
   *Here is Article four fifteen as the corpus stores it: a heading line and two paragraphs, five hundred seventy-nine characters in all. The first paragraph holds both age bands and the weekly hours. The second says that students who work during the school year may work at most half of that. The query is how many hours may a seventeen-year-old work.*
   ▸ the article as a strip: heading, paragraph 1, paragraph 2, with character counts; the query slip above
35. **Birinchi usul — qatʼiy oʻlchamli boʻlaklash: har bir yuz ellik belgidan keyin kesamiz. Natijada toʻrtta boʻlak hosil boʻladi. Birinchisida yosh oraligʻi, ikkinchisida esa oʻttiz olti soat turadi. Chegara qoidaning ichiga tushib qoladi.**
   *First, fixed-size: cut every one hundred fifty characters. That gives four chunks. The first holds the age band, and the second holds the thirty-six hours. The boundary falls inside the clause.*
   ▸ row 1: four equal pieces over the strip; the first lit for the ages, the second for the hours; cut marks
36. **Bu boʻlaklarning hech biri soʻrovga yakka oʻzi javob bermaydi. Ularning har birida qoidaning faqat bir yarmi bor, shuning uchun bunday boʻlaklashda hech qanday tartiblash javobni topa olmaydi.**
   *Neither of these chunks answers the query on its own. Each holds one half of the clause, so under this cut no ranking can find the answer.*
   ▸ the two pieces in orange with a cross; the tested flag 'answers alone' false
37. **Ikkinchi usul — gap boʻyicha boʻlaklash: gaplar tugagan joyda kesamiz. Natijada uchta boʻlak hosil boʻladi: alohida sarlavha, birinchi qism va ikkinchi qism. Birinchi qismda ikkala yarim ham bor, shuning uchun soʻrovga javob berish mumkin. Alohida turgan sarlavha esa hech qanday qoidani bayon qilmaydi.**
   *Second, sentence: cut at sentence ends. That gives three chunks: the heading alone, the first paragraph, the second paragraph. The first paragraph holds both halves, so the query is answerable. The heading alone states no rule.*
   ▸ row 2: three pieces; paragraph 1 green, the heading and paragraph 2 orange
38. **Uchinchi usul — maʼno boʻyicha boʻlaklash: qoʻshni gaplar bitta mavzuda qolar ekan, ularni birlashtiramiz, mavzu oʻzgargan joyda esa kesamiz. Sarlavha oʻzi boshlab beradigan qoidaga qoʻshilib ketadi. Bizda hali vektorlash bosqichi qurilmagan, shuning uchun bu qator taxminiy tasvir boʻlib, birlashtirishni qoʻlda bajarganmiz.**
   *Third, semantic: merge adjacent sentences while they stay on one topic, and cut where the topic shifts. The heading is absorbed into the clause it introduces. We have no embedding pass built yet, so this row is an illustration with the merge done by hand.*
   ▸ row 3: two pieces, heading + paragraph 1 green; dashed illustrative frame, REC R2 note
39. **Toʻrtinchi usul — ierarxik boʻlaklash: har bir qismni oldiga sarlavha qoʻyilgan bola boʻlak sifatida saqlaymiz, butun moddani esa uning ota boʻlagi sifatida saqlab qolamiz. Qidirib topishda soʻrov bilan kichik birlik solishtiriladi, promptga esa katta birlikni qoʻyish mumkin.**
   *Fourth, hierarchical: store each paragraph as a child with the heading placed in front of it, and keep the whole article as its parent. Retrieval matches the small unit, and the prompt can carry the large one.*
   ▸ row 4: two children with the heading prefix, the parent bar under them
40. **Yana bir vosita — ustma-ust tushadigan oyna: qoʻshni boʻlaklarda ellik belgi ustma-ust tushadigan qilamiz. Shu oʻlchamda u qatʼiy oʻlchamli boʻlaklashni qutqaradi, chunki endi ikkinchi boʻlakda ikkala yarim ham bor.**
   *One more tool is the overlapping window: let neighbouring chunks share fifty characters. At this size it rescues the fixed cut, because the second chunk now holds both halves.*
   ▸ the fixed row again with overlap: a chunk starting at 100 covers both halves, green
41. **Lekin bu qutqaruv chegara tasodifan qayerga tushishiga bogʻliq. Oʻlchamni bir yuz belgidan ikki yuz belgigacha oʻntadan oshirib sinab koʻraylik: ustma-ust qism boʻlmasa, oʻn bitta oʻlchamdan uchtasida javob beradigan boʻlak qoladi, ellik belgilik ustma-ust qism bilan esa oʻn bittadan oltitasida.**
   *But the rescue depends on where the boundary happens to fall. Try sizes from one hundred to two hundred characters in steps of ten: without an overlap three of the eleven sizes leave a chunk that answers, and with an overlap of fifty, six of the eleven.*
   ▸ a row of 11 size cells for each setting: 3 green, then 6 green
42. **Keling, toʻxtab oʻylab koʻraylik: oʻn yetti yoshli xodim haqidagi soʻrov uchun toʻrt usulning qaysilari javobni bitta boʻlak ichida qoldiradi?**
   *Let's stop and think: for the query about a seventeen-year-old, which of the four cuts leave the answer inside a single chunk?*
   ▸ pause card
43. **Gap boʻyicha, maʼno boʻyicha va ierarxik boʻlaklash qoldiradi, ota boʻlak sifatidagi butun modda ham qoldiradi. Qatʼiy oʻlchamli boʻlaklash esa shu oʻlchamda qoldirmaydi. Bu usullar narxi jihatidan farq qiladi, va bu keyingi boʻlimning mavzusi.**
   *Sentence, semantic and hierarchical do, and so does the whole article as the parent. Fixed-size, at this size, does not. The cuts differ in what they cost, and that is the next section.*
   ▸ the four rows with a tick or a cross at the end of each, the answer chunk in green

### 7-boʻlim · Section 7 — Har bir usul nima qiladi va qanchaga tushadi · What each cut does, and costs
44. **Qatʼiy oʻlchamli boʻlaklash arzon, bir xil va koʻr. Unga na model, na tuzilma kerak, lekin uning chegarasi qoida qayerda tugashini bilmaydi. Ustma-ust qism zararni kamaytiradi, lekin uni yoʻqotmaydi.**
   *Fixed-size is cheap, uniform and blind. It needs no model and no structure, but its boundary does not know where a clause ends. An overlap reduces the damage and does not remove it.*
   ▸ the fixed row; labels cheap / uniform / blind; the overlap grid beside it
45. **Gap boʻyicha boʻlaklash qoidani butunligicha saqlaydi, shuning uchun soʻrovga javob berish mumkin boʻladi. Lekin sarlavha hech qanday qoidani bayon qilmaydigan alohida boʻlakka aylanadi, ikki gapdan iborat qoida esa baribir boʻlinib ketadi.**
   *Sentence cutting keeps the clause intact, which is why the query is answerable. But the heading becomes a chunk of its own that states no rule, and a clause of two sentences still splits.*
   ▸ the sentence row; the heading chunk orange; a two-sentence clause splitting
46. **Maʼno boʻyicha boʻlaklash sarlavhani u boshlab beradigan qoidaga qoʻshib yuboradi. Uning narxi — indeks qurilayotganda butun korpus boʻylab vektorlash bosqichi: har bir gap vektorga aylantiriladi, soʻng qoʻshni gaplar solishtiriladi.**
   *Semantic cutting absorbs the heading into the clause it introduces. Its price is an embedding pass over the corpus at build time: every sentence is turned into a vector, and then neighbours are compared.*
   ▸ the semantic row; a pass of vectors over sentences; the price tag 'build time'
47. **Ierarxik boʻlaklash ikkala darajani ham saqlaydi. Bola boʻlak aniq moslik uchun yetarlicha kichik, ota boʻlak esa oʻqish uchun yetarlicha katta. Sarlavha har bir bola boʻlakning oldiga qoʻshiladi, shuning uchun bola boʻlak hech qachon oʻz qamrovini yoʻqotmaydi.**
   *Hierarchical cutting stores both levels. The child is small enough to match precisely, and the parent is large enough to be read. The heading is prepended to every child, so a child never loses its scope.*
   ▸ the hierarchical row; the heading prefix highlighted on each child
48. **Korpus buni arzon bajarishga imkon beradimi yoki yoʻqmi — bu keyingi savol. Qonunchilik matnlari uchun imkon beradi.**
   *Whether the corpus lets us do this cheaply is the next question. For legislation, it does.*
   ▸ a question mark over the corpus record

### 8-boʻlim · Section 8 — Nega huquqiy matn ierarxik boʻlaklashga mos keladi? · Why legal text suits hierarchical chunking
49. **Aksariyat korpuslarda tuzilmani taxmin qilishga majbur boʻlamiz. Qonunchilik esa uni bizga tayyor holda beradi: har bir moddaning raqami, sarlavhasi va qismlari bor, korpus esa ularni formatlash sifatida emas, alohida maydonlar sifatida beradi.**
   *Most corpora make us guess at the structure. Legislation hands it to us: every article has a number, a heading and paragraphs, and the corpus ships them as fields rather than as formatting.*
   ▸ a messy text blob versus a record with named fields
50. **Keling, korpusimizdagi bitta yozuvni koʻrib chiqaylik: modda identifikatori, koʻrsatiladigan raqam, sarlavha, kodeksning boʻlimi, bob va matn. Demak, ota va bola boʻlaklarga ajratish uchun na model, na evristika kerak: modda — ota boʻlak, qism — bola boʻlak, bob esa bobo boʻlak.**
   *Look at one record of our corpus: the article identifier, the displayed number, the title, the section, the chapter and the text. So the parent and child split needs no model and no heuristic: the article is the parent, the paragraph is the child, and the chapter is the grandparent.*
   ▸ the real record of Art. 415 as a field list; arrows: chapter, article, paragraph as a three-level tree
51. **Korpusimizda qismlarni sanash mumkin. Besh yuz sakson bitta moddada uch ming oltita qism bor, demak, ierarxik indeksda uch ming oltita bola boʻlak boʻladi, va ularning har biri oʻz sarlavhasini olib yuradi.**
   *On our corpus the paragraphs are countable. The five hundred eighty-one articles hold three thousand six paragraphs, so a hierarchical index has three thousand six children, each carrying its heading.*
   ▸ 581 article blocks fanning out into 3,006 small blocks; a count beside each
52. **Qamrovni sarlavha beradi. «Haftasiga oʻttiz olti soat» degan ibora yakka oʻzi hech narsani anglatmaydi. Lekin uni «Oʻn sakkiz yoshgacha boʻlgan xodimlar uchun qisqartirilgan ish vaqti davomiyligi» degan sarlavhadan keyin qoʻysak, uni «oʻttiz olti» degan soʻzni umuman ishlatmaydigan soʻrov bilan ham topish mumkin boʻladi.**
   *The heading carries the scope. Thirty-six hours per week means nothing alone. Placed after the heading, reduced working time of employees under eighteen, it becomes retrievable by a query that never uses the word thirty-six.*
   ▸ the bare hours clause fading in; the heading snaps on above it; a query slip matching the heading
53. **Xuddi shu usul boshqa matnlarda ish bermaydi. Ishonchli sarlavhalari boʻlmagan matnda, masalan, qoʻllanmada yoki nutqning yozib olingan matnida, ierarxik boʻlaklash darajalarni taxmin qilib aniqlash uchun modelga muhtoj boʻladi, va shunda uning sifati oʻsha taxminning sifatidan oshmaydi.**
   *The same trick fails elsewhere. On prose with no reliable headings, a manual or a transcript, hierarchical chunking needs a model to infer the levels, and then it is only as good as that inference.*
   ▸ a heading-less text block with a question mark on each level; a model box inferring
54. **Demak, nimani saqlashni bilamiz. Endi ikkinchi yarmiga oʻtamiz: qidirib topish oʻz ishini bajarib boʻlgach, modelga nima yetib boradi.**
   *So we know what to store. Now the other half: what reaches the model when retrieval has done its work.*
   ▸ the stored tree and the prompt strip on the right

### 9-boʻlim · Section 9 — Boyitish: modelga aslida nima yetib boradi · Augmentation: what actually reaches the model
55. **Qidirib topish boʻlaklarni qaytaradi. Boyitish esa ularning promptda qanday koʻrinishini hal qiladi va bunda uchta tanlov qiladi, uchalasi ham javobni oʻzgartiradi.**
   *Retrieval returns chunks. Augmentation decides how they appear in the prompt, and it makes three choices, all of which change the answer.*
   ▸ a prompt strip; three tags: identifier, order, budget
56. **Birinchi tanlov — identifikatorni olib borish. Har bir boʻlakning yoniga modda raqamini qoʻyamiz. Model koʻra olmaydigan havolani u oʻzi toʻqib chiqaradi, sakkizinchi maʼruzada esa aynan shu narsa baholanadi.**
   *First, carry the identifier. We paste the article number beside each chunk. A citation the model cannot see is a citation it will invent, and Lecture eight grades exactly that.*
   ▸ a chunk with and without '[Art. 415]' beside it; the observation of the recorded run that starts with the number
57. **Bu qanday koʻrinishini biz allaqachon koʻrganmiz: vositalarsiz yurish oʻttiz olti va yigirma toʻrt soat uchun bir yuz sakson uchinchi moddaga havola qildi, yaʼni toʻgʻri sonlarni notoʻgʻri manba ostida keltirdi. Generatsiya xotiradan javob berdi, va uni matnga bogʻlab turadigan identifikator yoʻq edi.**
   *We have already seen what that looks like: the run without tools cited Article one hundred eighty-three for the thirty-six and twenty-four hours, which are right numbers under the wrong source. Generation answered from memory, and no identifier was there to hold it to the text.*
   ▸ the no-tools answer with [Art. 183] crossed and [Art. 415] beside it; REC note not needed: recorded runs
58. **Ikkinchi tanlov — tartibni oʻylab belgilash. Lyu va uning hamkasblari ikki ming yigirma uchinchi yilda shuni aniqladilarki, kerakli parcha uzun kontekstning ikki chetidan birida emas, balki oʻrtasida turganda aniqlik pasayadi. Key beshga yaqin boʻlganda bu taʼsir kichik. Key ellikka teng boʻlganda esa kichik emas.**
   *Second, order deliberately. Liu and colleagues, in twenty twenty-three, found that accuracy drops when the needed passage sits in the middle of a long context rather than at either end. With k around five this is small. At k equal to fifty it is not.*
   ▸ the schematic from Lecture 3: ends high, middle low; two prompt strips: five chunks, fifty chunks
59. **Uchinchi tanlov — oynani tejab taqsimlash. Boʻlaklar oynadagi joy uchun qoralama bilan raqobatlashadi. Uchinchi maʼruzada kuzatuvni cheklash oʻn bir navbat oʻrniga oltmish ikki navbat berdi, yaʼni uzunlik besh butun oʻndan olti marta oshdi. Butun modda oʻrniga qoidani sarlavhasi bilan qaytarish ham xuddi shu richagdan foydalanishdir.**
   *Third, budget the window. Chunks compete with the scratchpad for space. In the third lecture capping the observation bought eleven turns against sixty-two, five and six-tenths times the length. Returning the clause with its heading instead of the whole article is the same lever.*
   ▸ two row bars 11 and 62 from Lecture 3; a short chunk next to a whole article
60. **Biz foydalanadigan prompt tartibi mana shunday: har bir boʻlakda identifikator, keyin boʻlaklarning oʻzi, eng oxirida esa savol. Keyingi boʻlimda bularning barchasi nega aynan loyihada baholanishini koʻramiz.**
   *That is the order of the prompt we will use: identifier on each chunk, the chunks, then the question last. Next, why all of this is what the project grades.*
   ▸ the prompt strip: [Art. N] chunk, [Art. N] chunk, question

### 10-boʻlim · Section 10 — Nega bu muhim: boʻlaklarga ajratish — 2-bosqichning richagi · Why this matters: chunking is the Sprint 2 lever
61. **Ikkinchi bosqich ajratib qoʻyilgan soʻrovlar toʻplamida key dagi toʻliqlik bilan, birinchi bosqichdagi tayanch natijamizga nisbatan baholanadi. Key dagi toʻliqlik bitta narsani soʻraydi: etalon modda qaytgan key ta boʻlak orasida bormi? Biz buni hozirgina hisobladik: ikkita moddadan iborat etalon toʻplam va beshta natija qaytargan qidiruv.**
   *Sprint two is scored as recall at k on a held-out query set, against your sprint one baseline. Recall at k asks one thing: was the gold article among the k chunks returned? We computed it a moment ago: a gold set of two, and a search of five.*
   ▸ the sprint timeline, sprint 2 lit; the recall bracket from the worked example with 1/2 and 1
62. **Keyingi har bir komponent shu son bilan chegaralangan. Kross-enkoderli qayta saralovchi biz topgan key ta boʻlakning tartibini oʻzgartiradi. Agar etalon modda ular orasida boʻlmasa, qayta saralovchining shifti nolga teng.**
   *Every later component is bounded by that number. A cross-encoder reranker reorders the k we retrieved. If the gold article is not among them, the reranker's ceiling is zero.*
   ▸ a k-slot row without the gold article; a reranker arrow ending in zero
63. **Shuning uchun birinchi navbatda boʻlaklarga ajratishni oʻzgartiramiz. Bu butun tizimdagi eng arzon oʻzgartirish: na model, na oʻqitish kerak, faqat indeksni bir marta qayta quramiz. Va bu shiftni boʻlib taqsimlash oʻrniga uni koʻtaradigan yagona oʻzgartirishdir.**
   *So we change chunking first. It is the cheapest edit in the stack: no model, no training, one rebuild of the index. And it is the only edit that raises the ceiling instead of dividing it up.*
   ▸ a stack of edits ordered by cost; chunking on the bottom, lit
64. **Va buni halol oʻlchaymiz. Indeksni har bir usul bilan qayta quramiz va ularning barchasi uchun key dagi toʻliqlikni koʻrsatamiz. «Biz ierarxik boʻlaklashni tanladik» degan gap natija emas. Toʻrt qatorli jadval esa natijadir.**
   *And we measure it honestly. We rebuild the index under each strategy and report recall at k for all of them. We chose hierarchical chunking is not a result. A table with four rows is.*
   ▸ an empty four-row table: fixed-size, sentence, semantic, hierarchical, with recall at 5 column; dashed frame; REC R1 note
65. **Qidirib topish sifatining shifti indeks qurilganda, poli esa soʻrov kelganda belgilanadi. Maʼruzaning nolinchi qismi shift haqida edi. Modulning qolgan qismi esa ungacha boʻlgan farqni qisqartirishga bagʻishlangan.**
   *Retrieval quality has a ceiling set when the index is built and a floor set when the query arrives. This lecture's first part was about the ceiling. The rest of the module is about closing the gap to it.*
   ▸ a ceiling line and a floor line; the gap between them labelled
66. **Mana shu bilan nolinchi qismni tugatamiz: qidirib topish nega kerakligini, toʻrt pogʻonani, shiftni nega boʻlaklarga ajratish belgilashini, bitta moddani boʻlaklashning toʻrt yoʻlini va prompt nimani olib borishini koʻrdik. Endi polga oʻtamiz: boʻlaklar tayyor boʻlgach, kerakli boʻlaklarni qanday qilib roʻyxatning yuqorisiga chiqaramiz?**
   *That finishes part zero: why retrieval, the four stages, why chunking sets the ceiling, four cuts of one article, and what the prompt carries. Now we turn to the floor: once the chunks exist, how do we get the right ones to the top?*
   ▸ recap strip of part zero; the floor line lit

## Part 1 — Qidirib topish sifatini yaxshilash

### 11-boʻlim · Section 11 — Nega birinchi pogʻonadagi qidirib topish yetarli emas? · Why isn't first-stage retrieval enough?
67. **Birinchi pogʻona korpusdagi har bir boʻlakka ball qoʻyishi kerak, shuning uchun u tezlik uchun quriladi. Shu cheklangan vaqt ichida ishlay oladigan ball funksiyasi soʻrovga va boʻlakka alohida-alohida qaraydi, soʻng ikkala xulosani solishtiradi.**
   *The first stage must score every chunk in the corpus, so it is built for speed. That budget buys a scoring function that looks at the query and at the chunk separately, and then compares the two summaries.*
   ▸ a query summary and a chunk summary, compared by a dot between them
68. **Ularni alohida baholash indeksni mumkin qiladi, chunki boʻlaklarning ballari uchun kerakli hisobni oldindan bajarib qoʻyish mumkin. Lekin aynan shu sababli oʻzaro taʼsir yoʻqoladi. Oʻn sakkiz yoshga toʻlmagan xodimlar va qisqartirilgan ish vaqti haqidagi soʻrovni olaylik: bu ikki iboraning har biri alohida olganda bir yuz sakson uchinchi moddaga kuchli mos keladi. Faqat ularni modda bilan yonma-yon oʻqiganimizdagina modda hech qanday chegarani belgilamasligi koʻrinadi.**
   *Scoring them separately is what makes an index possible, because chunk scores can be precomputed. It is also what loses the interaction. Take the query about employees under eighteen and reduced working time: both phrases match Article one hundred eighty-three strongly on their own. Only reading them against the article shows that it states no limit.*
   ▸ Art. 183 with two lit phrases matching; a cross on 'states a limit'
69. **Sodda qidiruvimiz bu taʼsirni koʻrsatadi. Shu soʻrov uchun u toʻrt yuz oʻn beshinchi moddaga oʻn toʻrt, bir yuz sakson uchinchi moddaga esa oʻn ball qoʻyadi. Natijada chalgʻituvchi modda beshinchi oʻringa chiqadi, va u oʻzidan pastda turishi kerak boʻlgan birorta moddadan ham yuqorida emas.**
   *Our crude search shows the effect. For that query it scores Article four hundred fifteen fourteen, and Article one hundred eighty-three ten, which puts the decoy fifth, ahead of nothing it should be behind.*
   ▸ the real naive ranking, eight rows with scores; 415 first, 183 fifth
70. **Shuning uchun ikki pogʻonadan foydalanamiz. Avval arzon usul bilan ellikta nomzodni qidirib topamiz, keyin oʻsha elliktaga qimmat usul bilan qaytadan ball qoʻyamiz. Qimmat model uchun har bir soʻrovda yetti ming uch yuz oltmish sakkiz marta emas, ellik marta toʻlaymiz, yaʼni taxminan bir yuz qirq yetti marta kamroq.**
   *So we use two stages. We retrieve fifty candidates cheaply, then rescore those fifty expensively. We pay the expensive model fifty times per query instead of seven thousand three hundred sixty-eight times, about one hundred forty-seven times fewer.*
   ▸ 7,368 dots narrowing to 50; the count of passes beside each; the ratio
71. **Butun tuzilma shu nomutanosiblikka asoslangan. Toʻliqlik birinchi pogʻonaning vazifasi, va uni keyinroq tiklab boʻlmaydi. Natijalar aniqligi (precision) esa ikkinchi pogʻonaning vazifasi, va unga erishish arzon.**
   *The asymmetry is the whole design. Recall is the first stage's job, and it cannot be recovered later. Precision is the second stage's job, and it is cheap to buy.*
   ▸ two labels: recall -> first stage, precision -> second stage
72. **Nolinchi qismdan eslaylik: yozib olingan qidiruvimizda etalon modda beshtadan toʻrtinchi oʻrinda chiqqan edi. Birinchi pogʻonaga beshta emas, ellikta oʻrin berish orqali shunday modda umuman nomzodlar toʻplamiga kirishini taʼminlaymiz.**
   *Recall from the first part that in our recorded search the gold article came fourth of five. Giving the first stage fifty places instead of five is how we make sure such an article is in the pool at all.*
   ▸ the 5-slot row widening into a 50-slot row with 415 inside

### 12-boʻlim · Section 12 — Qidirib topish va qayta saralash voronkasi · The retrieve-then-rerank funnel
73. **Mana butun voronka. Birinchi pogʻonaga yetti ming uch yuz oltmish sakkizta modda kiradi. Eng yuqoridagi elliktasi kross-enkoderga oʻtadi. Eng yuqoridagi beshtasi esa generatorga boradi.**
   *Here is the whole funnel. Seven thousand three hundred sixty-eight articles enter the first stage. The top fifty go to a cross-encoder. The top five go to the generator.*
   ▸ the slide's funnel: all chunks, top 50, top 5, generator; arrows named first stage and cross-encoder
74. **Asosiy gap narxdagi nomutanosiblikda. Birinchi pogʻona har bir moddaga, yaʼni eng dagʻal boʻlaklashdagi har bir boʻlakka ball qoʻyadi, shuning uchun u arzon boʻlishi shart. Kross-enkoder esa faqat elliktasiga ball qoʻyadi, shuning uchun uning har bir nomzodni modeldan bir marta oʻtkazishga qurbi yetadi.**
   *The cost asymmetry is the point. The first stage scores every article, chunks at the coarsest cut, so it must be cheap. The cross-encoder scores only fifty, so it can afford a forward pass for each.*
   ▸ the two arrows with cost tags: cheap, all; expensive, fifty
75. **Toʻliqlik birinchi oʻqda belgilanadi: agar etalon modda elliktaning orasida boʻlmasa, undan keyingi hech bir qism uni topa olmaydi. Natijalar aniqligi esa ikkinchi oʻqda belgilanadi: qayta saralovchining vazifasi etalon moddani generator oʻqiydigan beshtaning orasiga chiqarishdir.**
   *Recall is set at the first arrow: if the gold article is not among the fifty, nothing downstream can find it. Precision is set at the second: the reranker's job is to put the gold article among the five the generator reads.*
   ▸ the gold article dot passing the first arrow, then moving up inside the top 50
76. **Nega oxirida aynan beshta? Chunki generatorning oynasi tanqis va oʻrin muhim, buni uchinchi maʼruza koʻrsatgan edi: qisqa va yaxshi tartiblangan kontekst uzun kontekstdan yaxshiroq natija beradi.**
   *Why five at the end? Because the generator's window is scarce and position matters, as the third lecture showed: a short, well-ordered context beats a long one.*
   ▸ the top 5 strip with the position curve in the corner
77. **Keling, toʻxtab oʻylab koʻraylik: birinchi pogʻonada etalon modda ellik birinchi oʻrinda turibdi. Kross-enkoder uni qutqara oladimi?**
   *Let's stop and think: the gold article ranks fifty-first in the first stage. Can a cross-encoder rescue it?*
   ▸ pause card
78. **Yoʻq. Kross-enkoder faqat elliktasini koʻradi, shuning uchun ellik birinchi oʻrindagi etalon modda unga hech qachon yetib bormaydi. Qayta saralovchi oʻziga berilgan moddani yuqoriga koʻtara oladi. Lekin yangisini qoʻsha olmaydi.**
   *No. The cross-encoder only sees the fifty, so a gold article in fifty-first place never reaches it. A reranker can promote an article it was given. It cannot add one.*
   ▸ the gold dot outside the top 50 box, crossed; the reranker arrow skipping it

### 13-boʻlim · Section 13 — Soʻrovni boʻlakka nisbatan baholashning ikki yoʻli · Two ways to score a query against a chunk
79. **Birinchi pogʻonadagi qidirib topuvchi soʻrovni va har bir boʻlakni bir-biridan mustaqil ravishda kodlaydi, soʻng ikkala xulosani solishtiradi. Boʻlaklar tomoni bir marta hisoblanadi, shuning uchun butun korpusga ball qoʻyish arzon. Oltinchi maʼruzada shunday qidirib topuvchini quramiz.**
   *A first-stage retriever encodes the query and each chunk independently, and compares the two summaries. The chunk side is computed once, so scoring the whole corpus is cheap. Lecture six builds one.*
   ▸ definition card: two towers, query and chunk, a comparison dot; 'precomputed' on the chunk side
80. **Kross-enkoder esa soʻrov bilan boʻlakni modelga birgalikda, bitta ketma-ketlik sifatida beradi va bitta moslik ballini chiqaradi. Bu yerda hech narsani oldindan hisoblab boʻlmaydi: har bir soʻrov va boʻlak juftligi uchun modeldan bir marta oʻtkazish kerak.**
   *A cross-encoder feeds the query and the chunk to the model together, as one sequence, and outputs a single relevance score. Nothing can be precomputed: every query and chunk pair costs a forward pass.*
   ▸ definition card: one sequence 'query [SEP] chunk' into one box and a score; a pass counter
81. **Buni ikki holat orasidagi farq deb tasavvur qilamiz: birinchisida ikki kishi har biri oʻz sahifasini alohida xulosa qiladi, ikkinchisida esa bitta kishi savol bilan sahifani yonma-yon qoʻyib oʻqiydi.**
   *Think of it as the difference between two people who each summarise a page separately, and one person who reads the question and the page side by side.*
   ▸ two summaries side by side versus one reader with the question and page together
82. **Bu yerda birinchi pogʻona bir yuz sakson uchinchi va toʻrt yuz oʻn beshinchi moddalarni taklif qiladi. Kross-enkoder «oʻn yetti yoshli xodim necha soat ishlashi mumkin?» degan savolni har bir modda bilan yonma-yon oʻqiydi va faqat toʻrt yuz oʻn beshinchi moddada son borligini payqaydi.**
   *Here the first stage proposes Article one hundred eighty-three and Article four hundred fifteen. The cross-encoder reads how many hours may a seventeen-year-old work alongside each one, and notices that only Article four hundred fifteen contains a number.*
   ▸ the two articles with the query beside; digits scanned: 183 none, 415 two; REC R3 note and dashed frame, the scores are not invented
83. **Bu tuzilmani parchalarni tartiblash uchun ikki ming oʻn toʻqqizinchi yilda Nogeyra va Cho taklif qilgan, va u hanuzgacha ikkinchi pogʻonaning standart usuli boʻlib qolmoqda.**
   *Nogueira and Cho introduced this design for passage ranking in twenty nineteen, and it remains the standard second stage.*
   ▸ a reference line: Nogueira and Cho 2019

### 14-boʻlim · Section 14 — Oʻrinlarning teskari qiymatlari boʻyicha birlashtirish · Reciprocal rank fusion
84. **Faraz qilaylik, ikkita qidirib topuvchi bitta korpusni tartiblaydi, masalan, kalit soʻzli qidirib topuvchi va keyingi maʼruzadagi zich qidirib topuvchi. Endi bizda ikkita tartiblangan roʻyxat bor. Ularni qanday birlashtiramiz?**
   *Suppose two retrievers rank the same corpus, say a keyword one and, from the next lecture, a dense one. We now have two ordered lists. How do we merge them?*
   ▸ two ranked columns A and B with an arrow to a question mark
85. **Javob ballar bilan emas, oʻrinlar bilan ishlaydi. Ikki qidirib topuvchi bir-biri bilan solishtirib boʻlmaydigan shkalalardagi sonlarni qaytaradi: biri noldan birgacha boʻlgan oʻxshashlik, ikkinchisi esa soʻz vaznlarining chegaralanmagan yigʻindisi. Oʻrinlarni esa kalibrlash shart emas.**
   *The answer works with ranks, not with scores. Two retrievers return numbers on incomparable scales: a similarity between zero and one against an unbounded sum of term weights. Ranks need no calibration.*
   ▸ two score columns with different scales; the ranks beside them
86. **Oʻrinlarning teskari qiymatlari boʻyicha birlashtirish har bir hujjatga shunday ball beradi: hujjat uchragan har bir roʻyxatda birni key bilan uning shu roʻyxatdagi oʻrni yigʻindisiga boʻlamiz, va bu kasrlarni qoʻshib chiqamiz. Key doimiysi odatda oltmishga teng qilib olinadi, bu qiymat ikki ming toʻqqizinchi yilda Kormak, Klark va Byuttcherdan kelgan.**
   *Reciprocal rank fusion gives each document the sum, over every list it appears in, of one over k plus its rank in that list. The constant k is sixty by convention, from Cormack, Clarke and Buettcher in two thousand nine.*
   ▸ the formula RRF(d) = sum over lists of 1 / (k + rank); k = 60 lit
87. **Key ni nega qoʻshamiz? U roʻyxatning yuqori qismini tekislaydi. Birinchi oʻrin oltmish birdan birni, yaʼni nol butun oʻn mingdan bir yuz oltmish toʻrtni beradi, uchinchi oʻrin esa oltmish uchdan birni, yaʼni nol butun oʻn mingdan bir yuz ellik toʻqqizni beradi. Uchinchi emas, birinchi oʻrinda boʻlish juda oz narsa qoʻshadi.**
   *Why the plus k? It flattens the top. First place gives one over sixty-one, which is zero point zero one six four, and third place gives one over sixty-three, which is zero point zero one five nine. First rather than third is worth very little.*
   ▸ the curve 1/(60+r) for r = 1..10, nearly flat; the first and third points labelled
88. **Demak, roʻyxatlar orasidagi kelishuv bitta roʻyxat ichidagi ustunlikdan kuchliroq. Ikkala qidirib topuvchiga ham yoqqan hujjat, hatto oʻrtaroq oʻrinlarda boʻlsa ham, faqat bittasi juda yaxshi koʻrgan hujjatdan koʻproq ball oladi.**
   *So agreement across lists beats dominance within one. A document that both retrievers like, even in middling places, outscores a document that only one of them loves.*
   ▸ two small stacks of middling places beating one tall first place
89. **Keling, buni toʻrtta modda misolida sonlar bilan koʻrsataylik.**
   *Let's put numbers on it with four articles.*
   ▸ the four article names appear

### 15-boʻlim · Section 15 — Misol: ikkita tartiblangan roʻyxatni birlashtirish · Worked example: fusing two rankings
90. **Ikkita qidirib topuvchi «oʻn yetti yoshli xodim necha soat ishlashi mumkin?» degan savol uchun toʻrtta nomzod moddani tartiblaydi. Ey roʻyxatida ikki yuz ellik sakkizinchi modda birinchi, bir yuz sakson uchinchi modda ikkinchi, toʻrt yuz oʻn beshinchi modda uchinchi, bir yuz sakson ikkinchi modda esa toʻrtinchi oʻrinda. Bi roʻyxatida toʻrt yuz oʻn beshinchi modda birinchi, bir yuz sakson ikkinchi modda ikkinchi, bir yuz sakson uchinchi modda esa uchinchi oʻrinda. Ikki yuz ellik sakkizinchi modda bi roʻyxatida yoʻq.**
   *Two retrievers rank four candidate articles for how many hours may a seventeen-year-old work. List A ranks Article two fifty-eight first, one eighty-three second, four fifteen third and one eighty-two fourth. List B ranks four fifteen first, one eighty-two second and one eighty-three third. Article two fifty-eight is not in list B.*
   ▸ the slide's table: articles, rank in A, rank in B; the ranks come from the slide's example; REC R4 note and dashed frame: these ranks are the slide's, not a run
91. **Ikki yuz ellik sakkizinchi modda bir marta uchraydi, shuning uchun u oltmish birdan bir ball oladi, yaʼni nol butun oʻn mingdan bir yuz oltmish toʻrt.**
   *Article two fifty-eight appears once, so it scores one over sixty-one: zero point zero one six four.*
   ▸ row 258: 1/61 = 0.0164
92. **Bir yuz sakson uchinchi modda oltmish ikkidan bir qoʻshuv oltmish uchdan bir ball oladi: nol butun oʻn mingdan uch yuz yigirma. Toʻrt yuz oʻn beshinchi modda oltmish uchdan bir qoʻshuv oltmish birdan bir ball oladi: nol butun oʻn mingdan uch yuz yigirma uch. Bir yuz sakson ikkinchi modda esa oltmish toʻrtdan bir qoʻshuv oltmish ikkidan bir ball oladi: nol butun oʻn mingdan uch yuz oʻn sakkiz.**
   *Article one eighty-three scores one over sixty-two plus one over sixty-three: zero point zero three two zero. Article four fifteen scores one over sixty-three plus one over sixty-one: zero point zero three two three. And article one eighty-two scores one over sixty-four plus one over sixty-two: zero point zero three one eight.*
   ▸ rows 183, 415, 182: each sum, then the score
93. **Ikki yuz ellik sakkizinchi moddani ey roʻyxati birinchi oʻringa qoʻygan edi, lekin u oxirgi oʻrinda qoladi. U boshqa hech bir roʻyxatda yoʻq, shuning uchun bir marta ball oladi, bitta birinchi oʻrin esa ikkita oʻrtaroq oʻrinning taxminan yarmiga teng: nol butun oʻn mingdan bir yuz oltmish toʻrtga qarshi nol butun oʻn mingdan uch yuz yigirma.**
   *Article two fifty-eight was ranked first by list A and finishes last. It appears in no other list, so it scores once, and one first place is worth about half of two middling places: zero point zero one six four against zero point zero three two zero.*
   ▸ the ranking bars sorted; 258 at the bottom; the half ratio marked
94. **Toʻrt yuz oʻn beshinchi modda ey roʻyxatida hech qachon birinchi boʻlmagan, lekin u gʻolib chiqadi. Tartib boʻyicha kelisha olmagan ikki qidirib topuvchi uning mos ekanida baribir kelishadi, birlashtirish esa aynan shu kelishuvni ragʻbatlantiradi.**
   *Article four fifteen was never first in list A, and it wins. Two retrievers that disagree about the order still agree that it is relevant, and that agreement is what fusion rewards.*
   ▸ 415 on top, green, with its two ranks 3 and 1 marked
95. **Keling, toʻxtab oʻylab koʻraylik: agar modda ikkala roʻyxatda ham birinchi oʻrinda boʻlsa, u qancha ball olardi?**
   *Let's stop and think: what score would an article get if it ranked first in both lists?*
   ▸ pause card
96. **Oltmish birdan ikki, yaʼni nol butun oʻn mingdan uch yuz yigirma sakkiz. Bu toʻrt yuz oʻn beshinchi moddaning nol butun oʻn mingdan uch yuz yigirma uch ballidan yuqori, lekin unchalik koʻp emas. Bu birlashtirish nomzodlarni qanchalik yumshoq ajratishini koʻrsatadi.**
   *Two over sixty-one: zero point zero three two eight. That is above Article four fifteen's zero point zero three two three, but not by much, which shows how gently fusion separates the candidates.*
   ▸ a new bar 0.0328 above the 415 bar, the gap small

### 16-boʻlim · Section 16 — HyDE: savol oʻrniga javob bilan qidirish · HyDE: searching with an answer instead of a question
97. **Soʻrovlar va hujjatlar turli uslubda yoziladi. Talaba «oʻn yetti yoshli xodim necha soat ishlashi mumkin?» deb soʻraydi. Qonun matnida esa «oʻn oltidan oʻn sakkiz yoshgacha boʻlgan xodimlar uchun qisqartirilgan ish vaqti belgilanadi» deyilgan. Bu ikki matnda umumiy soʻzlar deyarli yoʻq.**
   *Queries and documents are written in different registers. A student asks how many hours may a seventeen-year-old work. The statute says reduced working time is established for employees aged sixteen to eighteen. The two share almost no words.*
   ▸ the question slip and the statute sentence side by side with almost no matching words marked
98. **Gao va uning hamkasblari ikki ming yigirma ikkinchi yilda taklif qilgan HyDE bu farqni soʻrov tomonidan yopadi. Modeldan faraziy javob yozishni soʻraymiz va savol oʻrniga oʻsha matn bilan qidirib topamiz. Toʻqib chiqarilgan javob, undagi faktlar notoʻgʻri boʻlsa ham, korpus uslubida yozilgan boʻladi.**
   *HyDE, from Gao and colleagues in twenty twenty-two, closes the gap from the query side. We ask a model to write a hypothetical answer, and we retrieve using that text instead of the question. The invented answer is in the register of the corpus even when its facts are wrong.*
   ▸ question -> model box -> a hypothetical answer in statute style -> the retriever
99. **Kutilmagan tomoni shundaki, faraziy hujjat toʻgʻri boʻlishi shart emas. U foydalanuvchiga hech qachon koʻrsatilmaydi va unga hech qachon havola qilinmaydi. U faqat yaxshiroq shakllangan soʻrov. Gao va uning hamkasblari esa bu usul moslik boʻyicha hech qanday belgilanganlarsiz ishlashini koʻrsatadilar.**
   *The counter-intuitive part is that the hypothetical document does not need to be correct. It is never shown to the user and never cited. It is only a better-shaped query, and Gao and colleagues show that this works with no relevance labels at all.*
   ▸ the hypothetical answer with 'never shown, never cited' tags; no relevance labels crossed
100. **Sinf agentimiz uchun oʻn sakkiz yoshgacha boʻlganlar haqidagi savolga faraziy javobni va u hosil qiladigan tartiblangan roʻyxatni yozib olishimiz kerak boʻladi. Bunday yurish hali mavjud emas.**
   *For the class agent we would record the hypothetical answer for the under-eighteen question and the ranking it produces. That run does not exist yet.*
   ▸ an empty dashed frame: hypothetical answer, ranking; REC R5 note
101. **Bu usul qachon zarar keltiradi? Agar model toʻqib chiqargan javob ishonch bilan mavzudan chetga chiqsa, u qidirib topishni ham oʻzi bilan birga olib ketadi. Shuning uchun HyDE bergan tartiblangan roʻyxatni asl soʻrovning roʻyxati bilan oʻrinlarning teskari qiymatlari boʻyicha birlashtiramiz. Bu foydani saqlab qoladi va zararni cheklaydi.**
   *When does it hurt? If the model's invention is confidently off-topic, it drags the retrieval with it. So we fuse the HyDE ranking with the ranking of the original query, by reciprocal rank fusion. That keeps the upside and caps the downside.*
   ▸ two ranked lists -> RRF -> one list; the off-topic list contributing one low place

### 17-boʻlim · Section 17 — Koʻp qadamli qidirib topish: oʻzaro havola boʻylab · Multi-hop retrieval: following a cross-reference
102. **Baʼzi savollarga, korpusni qanchalik yaxshi boʻlaklasak ham, hech bir yakka boʻlak javob bera olmaydi. Oʻn sakkiz yoshgacha boʻlganlar haqidagi savol shunday savolga yaqin: bir yuz sakson uchinchi modda qisqartirilgan ish vaqti mavjudligini belgilaydi, toʻrt yuz oʻn beshinchi modda esa necha soat ekanini aytadi.**
   *Some questions cannot be answered by any single chunk, however well we cut the corpus. The under-eighteen question is close to one: Article one eighty-three establishes that reduced hours exist, and Article four fifteen says how many.*
   ▸ two article cards linked: 183 'that', 415 'how many'
103. **Koʻp qadamli qidirib topish birinchi oʻtish qaytargan natijadan foydalanib, qidirib topishni yana bir marta bajaradi. Bu birinchi maʼruzadagi agent sikli boʻlib, unda vosita sifatida qidiruv ishlatiladi. Birinchi qadam bir yuz sakson uchinchi moddani topadi, va «bu modda toifani aytadi, lekin sonni aytmaydi» degan fikr ikkinchi qadamni boshlab beradi.**
   *Multi-hop retrieval runs retrieval again using what the first pass returned. It is the agent loop of the first lecture, with search as the tool. Hop one finds Article one eighty-three, and the thought, this names a category but no number, drives hop two.*
   ▸ the loop diagram: search -> Art. 183 -> thought -> search -> Art. 415
104. **Bogʻlanish matnning oʻzida bor. Bir yuz sakson uchinchi modda beshta moddaga raqami bilan havola qiladi, ularning birinchisi — toʻrt yuz oʻn beshinchi modda. Yozib olingan yurishimizda qidiruv toʻrt yuz oʻn beshinchi moddani toʻgʻridan-toʻgʻri qaytardi, shuning uchun agent havola boʻylab borishiga hojat qolmadi. Ikkinchi qadami shu havolaga tayanadigan yurish hali yozib olinmagan.**
   *The link is in the text. Article one eighty-three cites five articles by number, four fifteen first among them. In our recorded run the search listed four fifteen directly, so the agent never had to follow the link. A run where the second hop is driven by the reference is yet to be recorded.*
   ▸ Art. 183 with its five references lit: 415, 427, 477, 184, 397; REC R6 note
105. **Shuning uchun bu yerda agent pipelineʼdan ustun keladi. Qatʼiy pipeline faqat bir marta qidirib topadi, va bir yuz sakson uchinchi moddadan bir marta oʻtishda pipelineʼga ikkinchi qidiruv kerakligini hech narsa bildirmaydi.**
   *This is why an agent beats a pipeline here. A fixed pipeline retrieves once, and nothing in one pass over Article one eighty-three tells a pipeline that a second search is needed.*
   ▸ a one-pass pipeline stopping at 183; the loop continuing
106. **Bundan tashqari, bu yerda tekinga keladigan haqiqiy javob, yaʼni etalon ham bor. Agar ey moddasi bi moddasiga havola qilsa, bu bizga ikki qadamli soʻrovni beradi, va uning etalon javoblar toʻplami belgilovchisiz ham maʼlum boʻladi. Kurs loyihasining korpusida oʻzaro havolalar uchun alohida maydon bor. Bizning korpusimizda bunday maydon yoʻq, lekin havolalar matnning oʻzida bor: besh yuz sakson bitta moddadan bir yuz oʻn sakkiztasi boshqa moddaga raqami bilan havola qiladi, jami ikki yuz oʻn olti havola.**
   *And there is free ground truth. If article A cites article B, that gives a two-hop query whose gold answer set is known without an annotator. The course project's corpus ships a cross-references field. Ours does not, but the text carries the references: one hundred eighteen of the five hundred eighty-one articles cite another article by number, two hundred sixteen references in all.*
   ▸ a counter: 118 of 581 articles; 216 arrows; a pair A -> B becoming a query with its gold set
107. **Shuning uchun koʻp qadamli baholashni shu maydon asosida quramiz va uni bir qadamli baholashdan alohida saqlaymiz.**
   *So we build the multi-hop evaluation from that field, and we keep it apart from the single-hop one.*
   ▸ two evaluation sets: single-hop, multi-hop

### 18-boʻlim · Section 18 — Self-RAG va Fusion-in-Decoder · Self-RAG and Fusion-in-Decoder
108. **Shu paytgacha koʻrgan hamma usulimiz har bir soʻrov uchun doim bir marta qidirib topadi. Buning ikkala qismi ham notoʻgʻri. Baʼzi soʻrovlarga bir necha marta qidirish kerak, baʼzilariga esa umuman kerak emas: «hozir aytganlaringni xulosa qilib ber» degan soʻrov uchun qidirib topish faqat shovqin qoʻshadi.**
   *Everything so far retrieves once per query, always. Both halves of that are wrong. Some queries need several passes, and some need none: retrieving for summarise what you just told me only adds noise.*
   ▸ three query slips: needs several passes, needs one, needs none
109. **Asai va uning hamkasblari ikki ming yigirma uchinchi yilda taklif qilgan Self-RAG modelni matn bilan birga mulohaza tokenlarini ham chiqarishga oʻrgatadi. Bu tokenlar kengaytirilgan lugʻatdan olinadi. Qidiruv tokeni esa umuman qidirish kerakmi yoki yoʻqmi, shuni ehtiyoj tugʻilganda hal qiladi.**
   *Self-RAG, from Asai and colleagues in twenty twenty-three, trains the model to emit reflection tokens alongside its text, drawn from an expanded vocabulary. A retrieve token decides on demand whether to search at all.*
   ▸ a text stream with a [Retrieve] token inserted; yes or no
110. **Yana uchta token qaytgan natijani va u asosida yozilgan matnni baholaydi: parcha mosmi, model chiqishi parcha bilan qoʻllab-quvvatlanadimi, va javob foydalimi.**
   *Three further tokens critique what came back and what was written with it: whether the passage is relevant, whether the output is supported by it, and whether the answer is useful.*
   ▸ three tokens: relevant, supported, useful, attached to the passage and the output
111. **Bu nega huquqiy agentga kerak? «Topilgan parcha bilan qoʻllab-quvvatlanadi» degan xossa aynan oʻtgan maʼruzadagi tekshiruvchi tekshiradigan va sakkizinchi maʼruzada baholanadigan xossadir. Self-RAG modelni bu mulohazani izda ochiq bildirishga majbur qiladi, u yerda esa uni baholash muhiti oʻqiy oladi.**
   *Why does this belong in a legal agent? Supported by the retrieved passage is exactly the property the verifier of the last lecture checks, and Lecture eight grades. Self-RAG makes the model state that judgement in the trace, where a harness can read it.*
   ▸ the trace with a 'supported' token; the verifier box reading it
112. **Endi ikkinchi cheklovga oʻtamiz. Key ta boʻlakni bitta promptga qoʻysak, eʼtibor umumiy uzunlikka kvadratik bogʻliq boʻlgan xarajat talab qiladi, va bu key ni bir nechtagina bilan cheklaydi.**
   *Now the other limit. Pasting k chunks into one prompt costs attention quadratic in the total length, and that caps k at a handful.*
   ▸ the prompt strip growing; the quadratic curve; the cap
113. **Izakar va Grav ikki ming yigirma birinchi yilda taklif qilgan Fusion-in-Decoder har bir topilgan parchani alohida, har birini savol bilan juftlab kodlaydi. Soʻng enkoder chiqishlarini ketma-ket ulaydi va dekoderga ularning barchasiga bir vaqtda eʼtibor qaratish imkonini beradi. Natijada kodlash parchalar soniga chiziqli bogʻliq boʻladi va toʻliq parallel bajariladi.**
   *Fusion-in-Decoder, from Izacard and Grave in twenty twenty-one, encodes each retrieved passage separately, each paired with the question. Then it concatenates the encoder outputs and lets the decoder attend across all of them at once. Encoding becomes linear in the number of passages and fully parallel.*
   ▸ n encoders side by side feeding one decoder
114. **Ular Natural Questions toʻplamida bir yuzta parcha bilan Fusion-in-Decoder ellik bir butun oʻndan toʻrt foiz aniq moslikka erishganini, Lyuis va uning hamkasblarining RAG-Sequence modeli esa qirq toʻrt butun oʻndan besh foizga erishganini xabar qiladilar.**
   *They report Fusion-in-Decoder at one hundred passages reaching fifty-one point four percent exact match on Natural Questions, against forty-four point five percent for the RAG-Sequence model of Lewis and colleagues.*
   ▸ two bars 51.4 and 47.5; the figures are the slide's; caption: figures as the slide states them
115. **Bu modul uchun bitta eslatma bor: bu usulga biz oʻzgartira oladigan enkoder-dekoder kerak, shuning uchun tashqi xizmat sifatida ishlaydigan chat modelida undan foydalanib boʻlmaydi. Biz uni koʻproq parcha qoʻyish past toʻliqlikka yagona javob emasligini koʻrsatadigan usul sifatida bilib qoʻyamiz.**
   *The caveat for this module is that it needs an encoder-decoder we can modify, so it is unavailable behind a hosted chat API. We know it as the reason pasting more passages is not the only answer to low recall.*
   ▸ a hosted-API box with a lock; the encoder-decoder behind it
116. **Keling, toʻxtab oʻylab koʻraylik: soʻrov qonun matnidagidan boshqa soʻzlarni ishlatadi; javob ikkita moddaga boʻlinib ketgan; foydalanuvchi esa agentdan oxirgi javobini xulosa qilib berishni soʻraydi. Ularning har birini qaysi usul tuzatadi?**
   *Let's stop and think: a query uses different words from the statute; an answer is split across two articles; and the user asks the agent to summarise its last answer. Which technique repairs each?*
   ▸ pause card
117. **Boshqacha soʻzlarni HyDE tuzatadi. Ikki moddaga boʻlingan javobni koʻp qadamli qidirib topish tuzatadi. Xulosa soʻrovini esa Self-RAG tuzatadi: u hech narsani qidirmaslikni oʻrganadi.**
   *The different words are repaired by HyDE. The answer split across two articles is repaired by multi-hop retrieval. And the summary request is repaired by Self-RAG, which learns to retrieve nothing.*
   ▸ three arrows from the failures to the three techniques

### 19-boʻlim · Section 19 — Nega bu muhim: ball — k dagi toʻliqlik · Why this matters: recall at k is the score
118. **Ikkinchi bosqichda key dagi toʻliqlik birinchi bosqichdagi tayanch natijaga nisbatan koʻrsatiladi. Bu maʼruzadagi har bir usul ballning boshqa-boshqa tarkibiy qismini oʻzgartiradi, ularni bir-biri bilan adashtirish esa butun bir bosqichni behuda ketkazadi.**
   *Sprint two reports recall at k against the sprint one baseline. Each technique in this lecture moves a different term, and confusing them wastes a sprint.*
   ▸ the sprint timeline with sprint 2; five technique chips on the right
119. **Boʻlaklarga ajratish shiftni koʻtaradi: u umuman nimani qidirib topish mumkinligini oʻzgartiradi. Birlashtirish va HyDE birinchi pogʻonadagi toʻliqlikni oshiradi: ellikta nomzod ichida etalon moddalar koʻproq boʻladi. Qayta saralash natijalar aniqligini oshiradi: u etalon moddani qoʻsha olmaydi, faqat allaqachon roʻyxatda turganini yuqoriga koʻtaradi.**
   *Chunking raises the ceiling: it changes what can be retrieved at all. Fusion and HyDE raise first-stage recall: more gold articles inside the fifty. Reranking raises precision: it cannot add a gold article, only promote one that is already there.*
   ▸ three terms of the score: ceiling, first-stage recall, precision, each with its technique chips
120. **Koʻp qadamli qidirib topish esa qaysi savolga umuman javob berish mumkin deb hisoblanishini oʻzgartiradi, va unga oʻzaro havolalardan qurilgan alohida baholash toʻplami kerak.**
   *Multi-hop changes what counts as answerable at all, and it needs its own evaluation set, built from the cross-references.*
   ▸ the multi-hop evaluation set chip attached to the table
121. **Bularning barchasini hikoya sifatida emas, ablyatsiya sifatida, yaʼni komponentlarni birma-bir oʻzgartirib solishtirish sifatida koʻrsatamiz: har bir konfiguratsiya uchun bitta qator, unda beshta boʻyicha toʻliqlik va ellikta boʻyicha toʻliqlik yonma-yon turadi. Shu ikki ustun orasidagi farq qidirib topuvchi ustida ishlash kerakmi yoki qayta saralovchi ustidami, shuni koʻrsatadi.**
   *We report all of this as an ablation, not as a story: one row per configuration, with recall at five and recall at fifty side by side. The gap between those two columns tells us whether to work on the retriever or on the reranker.*
   ▸ an empty ablation table: configurations as rows, recall@5 and recall@50 columns, a gap arrow; dashed frame; REC R1 note
122. **Kurs loyihasida bu ikkinchi bosqich. Sinf agentimiz bu maʼruzada boʻlaklarga ajratishni, keyingisida birinchi pogʻonani, undan keyingisida esa indeksni oladi.**
   *In the course project this is the second sprint. The class agent gets chunking in this lecture, the first stage in the next, and the index after that.*
   ▸ the class agent table of steps: Lectures 5 to 7 lit in turn: chunking, BM25 and embeddings, an index
123. **Mana shu bilan beshinchi maʼruzamizni tugatamiz. Nolinchi qismda koʻrdikki, qidirib topish eslab qolishni oʻqish bilan almashtiradi: qidirib topish, boyitish, generatsiya. Shiftni boʻlaklarga ajratish belgilaydi, chunki ikkiga boʻlingan qoidani hech qanday tartiblash topa olmaydi, huquqiy matn esa ota va bola boʻlaklar tuzilmasini bizga tekinga beradi. Prompt identifikatorni olib borishi, boʻlaklarni oʻylab belgilangan tartibda joylashtirishi va oynaga sigʻishi shart.**
   *With this we finish our fifth lecture. In part zero we saw that retrieval replaces remembering with reading: retrieve, augment, generate. Chunking sets the ceiling, because a clause cut in half cannot be found by any ranking, and legal text hands us the parent and child structure for free. The prompt must carry the identifier, put the chunks in a deliberate order, and fit the window.*
   ▸ recap rows: four stages; the cut Article 415; hierarchical; prompt
124. **Birinchi qismda ikki xil vazifali ikki pogʻonani koʻrdik: toʻliqlik birinchi pogʻonaning zimmasida va uni keyin tuzatib boʻlmaydi, natijalar aniqligi esa kross-enkoderning zimmasida, chunki u faqat ellikta nomzodni koʻradi. Oʻrinlarning teskari qiymatlari boʻyicha birlashtirish ballarni kalibrlamasdan tartiblangan roʻyxatlarni birlashtiradi. HyDE soʻzlarning mos kelmasligini tuzatadi, koʻp qadamli qidirib topish moddalarga boʻlinib ketgan javobni tuzatadi, Self-RAG esa qidirish kerak boʻlmaganda qidirishimizni tuzatadi.**
   *In part one we saw two stages with two jobs: the first stage owns recall and cannot be corrected later, and the cross-encoder owns precision because it sees only fifty candidates. Reciprocal rank fusion merges rankings without calibrating scores. HyDE repairs a vocabulary mismatch, multi-hop repairs an answer split across articles, and Self-RAG repairs retrieving when we should not have.*
   ▸ recap rows: the funnel; RRF; HyDE, multi-hop, Self-RAG
125. **Bu maʼruza uchun oʻqiladigan ishlar: Lyuis va uning hamkasblarining qidirib topishga asoslangan generatsiya haqidagi ishi, Izakar va Gravning Fusion-in-Decoder haqidagi ishi, Gao va uning hamkasblarining HyDE haqidagi ishi hamda Asai va uning hamkasblarining Self-RAG haqidagi ishi. Keyingi maʼruzada birinchi pogʻona aslida nima ekanini koʻrib chiqamiz: bi-enkoderlar va kontrastiv oʻqitish bilan tanishamiz, hamda nega BM25 ortda qoldirishga arziydigan tayanch natija ekanini koʻramiz. Koʻrishguncha!**
   *The reading for this lecture is Lewis and colleagues on retrieval-augmented generation, Izacard and Grave on Fusion-in-Decoder, Gao and colleagues on HyDE, and Asai and colleagues on Self-RAG. In the next lecture we look at what the first stage actually is: bi-encoders, contrastive training, and why BM25 is a baseline worth beating. See you!*
   ▸ closing card "Lecture 6" and the reading list
