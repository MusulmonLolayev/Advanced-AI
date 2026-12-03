# Module 7, Lecture 4 — Multi-agent orchestration: orchestrator and subagents, frameworks and failure recovery — video narration (stage 2, Uzbek draft)

**Stage 2: the Uzbek narration, the scenes, the tested numbers and the labels.** Two laws, by language (the instructor,
2026-10-17): the **English video runs on UK law** and its text is `m7_lecture04_en.md` (same lines and ids, the six lines that
quote the corpus or a run differ: 5, 8, 17–20); this bilingual file is the **Uzbek video on the Labor Code**, and the italic
English line under each Uzbek item is only a gloss of it, on the Labor Code. The Uzbek (the bold line of every numbered item and every section title) is a draft written 2026-11-13 by Opus with the `uzbek-narration` skill and a reviewer pass, on the shared Lectures 4–8 glossary; terms still awaiting the instructor's decision use the proposed form. No line is approved: the instructor approves every line before the final video (draft builds carry QORALAMA). The file is bilingual and `lecture_kit.parse` needs at least one character between the asterisks, so an empty bold line (`3. ****`, the studio's "not drafted" mark) would drop out of the scene's line table. Part titles and cards are labels (`narration/labels.yaml`).

**One video for the lecture**, in two parts like the slides: Part 0 (Orchestrator and subagents) = sections 1–10, Part 1
(Frameworks and failure recovery) = sections 11–18. A lecture opening, then eighteen sections, each with a short section card,
then the closing (lines 99–101, in section 18's key range, as in Lectures 2 and 3). Each section: problem first → concept as the
answer → the real agent → a hands-on pause where the slide asks a question → the question the next section answers. Built from
`agents/lectures/lecture04_orchestration.tex` (Part 0) and `lecture04_frameworks_recovery.tex` (Part 1), in their order; the
slides' learning-goals, summary and reading frames are folded into the opening, the section openings and the closing. Lines 0–1
open from Lecture 3's closing promise ("in the next lecture one agent is not enough: task decomposition, the orchestrator and
subagent pattern, and what happens to memory when several agents share it"); line 32 answers the last part of that promise.

**The agent on screen is our class agent** (`agents/class_agent/`): on the Labor Code (581 articles) in the Uzbek video, on the two
UK laws (`--law uk`, 118 provisions, `traces/uk/`) in the English one, as in Lecture 1. Its
Lecture 4 step (a verifier subagent; `agents/class_agent/README.md`, row 4) is **not built yet**: there is no
`sessions/lecture04.md` and no recorded run with a retriever, a drafter or a verifier as separate agents. What is real on screen:
the corpus, and the recorded single-agent run of the slide's worked-example question. Labor Code: Article 182 and its text,
`traces/q1_week.json` (three steps; its first search returned five candidate articles, 182 first; cited [Art. 182]). UK:
`traces/uk/q1_week.json` (five steps, one of them an empty reply; the first search returned five candidates, WTR 4 first; cited
[WTR 4] and [WTR 5A]; WTR 4(1): "an average of 48 hours for each seven days"). Everything about the
split (the retriever's own loop, the drafter's sentence, the verifier's verdict, the verifier with search, a retry) is drawn from
the slides' own example and carries the grey "recording needed" note or the dashed "illustrative shape" frame
(`rec_needed`, `hypothetical`, as in Lectures 2 and 3).

**Recordings needed** (nothing here is invented; each is a new run to record with `agent.py --record` once the verifier step
exists, then assert in `test_class_agent.py`):
- R1, section 4 (line 18): the retriever as its own agent: its loop (search, nothing useful, narrow the query, search again) and
  the handoff of one article and one sentence. Only the single-agent `q1_week` exists (search, fetch 182, answer; five candidates in
  its first observation).
- R2, section 4 (line 19): the drafter given only the sentence, and its draft with the citation. The slide's draft sentence is
  shown as the slide's text in the dashed frame.
- R3, sections 4, 10, 18 (lines 20, 54, 59, 98): the verifier as its own agent: the draft and Article 182's text in, "supported" out;
  and a wrong citation it rejects. The slide's 0.80 / 0.90 / 0.80 rates are assumptions; measuring the real catch rate belongs to
  Sprint 4's harness (Lecture 8). The verifier subagent is the project's third sprint.
- R4, section 7 (line 37): the token billing of an orchestrated run, per agent. The 47,400 and 33,000 tokens are the slide's
  model (twelve steps against three subagents of four steps and an orchestrator of four turns); no measured count exists.
- R5, section 15 (line 80): the verifier with and without a search tool, given a claim its article does not support: does it go
  and find another article? The slide asserts it; no run shows it.
- R6, section 17 (line 88): a class-agent run with a rejected draft, up to two retries and then an abstention.

**Voice:** "we", never "you"; only the pause card says *Pause the video*. Names kept as written: AutoGen, LangGraph, CrewAI, ALFWorld,
Wu et al., Park et al., Dylan et al.

**Numbers and their sources** (spoken numbers only; the screen shows digits; every row is asserted in
`video/m7/test_l04.py`, computed in `video/m7/capture_l04.py` → `video/m7/raw/l04_numbers.json`):

| What is said | Line | Source |
|---|---|---|
| 12 steps; 1,200-token fixed part, 500-token step | 37 | slide "What Does a Subagent Cost?"; Lecture 1's `l01_numbers.json` (`S`, `A`) |
| subagent summary step 800 tokens | 37 | the slide ("larger, 800"); `test_the_slide_inputs` |
| single agent 12 × 1,200 = 14,400; 500 × 66 = 33,000; 47,400 | 38 | `test_the_single_agent_bill` (sum over turns; the slide's 47,400) |
| subagent 7,800; three 23,400; orchestrator (4 turns, step 800) 9,600; total 33,000 | 39 | `test_the_split_bill` (the slide gives only the total 33,000; the split into four subagent bills and one orchestrator bill of four turns is the one reading that reproduces it, `test_the_split_is_the_only_reading`) |
| 30 % fewer tokens | 40 | `test_thirty_percent` (1 − 33,000 / 47,400 = 30.4 %; slide: 30 %) |
| cache prices: 15 cents and 0.3 cent per million; 50 times | 42 | Lecture 1's `l01_numbers.json`; `test_prices` |
| single agent 6,700 at the full rate, 40,700 cache hits | 44 | `test_the_cache_split` (token by token); the slide's table |
| subagent 2,700, three 8,100; orchestrator 3,600; 11,700 full, 21,300 hits | 45 | same; the slide's table |
| about 0.11 and 0.18 of a cent; 1.6 times; $0.56 against $0.91 over 500 queries | 47 | `test_costs` (0.00113 and 0.00182 dollars; the slide's table); the 500 queries are the slide's |
| 12 + 4 = 16 steps; 0.95¹² = 0.54, 0.95¹⁶ = 0.44 | 50 | `test_reliability` (the slide's 0.54 and 0.44) |
| ALFWorld 0.769 against 0.754, p = 0.80, 1.8 times the calls; Dylan et al., 2026 | 52 | the slide's own text (`test_the_paper_numbers_are_the_slides`); cited, not recomputed |
| 0.80 + 0.20 × 0.90 × 0.80 = 0.94 | 54 | `test_the_verifier_gain` |
| pause: a verifier that catches 70 % gives 0.912, about 0.91 | 56–57 | `test_the_weaker_verifier` (not on the slide; derived from its formula) |
| three questions before adding an agent | 58 | the slide (`test_the_slide_inputs`) |
| retry at most twice | 88 | the slide's diagram (`retry, $\le 2$`) |
| 25 agents in the sandbox town; three scores; Park et al., 2023; Wu et al., 2023 | 65, 71 | the slides' text and reference list (bibliographic facts, not computed) |
| about a hundred lines of Python | 60 | the slide's own rounded wording, not measured here |
| Labor Code: Article 182, forty hours; five candidates in the first search, 182 first; three steps | 5, 17–20 | `traces/q1_week.json` (`test_the_recorded_single_run`); `test_class_agent.py`; the corpus (`test_581_articles_and_article_182`) |
| UK: regulation 4, an average of forty-eight hours for each seven days; five candidates, WTR 4 first; five steps; cited WTR 4 and 5A | 5, 17–20 (English file) | `traces/uk/q1_week.json` (`test_the_recorded_uk_run`); the UK corpus (`test_the_uk_corpus`) |
| third sprint (verifier), fourth sprint (deleted-span holdout), Lecture 8 | 59, 90, 97, 98 | the slides and `course-map.md`'s sprint list |

**Slide discrepancies:** none found. Every number on the slides (47,400; 33,000; 30 %; 6,700; 40,700; 11,700; 21,300;
$0.00113; $0.00182; $0.56; $0.91; 1.6×; 0.54; 0.44; 0.94) recomputes. One note: the slide does not say how the 33,000 splits;
the narration gives four subagent-style bills (three subagents of four steps at a step of 500, and the orchestrator of four turns at
a step of 800), the only decomposition that reproduces both 33,000 and the table's 11,700 / 21,300 (pinned in
`test_the_split_is_the_only_reading`).

**Gaps that stay open** (spoken as the slides say them): "give a verifier search and it will use it" has no run behind it (R5);
"about a hundred lines of Python" is the slide's estimate; the Dylan et al. numbers are the slide's citation of a paper this
repository does not contain.

**Terms for the Uzbek pass** (new in this lecture; Lectures 1–3's terms are reused: agent, vosita, harakat, kuzatuv, traektoriya,
kontekst oynasi, token, kesh, modda, Mehnat kodeksi, verifier, bosqich, xulosalash): orchestrator, subagent, delegation,
handoff, retriever, drafter, verifier (the Lecture 3 file's choice), shared state, structured message, message passing, cold
cache, wall clock, framework, durability, conversation / graph / team, chat manager, routing node, memory stream, recency /
importance / relevance, reflection, trust boundary, permission boundary, action space (harakatlar fazosi), retry, fallback,
escalate, abstain, human-in-the-loop checkpoint, irreversible, detector. The Latin names the screen shows (AutoGen, LangGraph,
CrewAI, ALFWorld, p, k, n, S, a) must be said as terms or spelled as spoken, not as letter names, in the cloned voice.

Format per line: **UZ** (your voice) · *EN* (English track) · ▸ visual.

---

## Lecture opening
▸ title card "Module 7 · Lecture 4" → "Multi-agent orchestration"
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning toʻrtinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada agentimizga xotira berdik: toʻlib boradigan va shuning uchun boshqarib borilishi kerak boʻlgan kontekst oynasini, hamda undan tashqaridagi uchta omborni koʻrdik. Bu omborlarda xotira sodir boʻlgan narsani qayd etadi, korpus esa haqiqat boʻlgan narsani saqlaydi.**
   *Hello, dear friends, and welcome to the fourth lecture of module seven. In the last lecture we gave our agent memory: a context window that fills up and has to be managed, and three stores outside it, where memory records what happened and the corpus holds what is true.*
1. **Oʻtgan maʼruza bir vaʼda bilan yakunlangan edi: bitta agent yetarli emas. Bugun biz ikkinchi agent qachon oʻziga arzishini soʻraymiz, birinchi maʼruzadagi hisob-kitob esa odatda arzimasligini koʻrsatadi. Maʼruza ikki qismdan iborat: nolinchi qismda ishni orkestrator va yordamchi agentlar orasida taqsimlaymiz, birinchi qismda esa bunday tizimni ishlatadigan freymvorklarni va tizimning biror qismi ishdan chiqqanda nima boʻlishini koʻrib chiqamiz.**
   *The last lecture ended with a promise: one agent is not enough. Today we ask when a second agent is worth having, and the arithmetic of the first lecture will say that it usually is not. The lecture has two parts: in part zero we split the work between an orchestrator and subagents, in part one we look at the frameworks that run such a system and at what happens when a part of it fails.*
   ▸ the Lecture 3 closing card "one agent is not enough" -> one agent box splitting into several -> the two parts as chips: orchestrator and subagents / frameworks and failure recovery

## Part 0 — Orkestrator va yordamchi agentlar
▸ part card "Part 0 · Orchestrator and subagents"

### 1-boʻlim · Section 1 — Nega bizga ikkinchi agent kerak? · Why do we need a second agent?
2. **Hozircha sinf agentimiz bitta sikldan iborat: bitta prompt, bitta iz va bitta kontekst oynasi. U oʻqigan hamma narsa shu oynada qoladi, buning narxi qanchaga tushishini esa oʻtgan maʼruzada koʻrdik.**
   *Our class agent so far is a single loop: one prompt, one trace, one context window. Everything it reads stays in that window, and the last lecture showed what that costs.*
   ▸ one agent box with one growing trace
3. **Vosita qiymat qaytaradi. Yordamchi agent ham qiymat qaytaradi, lekin bu qiymatga yetib borish uchun oʻz siklini yuritadi: u ikki marta qidirishi, birinchi natija notoʻgʻri boʻlganini sezishi va qaytadan urinib koʻrishi mumkin, chaqiruvchi tomon esa bularning hech birini koʻrmaydi.**
   *A tool returns a value. A subagent returns a value and also runs its own loop to get there: it can search twice, notice that the first result was wrong, and try again, and the caller sees none of it.*
   ▸ a tool arrow: question in, value out; a subagent: the same, with a small loop inside the box
4. **Asosiy sabab aqllilikda emas, balki kontekstda. Javob tuzish qadamimizga havolani hosil qilgan qirqta topilgan parcha kerak emas, unga faqat gap va modda identifikatori kerak. Yordamchi agent bu parchalarning qidirib topuvchi ichida paydo boʻlib, oʻsha yerning oʻzida yoʻqolib ketishiga imkon beradi.**
   *The real motive is context, not cleverness. Our drafting step does not need the forty retrieved snippets that produced the citation, only the sentence and the article identifier. A subagent lets those snippets live and die inside the retriever.*
   ▸ forty snippets inside the retriever box; only a sentence and an article id leave it
5. **Aniqroq aytsak, bir yuz sakson ikkinchi moddada qirq soat deyilganmi yoki yoʻqmi, buni tekshirish uchun bitta modda kerak. Ish haftasi eng koʻpi bilan necha soat degan savolga javob berish uchun esa butun qidiruv tarixi kerak. Ikkalasini bitta traektoriyaga majburan joylasak, tekshiruvchi qidirib topuvchi qachonlardir koʻrgan hamma narsani qaytadan oʻqib chiqadi.**
   *Concretely: checking whether Article 182 says forty hours needs one article. Answering what the maximum working week is needs the whole search history. Force both into one trajectory, and the verifier re-reads everything the retriever ever saw.*
   ▸ two needs side by side: one article / the whole search history; one trajectory carrying both
6. **Demak, savol hech qachon koʻproq agent yaxshiroq boʻladimi degan savol emas. Savol shunday: kichik vazifaga oʻzining alohida konteksti kerakmi, va bu ikkinchi traektoriyaga arziydimi?**
   *So the question is never whether more agents would be better. It is this: does the subtask need its own context, and is that worth a second trajectory?*
   ▸ the question as one line, "own context?" lit
7. **Buni tarozida tortib koʻrishdan oldin, keling, qismlarga aniq nom berib olaylik.**
   *Before we weigh it, let's name the pieces precisely.*

### 2-boʻlim · Section 2 — Orkestrator, yordamchi agent va vazifani topshirish · Orchestrator, subagent, delegation
8. **Vazifaning egasi boʻlib, keyingi qismni kim bajarishini hal qiladigan agent orkestrator deb ataladi. Bizning misolimizda bu ish haftasining eng koʻp davomiyligi haqidagi savolni qabul qiladigan agent.**
   *The orchestrator is the agent that owns the task and decides who does the next piece. In our example it is the agent that receives the question about the maximum working week.*
   ▸ definition card 1: orchestrator, with the question slip
9. **Boshqa agent chaqiradigan, oʻz prompti, oʻz harakatlar fazosi va oʻz traektoriyasi boʻlgan agent yordamchi agent deb ataladi. Bizning misolimizda bu qidirib topuvchi boʻlib, uning yagona vositasi qidiruvdir.**
   *A subagent is an agent that another agent invokes, with its own prompt, its own action space and its own trajectory. In our example it is a retriever whose only tool is search.*
   ▸ definition card 2: subagent = prompt + action space + trajectory; the retriever with one tool
10. **Kichik vazifani faqat uning uchun kerak boʻlgan kontekst bilan birga pastga uzatishni vazifani topshirish deymiz. Qidirib topuvchiga qoralama javob emas, savol yuboriladi.**
   *Delegation is handing a subtask down together with only the context needed for it. The retriever is sent the question, not the draft.*
   ▸ definition card 3: an arrow down carrying the question only
11. **Orqaga qaytib keladigan narsani yordamchi agent qaytaradigan natija deymiz, va biz uni kichik hamda turi belgilangan holda saqlaymiz: bu suhbatning toʻliq yozuvi emas, balki modda identifikatori va bitta gap.**
   *The handoff is what comes back, and we keep it small and typed: an article identifier and one sentence, not a transcript.*
   ▸ definition card 4: an arrow up carrying a small typed record, a transcript struck out
12. **Orkestrator nuqtai nazaridan yordamchi agent ham vosita, faqat u qimmat va natijasi oldindan aniq boʻlmagan vosita. Keling, bu andozani chizib koʻraylik.**
   *From the orchestrator's side a subagent is a tool, one that happens to be expensive and non-deterministic. Let's draw the pattern.*

### 3-boʻlim · Section 3 — Orkestrator va yordamchi agent andozasi · The orchestrator and subagent pattern
13. **Eng yuqorida orkestrator turadi, uning ostida esa uchta yordamchi agent: qidirib topuvchi, javob tuzuvchi va tekshiruvchi.**
   *At the top sits the orchestrator, and under it three subagents: a retriever, a drafter and a verifier.*
   ▸ the slide's diagram: orchestrator over retriever, drafter, verifier
14. **Har bir yordamchi agentning pastga tushadigan va yuqoriga qaytadigan oʻz narsasi bor. Qidirib topuvchiga savol yuboramiz, u esa modda va bitta gapni qaytaradi. Javob tuzuvchiga parchalarni yuboramiz, u esa havolalari bilan qoralama javobni qaytaradi. Tekshiruvchiga qoralama javob va moddani yuboramiz, u esa «qoʻllab-quvvatlanadi» yoki «qoʻllab-quvvatlanmaydi» degan javobni qaytaradi.**
   *Each subagent has its own down and up. To the retriever we send a question, and it returns an article and a sentence. To the drafter we send snippets, and it returns a draft with citations. To the verifier we send a draft and an article, and it returns supported or not.*
   ▸ down / up labels under each box, lit in turn
15. **Ularning har biri oʻz qoralamasi, oʻz harakatlar fazosi va boshqalar hech qachon koʻrmaydigan kontekst bilan oʻzining ReAct siklini yuritadi.**
   *Each of them runs its own ReAct loop, with its own scratchpad, its own action space, and a context the others never see.*
   ▸ a small loop drawn inside each box
16. **Bu yerda hech qanday yangi mexanizm yoʻq. Har bir quti birinchi maʼruzadagi siklning xuddi oʻzi, yagona qoʻshimcha shuki, bitta sikl boshqasini ishga tushira oladi. Keling, buni bizga allaqachon tanish boʻlgan savolda sinab koʻraylik.**
   *Nothing here is new machinery. Each box is the loop of the first lecture, and the only addition is that one loop can start another. Let's run it on a question we already know.*

### 4-boʻlim · Section 4 — Misol: qidirib topuvchi, javob tuzuvchi va tekshiruvchi · Worked example: retriever, drafter, verifier
17. **Vazifa birinchi maʼruzadagi savol: normal ish haftasi eng koʻpi bilan necha soat? Sinf agentimiz bu savolga yolgʻiz oʻzi, uch qadamda javob bergan va bir yuz sakson ikkinchi moddaga havola qilgan edi. Endi xuddi shu vazifani qismlarga ajratamiz.**
   *The task is the question from the first lecture: what is the maximum normal working week? Our class agent answered it alone, in three steps, and cited Article 182. Now we split the same task.*
   ▸ the question slip and the recorded single run q1_week: search, fetch 182, answer; the real answer with [Art. 182]
18. **Orkestratorga manbaga tayangan gap kerak, shuning uchun u qidirib topishni yordamchi agentga topshiradi. Qidirib topuvchi oʻz siklini yuritadi: qidiradi, foydali hech narsa topmaydi, soʻrovni toraytiradi va yana qidiradi. Keyin u faqat bir yuz sakson ikkinchi moddani va bitta gapni qaytaradi, qidiruv natijalari esa tashlab yuboriladi. Bitta agent bajargan yozib olingan yurishimizda birinchi qidiruv beshta nomzod moddani qaytargan edi, qidirib topuvchi esa ulardan faqat bittasini qaytarib bergan boʻlardi.**
   *The orchestrator needs a grounded sentence, so it delegates retrieval. The retriever runs its own loop: it searches, gets nothing useful, narrows the query and searches again. Then it returns only Article 182 and one sentence, and its search results are discarded. In our recorded single-agent run the first search returned five candidate articles, and a retriever would hand back just one.*
   ▸ the real first observation of q1_week: five candidate lines, 182 first; four faded; the handoff card with Art. 182 and the sentence; REC R1 note (the retriever's own loop is not recorded)
19. **Endi orkestratorning qoʻlida bitta modda va bitta gap bor, shuning uchun u javob tuzishni yordamchi agentga topshiradi. Javob tuzuvchi faqat gapni koʻradi, boshqa hech narsani koʻrmaydi: na qidiruv tarixini, na rad etilgan nomzodlarni. U «normal ish haftasi qirq soatdan oshishi mumkin emas» degan gapni bir yuz sakson ikkinchi moddaga havola bilan birga qaytaradi.**
   *Now the orchestrator holds one article and one sentence, so it delegates drafting. The drafter sees the sentence and nothing else: no search history and no rejected candidates. It returns the normal working week may not exceed forty hours, with the citation to Article 182.*
   ▸ the drafter box with only the sentence going in; the draft out, in the dashed illustrative frame; REC R2 note
20. **Va nihoyat, orkestrator tekshirishni yordamchi agentga topshiradi. Tekshiruvchi qoralama javobni va bir yuz sakson ikkinchi moddaning matnini koʻradi. U savolni koʻrmaydi, javob tuzuvchining fikrlash jarayonini ham koʻrmaydi. U faqat bitta narsani soʻraydi: bu modda shu gapni qoʻllab-quvvatlaydimi? Va «qoʻllab-quvvatlanadi» degan javobni qaytaradi.**
   *Last, the orchestrator delegates verification. The verifier sees the draft and the text of Article 182. It does not see the question, and it does not see the drafter's reasoning. It asks one thing: does this article support this sentence? It returns supported.*
   ▸ the verifier box with draft + the real text of Article 182 in, "supported" out in the dashed frame; the question and the reasoning crossed out; REC R3 note
21. **Tekshiruvchining hech narsadan bexabar boʻlishi aynan bizga kerak boʻlgan narsa. Uni oʻzi oldindan oʻqib chiqqan fikrlash bilan rozi boʻlishga koʻndirib boʻlmaydi.**
   *The verifier's ignorance is the point. It cannot be talked into agreeing by reasoning it has already read.*
   ▸ the crossed-out reasoning beside the verifier
22. **Keling, toʻxtab oʻylab koʻraylik: uchta agentning har biri nimani koʻradi, va tekshiruvchiga hech qachon koʻrsatilmaydigan yagona narsa nima?**
   *Let's stop and think: what does each of the three agents see, and what is the one thing the verifier is never shown?*
   ▸ pause card
23. **Qidirib topuvchi savolni koʻradi. Javob tuzuvchi bitta gapni koʻradi. Tekshiruvchi esa qoralama javobni va moddani koʻradi, lekin qoralama javobni hosil qilgan fikrlash jarayonini hech qachon koʻrmaydi. Demak, tekshiruvchi kirishida oʻzi baholayotgan argumentning birorta ham qadami boʻlmagan yagona agentdir.**
   *The retriever sees the question. The drafter sees one sentence. The verifier sees the draft and the article, and never the reasoning that produced the draft. So the verifier is the only agent whose input contains no step of the argument it judges.*
   ▸ three input cards side by side: question / sentence / draft + article; the missing reasoning marked
24. **Bu ajratilganlik foydali, lekin u har qanday vazifa uchun ham oʻrinli emas. Keling, nima yaxshi ajralishini va nima ajralmasligini koʻraylik.**
   *That isolation is useful, but it does not hold for every task. Let's see what splits cleanly and what does not.*

### 5-boʻlim · Section 5 — Nima yaxshi ajraladi va nima ajralmaydi · What splits cleanly, and what does not
25. **Yaxshi ajraladigan birinchi narsa — mustaqil kichik vazifalar. Uchta moddani tekshirish kerak boʻlsa, bu bir-birini hech qachon koʻrmaydigan uchta tekshiruvchi chaqiruvi degani, va ketma-ket bajariladigan ish parallel ishga aylanadi.**
   *The first thing that splits well is independent subtasks. Three articles to check means three verifier calls that never see each other, so sequential work becomes parallel.*
   ▸ three verifier boxes side by side, each with its own article, running at once
26. **Ikkinchisi — sizib chiqmasligi kerak boʻlgan kontekst. Daʼvo ortidagi fikrlashni hech qachon koʻrmaydigan tekshiruvchi uni koʻradigan tekshiruvchidan boshqacha tekshiruv bajaradi. Ajratilganlik — aynan foydali xususiyat.**
   *The second is context that must not leak. A verifier that never sees the reasoning behind a claim performs a different check from one that does. The isolation is the feature.*
   ▸ two verifiers: one with the reasoning (shaded), one without (clean)
27. **Yomon ajraladigan birinchi narsa — bir-biriga qattiq bogʻliq qadamlar. Agar bitta yordamchi agent boshqasiga qoʻshimcha savol berishi kerak boʻlsa, biz vazifani qismlarga ajratmagan boʻlamiz: biz bitta suhbatning ichiga protokol qoʻshgan boʻlamiz.**
   *The first thing that splits badly is tightly coupled steps. If one subagent must ask another a follow-up, we have not decomposed the task: we have added a protocol to one conversation.*
   ▸ two boxes with questions going back and forth
28. **Ikkinchisi — toʻliq tarixni talab qiladigan har qanday narsa. Yordamchi agent uchun traektoriyani xulosalasak, bizda allaqachon bor boʻlgan kontekstni siqish uchun pul toʻlaymiz, va bunda tafsilotlar yoʻqoladi. Bu harakatning narxini oʻtgan maʼruzada koʻrgan edik.**
   *The second is anything that needs the full history. Summarising a trajectory for a subagent pays to compress context we already had, and it loses detail. We saw the cost of that move in the last lecture.*
   ▸ a full trace squeezed into a summary, with the loss marked
29. **Demak, tekshirishimiz kerak boʻlgan narsa koʻnikmalar farq qilishi emas, balki kontekst farq qilishidir. Koʻnikmani bitta prompt bilan berish mumkin, pul esa kontekstga sarflanadi.**
   *So the test is not whether the skills differ, but whether the context differs. A skill is a prompt away, and context is what costs money.*
   ▸ two words: skills (cheap) / context (money)
30. **Yordamchi agentlar baribir bir-biriga nimadir uzatishi kerak. Buning ikki yoʻli bor.**
   *Subagents must still pass things to each other. There are two ways to do it.*

### 6-boʻlim · Section 6 — Xabar uzatishning ikki yoʻli · Two ways to pass messages
31. **Birinchisi — umumiy holat: bitta holat obyekti boʻladi, va har bir agent aynan shu obyektni oʻqiydi va unga yozadi. Uni yozish ham, undagi xatolarni topib tuzatish ham oson.**
   *The first is shared state: one state object, and every agent reads and writes the same object. It is easy to write and easy to debug.*
   ▸ the slide's left picture: one state object with three agents A, B, C around it
32. **Lekin u yordamchi agentlarni foydali qilgan ajratilganlikni yoʻq qiladi, chunki endi har bir agent boshqa har bir agent yozgan narsani oʻqiy oladi. Bu, shuningdek, oʻtgan maʼruza ochiq qoldirgan savol: bir nechta agent bitta xotirani birgalikda ishlatganda xotiraga nima boʻladi? Umumiy holatda ularning hammasi hamma narsani koʻradi.**
   *But it destroys the isolation that made subagents worth having, because every agent can now read what every other agent wrote. It is also the question the last lecture left open: what happens to memory when several agents share it. With shared state, all of them see all of it.*
   ▸ the state object with every agent's context leaking into every other's
33. **Ikkinchisi — tuzilgan xabarlar: birinchi agent ikkinchisiga xabar yuboradi, ikkinchisi esa uchinchisiga xabar yuboradi. Har bir agent faqat oʻziga yuborilgan narsani koʻradi.**
   *The second is structured messages: A sends a message to B, and B sends one to C. Each agent sees only what it was sent.*
   ▸ the slide's right picture: A to B to C along arrows labelled message
34. **Bu usul ajratilganlikni saqlaydi, lekin bizni har bir agent aynan nimani bilishiga ruxsat berilganini oldindan aniqlab qoʻyishga majbur qiladi.**
   *This preserves the isolation, but it forces us to define, up front, exactly what each agent is allowed to know.*
   ▸ a message as a typed record with named fields
35. **Bizning tuzilmamizda yordamchi agentlar qaytaradigan natijalar xabarlardan iborat: savol pastga tushadi, modda va gap esa yuqoriga qaytadi. Endi qiyinroq savolga oʻtamiz: bunday ajratish oʻzini oqlaydimi?**
   *In our design the handoffs are messages: a question goes down, and an article and a sentence come back up. Now the harder question: does the split pay?*

### 7-boʻlim · Section 7 — Yordamchi agent qanchaga tushadi? · What does a subagent cost?
36. **Birinchi maʼruzadagi hisobni eslaylik: en ta qadamdan iborat bitta traektoriya uchun narx doimiy qismni en ga koʻpaytirganimizga, qoʻshuv qadam hajmini en ga va en minus birga koʻpaytirib, ikkiga boʻlganimizga teng. Ajratish aynan kvadratik hadga zarba beradi, chunki uchta qisqa traektoriyaning har biri bitta uzun traektoriyaga qaraganda ancha kam narsani qaytadan oʻqiydi.**
   *Recall the bill from the first lecture: one trajectory of n steps is billed n times the fixed part, plus the step size times n times n minus one, over two. Splitting attacks the quadratic term, because three short trajectories each re-read far less than one long one.*
   ▸ the formula, the quadratic term lit
37. **Keling, oʻn ikki qadam qiladigan bitta agentni orkestrator va har biri toʻrt qadamdan iborat uchta yordamchi agent bilan solishtiraylik. Doimiy qism bir ming ikki yuz token, har bir qadam besh yuz token qoʻshadi, yordamchi agentning orkestratorga qaytaradigan xulosasi esa kattaroq, yaʼni sakkiz yuz token.**
   *Let's compare a single agent that takes twelve steps with an orchestrator and three subagents of four steps each. The fixed part is twelve hundred tokens, a step adds five hundred, and a subagent's summary back to the orchestrator is larger, eight hundred.*
   ▸ the two designs side by side with their parameters; the slide's model, not a measured run; REC R4 note
38. **Bitta agent: oʻn ikkini bir ming ikki yuzga koʻpaytirsak, oʻn toʻrt ming toʻrt yuz chiqadi, besh yuzni oltmish oltiga koʻpaytirsak, oʻttiz uch ming chiqadi. Birgalikda bu qirq yetti ming toʻrt yuz kirish tokeni boʻladi.**
   *The single agent: twelve times twelve hundred is fourteen thousand four hundred, and five hundred times sixty-six is thirty-three thousand. Together that is forty-seven thousand four hundred input tokens.*
   ▸ the arithmetic rows, ending on 47,400
39. **Har bir yordamchi agent uchun toʻrtni bir ming ikki yuzga koʻpaytirib, unga besh yuzni oltiga koʻpaytirganimizni qoʻshamiz, va yetti ming sakkiz yuz token chiqadi. Uchtasi birgalikda yigirma uch ming toʻrt yuz token boʻladi. Orkestrator sakkiz yuz tokenlik qadam bilan toʻrt navbat bajaradi, va uning hisobi toʻqqiz ming olti yuz token boʻladi. Jami oʻttiz uch ming token.**
   *Each subagent bills four times twelve hundred plus five hundred times six, which is seventy-eight hundred. Three of them make twenty-three thousand four hundred. The orchestrator takes four turns, with a step of eight hundred, and bills ninety-six hundred. The total is thirty-three thousand.*
   ▸ the arithmetic rows: subagent 7,800; three of them 23,400; orchestrator 9,600; total 33,000
40. **Bu oʻttiz foiz kamroq token degani. Tokenlarning oddiy soni boʻyicha koʻp agentli tuzilma yutadi, va koʻpchilik odatda aynan shu argumentda toʻxtab qoladi.**
   *That is thirty percent fewer tokens. On raw token count the multi-agent design wins, and this is exactly the argument people usually stop at.*
   ▸ two bars, 47,400 and 33,000, the 30 percent gap
41. **Lekin narx token soni bilan bir xil emas. Birinchi maʼruzada aytgan edik ki, traektoriyadagi tokenlarning deyarli hammasi keshdan olinadi, keshdan olingan token esa juda arzon turadi. Demak, haqiqiy savol shuki: qaysi tuzilmada bunday tokenlar koʻproq?**
   *But the bill is not the token count. The first lecture said that almost all of a trajectory's tokens are a cache hit, and a cache hit costs very little. So the real question is which design has more of them.*

### 8-boʻlim · Section 8 — Nega prefiks keshi javobni teskarisiga oʻzgartiradi? · Why prefix caching inverts the answer
42. **Narxlarni eslaylik: millionta keshdagi token nol butun oʻndan uch sent, millionta yangi token esa oʻn besh sent turadi, yaʼni ellik baravar qimmat. Har bir prefiks uchun toʻliq narxni faqat birinchi navbat toʻlaydi.**
   *Recall the prices: a cached token costs three-tenths of a cent per million, a new one fifteen cents, fifty times as much. Only the first turn of a given prefix pays the full price.*
   ▸ the two prices from the data, the ratio 50
43. **Yordamchi agentning oʻz tizim koʻrsatmasi bor, demak, uning oʻz prefiksi ham bor, va uning keshi boʻsh holda boshlanadi. Toʻrtta agent bitta emas, balki toʻrtta boʻsh keshdan boshlanish degani.**
   *A subagent has its own system prompt, so it has its own prefix, and its cache starts cold. Four agents mean four cold starts instead of one.*
   ▸ four prefix blocks, each with a cold start mark, against one
44. **Keling, tokenma-token sanab chiqaylik. Bitta agent birinchi bir ming ikki yuz tokenni toʻliq narxda toʻlaydi, keyin esa oʻn bir navbatning har birida besh yuztadan yangi token toʻlaydi: toʻliq narxda olti ming yetti yuz token, keshdan esa qirq ming yetti yuz token.**
   *Count it token by token. The single agent pays the first twelve hundred tokens at the full rate, and then five hundred new tokens on each of eleven turns: six thousand seven hundred at the full rate, and forty thousand seven hundred as cache hits.*
   ▸ the single agent's bar: full-rate part red, cached part grey; 6,700 and 40,700
45. **Har bir yordamchi agent bir ming ikki yuzga besh yuz tokenlik uchta qadamni qoʻshib toʻlaydi, bu toʻliq narxda ikki ming yetti yuz token. Uchta yordamchi agent sakkiz ming bir yuz token beradi. Orkestrator bir ming ikki yuzga sakkiz yuz tokenlik uchta qadamni qoʻshib, uch ming olti yuz token toʻlaydi. Jami toʻliq narxda oʻn bir ming yetti yuz token, keshdan esa atigi yigirma bir ming uch yuz token.**
   *Each subagent pays twelve hundred plus three steps of five hundred, which is twenty-seven hundred at the full rate. Three subagents make eighty-one hundred. The orchestrator pays twelve hundred plus three steps of eight hundred, thirty-six hundred. The total is eleven thousand seven hundred at the full rate, and only twenty-one thousand three hundred as cache hits.*
   ▸ the split design's bar: 11,700 red, 21,300 grey, with each agent's block
46. **Keling, toʻxtab oʻylab koʻraylik: shu sonlar va shu narxlar bilan qaysi tuzilma arzonroq, va qanchaga arzonroq?**
   *Let's stop and think: with these counts and these prices, which design is cheaper, and by how much?*
   ▸ pause card
47. **Bitta agent taxminan sentning yuzdan oʻn bir ulushiga, ajratilgan tuzilma esa taxminan sentning yuzdan oʻn sakkiz ulushiga tushadi. Bu kamroq token evaziga bir butun oʻndan olti baravar katta narx degani. Besh yuz savollik baholashda esa bu ellik olti sent oʻrniga toʻqson bir sent boʻladi.**
   *The single agent costs about eleven hundredths of a cent, and the split design about eighteen hundredths of a cent. That is one and six-tenths times the bill, for fewer tokens. Across a five-hundred-query evaluation it is fifty-six cents against ninety-one cents.*
   ▸ the cost table: $0.00113 and $0.00182 per trajectory; $0.56 and $0.91 for 500 queries; ratio 1.6
48. **Kesh uzun va aynan bir xil prefikslarga foyda beradi, ishni ajratish esa aynan ularni buzadi. Bu oʻtgan maʼruzadagi saboqning xuddi oʻzi: keshlangan prefiksni buzadigan har qanday narsa bizga qimmatga tushadi.**
   *Caching rewards long identical prefixes, and splitting the work is precisely what destroys them. It is the same lesson as the last lecture: whatever breaks the cached prefix costs us.*
   ▸ the long shared prefix against four short ones

### 9-boʻlim · Section 9 — Agentlar koʻpaysa, qadamlar ham koʻpayadi · More agents means more steps
49. **Birinchi maʼruza bizga ishonchlilik hisobini ham bergan edi: agar qadamlar bir-biriga bogʻliq boʻlmasa, key ta qadamdan iborat traektoriya pi ning key darajasiga teng ehtimollik bilan muvaffaqiyatli boʻladi. Vazifani topshirish qadamlarni olib tashlamaydi. U qadamlarni qoʻshadi, chunki orkestratorning oʻz navbatlari ham qadamdir.**
   *The first lecture also gave us reliability: a trajectory of k steps succeeds with probability p to the power k, if the steps are independent. Delegation does not remove steps. It adds them, because the orchestrator's own turns are steps too.*
   ▸ the formula p^k; the orchestrator's turns as extra blocks
50. **Bizning ajratishimizda yordamchi agentlarning oʻn ikki qadami va orkestratorning toʻrt navbati birgalikda oʻn ikki emas, oʻn olti qadam boʻladi. Pi nol butun yuzdan toʻqson beshga teng boʻlganda, bu bizni nol butun yuzdan ellik toʻrtdan nol butun yuzdan qirq toʻrtga tushiradi.**
   *In our split, twelve subagent steps plus four orchestrator turns make sixteen steps, not twelve. At p equal to zero point nine five, that takes us from zero point five four to zero point four four.*
   ▸ two bars: twelve steps 0.54, sixteen steps 0.44
51. **Demak, hisoblay oladigan ikkala oʻlchovimiz boʻyicha, yaʼni kesh sharoitidagi narx va ishonchlilik boʻyicha, koʻp agentli variant ikkalasida ham yomonroq. Biz aynan shuni oldindan kutishimiz kerak, bu ajablanarli hol emas.**
   *So on the two measures we can compute, the cost under caching and the reliability, the multi-agent version is worse on both. That should be our default expectation, not a surprise.*
   ▸ two rows, both marked worse
52. **Bu faqat mulohaza bilan aytilmagan, oʻlchab ham koʻrilgan. Dilan va uning hamkasblari ikki ming yigirma oltinchi yilda model chaqiruvlari sonini bir xil qilib oldilar, aksariyat tadqiqotlar esa aynan shu solishtirishni tashlab ketadi. ALFWorldʼda evolyutsion usulda topilgan rejalashtiruvchi, ijrochi va tanqidchidan iborat jamoa bitta agentdan yaxshiroq boʻlmadi: jamoada nol butun mingdan yetti yuz oltmish toʻqqiz, bitta agentda esa nol butun mingdan yetti yuz ellik toʻrt, pi-qiymat nol butun oʻndan sakkiz, chaqiruvlar soni esa bir butun oʻndan sakkiz baravar koʻp.**
   *This has also been measured, not only argued. Dylan and colleagues, in twenty twenty-six, held the number of model calls fixed, which is the comparison most papers skip. On ALFWorld an evolved planner, executor and critic team was no better than a single agent: zero point seven six nine against zero point seven five four, with p equal to zero point eight, and one and eight-tenths times the calls.*
   ▸ the paper's two numbers as bars, p value, the call ratio; cited from the slide, not recomputed
53. **Faqat bir holat bundan mustasno: yordamchi agent oddiy qadam qila olmaydigan ishni bajarsa, yaʼni xatoni ushlasa. Tekshiruvchi zanjirdagi yana bir qadam emas. U oldingi qadamni rad eta oladigan qadamdir.**
   *Unless a subagent does something a step cannot: it catches an error. A verifier is not another step in the chain. It is a step that can reject the previous one.*

### 10-boʻlim · Section 10 — Ikkinchi agent qachon oʻziga arziydi? · When is a second agent worth it?
54. **Faraz qilaylik, javob tuzuvchi sakson foiz holatda toʻgʻri, tekshiruvchi yomon qoralama javobni toʻqson foiz holatda ushlaydi, shundan keyingi bitta qayta urinish esa sakson foiz holatda toʻgʻri. Unda muvaffaqiyat ulushi nol butun oʻndan sakkizdan nol butun yuzdan toʻqson toʻrtgacha oshadi: nol butun oʻndan sakkizga nol butun oʻndan ikki, nol butun oʻndan toʻqqiz va nol butun oʻndan sakkizning koʻpaytmasini qoʻshsak, aynan shu son chiqadi.**
   *Suppose the drafter is right eighty percent of the time, and a verifier catches a bad draft ninety percent of the time, after which one retry is right eighty percent of the time. Then the success rate goes from zero point eight to zero point eight plus zero point two times zero point nine times zero point eight, which is zero point nine four.*
   ▸ the formula assembled term by term; the dashed illustrative frame: the rates are the slide's assumptions; REC R3 note
55. **Bu har qanday prompt oʻzgarishi berishi mumkin boʻlgan yutuqdan kattaroq, va agent qoʻshishning yagona tuzilmaviy sababi ham shu: yangi agent «yoʻq» deya oladi.**
   *That is a bigger gain than any prompt change is likely to buy, and it is the one structural reason to add an agent: the new agent can say no.*
   ▸ 0.80 and 0.94 as two bars; "can say no" lit
56. **Keling, toʻxtab oʻylab koʻraylik: faraz qilaylik, tekshiruvchi yomon qoralama javoblarning faqat yetmish foizini ushlaydi. Endi muvaffaqiyat ulushi qancha boʻladi?**
   *Let's stop and think: suppose the verifier catches only seventy percent of bad drafts. What is the success rate now?*
   ▸ pause card
57. **Nol butun oʻndan sakkizga nol butun oʻndan ikki, nol butun oʻndan yetti va nol butun oʻndan sakkizning koʻpaytmasini qoʻshamiz, va nol butun mingdan toʻqqiz yuz oʻn ikki chiqadi, yaʼni taxminan nol butun yuzdan toʻqson bir. Kuchsizroq tekshiruvchi ham yordam beradi, lekin kamroq.**
   *Zero point eight plus zero point two times zero point seven times zero point eight is zero point nine one two, about zero point nine one. A weaker verifier still helps, but less.*
   ▸ the new calculation; 0.91 placed between 0.80 and 0.94
58. **Agent qoʻshishdan oldin oʻzimizga uchta savol beramiz. Bu kichik vazifaga boshqalar koʻrmasligi kerak boʻlgan kontekst kerakmi? U boshqa biror narsa aniqlay oladigan tarzda xato qilishi mumkinmi? Uni parallel ishga tushirish umumiy bajarilish vaqtini haqiqatan ham qisqartiradimi?**
   *Before adding an agent we ask three questions. Does this subtask need context the others must not see? Can it fail in a way that something else could detect? Would running it in parallel actually shorten the wall clock?*
   ▸ three questions as a checklist
59. **Agar uchala savolga ham javob «yoʻq» boʻlsa, biz kattaroq narx va pastroq muvaffaqiyat ulushini sotib olgan boʻlamiz. Uchinchi bosqich aynan shu sababga koʻra aynan bitta yordamchi agentni, yaʼni tekshiruvchini qoʻshadi. Mana shu bilan nolinchi qismni tugatamiz. Birinchi qismda bunday tizim qanday qurilishini va u ishdan chiqqanda nima boʻlishini koʻrib chiqamiz.**
   *If all three answers are no, we have bought a bigger bill and a lower success rate. The third sprint adds exactly one subagent, the verifier, for exactly this reason. That ends part zero. In part one we ask how such a system is built and what happens when it fails.*
   ▸ the sprint timeline, sprint 3 lit, with the verifier box; REC R3 note

## Part 1 — Freymvorklar va xatodan keyin tiklash
▸ part card "Part 1 · Frameworks and failure recovery"

### 11-boʻlim · Section 11 — Bizga freymvork umuman nega kerak? · Why do we need a framework at all?
60. **Nolinchi qismdagi andoza Pythonda taxminan yuz qatorlik kod. Freymvork sotadigan narsa sikl emas. U sikl atrofidagi hamma narsani sotadi: navbatlar orasida holatni saqlash, toʻxtab qolgan yurishni davom ettirish, natijani qismlab, oqim bilan uzatish va keyinchalik nima sodir boʻlganini koʻrish.**
   *The pattern of part zero is about a hundred lines of Python. What a framework sells is not the loop. It is everything around the loop: keeping state between turns, resuming a run that died, streaming partial output, and seeing afterwards what happened.*
   ▸ a short loop in the middle; four things around it
61. **Buning narxi — biz qabul qilishimiz kerak boʻlgan abstraksiya. Har bir freymvorkning bitta markaziy gʻoyasi bor, va biz quradigan hamma narsa shu gʻoya orqali ifodalanishi kerak.**
   *The cost is an abstraction we must accept. Each framework has one central idea, and everything we build has to be expressible in it.*
   ▸ a frame with one noun in it; our system squeezed into the frame
62. **Birinchi loyiha uchun halol maslahat shunday: siklni oʻzimiz yozamiz. Shunda tokenlar qayerga ketganini tushunamiz, nolinchi qism esa tuzilmani aynan shu hal qilishini koʻrsatdi.**
   *The honest advice for a first project is to write the loop ourselves. Then we understand where the tokens went, and part zero showed that this is what decides the design.*
   ▸ our own loop, with the token bars of part zero beside it
63. **Freymvorkka esa bizga chidamlilik, yaʼni nosozlikdan keyin ham saqlanib qoladigan yurish kerak boʻlganda, yoki bir nechta odam bitta tizimni uni toʻliq oʻqib chiqmasdan kengaytirishi kerak boʻlganda murojaat qilamiz.**
   *We reach for a framework when we need durability, a run that survives a crash, or when several people must extend the same system without reading all of it.*
   ▸ a crash mark and a restart; several authors
64. **Xoʻsh, qaysi freymvorklar bor, va ularning har biri bizdan nimani qabul qilishni talab qiladi?**
   *So which frameworks, and what does each one ask us to accept?*

### 12-boʻlim · Section 12 — Uchta freymvork, uchta abstraksiya · Three frameworks, three abstractions
65. **Vu va uning hamkasblari ikki ming yigirma uchinchi yilda yaratgan AutoGen suhbatga asoslangan. Uning agentlari suhbatlasha oladigan agentlardir: ular bir-biriga xabar yuboradi, kim keyin gapirishini esa suhbat boshqaruvchisi hal qiladi. Odamlar va vositalar ham shu suhbatning ishtirokchilari boʻladi, va aynan shu sababli bu yerda sikl ichidagi inson tabiiy koʻrinadi.**
   *AutoGen, by Wu and colleagues in twenty twenty-three, is built on a conversation. Its agents are conversable: they send messages to each other, and a chat manager decides who speaks next. Humans and tools are participants in the same conversation, which is what makes a human in the loop natural here.*
   ▸ AutoGen: speech bubbles between agents, a chat manager, a human as a participant
66. **LangGraph umumiy holat ustidagi grafga asoslangan. Tugunlar — bu funksiyalar yoki model chaqiruvlari, qirralar — oʻtishlar, turi belgilangan holat obyekti esa graf boʻylab oqib oʻtadi va toʻplanib boradi. Orkestrator bu yerda keyingi ijrochi agentni tanlaydigan yoʻnaltiruvchi tugundir.**
   *LangGraph is built on a graph over shared state. Nodes are functions or model calls, edges are transitions, and a typed state object flows through and accumulates. The orchestrator is a routing node that picks the next worker.*
   ▸ LangGraph: nodes and edges, one state object flowing through, a routing node
67. **CrewAI jamoaga asoslangan. Agentlarga rollar va maqsadlar beriladi, vazifalar ularga taqsimlanadi, tartibni esa ketma-ket yoki ierarxik jarayon hal qiladi.**
   *CrewAI is built on a team. Agents are given roles and goals, tasks are assigned to them, and a process, sequential or hierarchical, decides the order.*
   ▸ CrewAI: roles, tasks, a process
68. **Suhbat, graf, jamoa. Biz markaziy tushunchasi muammomiz aslida qanday qismlarga ajralishiga mos keladigan freymvorkni tanlaymiz, chunki abstraksiyaga qarshi kurashish siklni oʻzimiz yozganimizdan qimmatroqqa tushadi.**
   *Conversation, graph, team. We pick the one whose central noun matches how our problem actually decomposes, because fighting the abstraction costs more than writing the loop would have.*
   ▸ the three nouns in a row
69. **Keling, toʻxtab oʻylab koʻraylik: huquqiy agentimiz qidirib topuvchi, javob tuzuvchi va tekshiruvchidan iborat, hamda unda qayta urinish uchun orqaga qaytadigan bitta qirra bor. U uchta tushunchadan qaysi biriga mos keladi?**
   *Let's stop and think: our legal agent is a retriever, a drafter and a verifier, with one edge back for a retry. Which of the three nouns does it match?*
   ▸ pause card
70. **Bu orqaga qaytadigan bitta qirrasi bor qatʼiy ketma-ketlik, bu esa grafning shakli: uchta tugun, turi belgilangan holat va qayta urinish qirrasi. Suhbat esa bizga kerak boʻlmagan navbat bilan gapirishni oʻylab topgan boʻlardi. Biroq birinchi loyiha uchun halol maslahat baribir oʻz kuchida qoladi.**
   *It is a fixed sequence with one edge going back, and that is the shape of a graph: three nodes, a typed state, and a retry edge. A conversation would invent turn-taking we do not need. For a first project, though, the honest advice still stands.*
   ▸ our three steps drawn as nodes with the retry edge, next to the three nouns

### 13-boʻlim · Section 13 — Generativ agentlar: muvofiqlashtirish asosi sifatida xotira · Generative agents: memory as the coordination substrate
71. **Hech qanday orkestratorsiz muvofiqlashtirishning ham yoʻli bor. Park va uning hamkasblari ikki ming yigirma uchinchi yilda sunʼiy shaharchada yigirma beshta agentni ishga tushirdilar, va muvofiqlashtirish oʻz-oʻzidan yuzaga keldi: agentlar nimalarnidir eshitdi, ularni eslab qoldi va shunga koʻra harakat qildi.**
   *There is a way to coordinate without any orchestrator at all. Park and colleagues, in twenty twenty-three, ran twenty-five agents in a sandbox town, and coordination emerged: agents heard things, remembered them, and acted.*
   ▸ a small town of 25 dots with agents talking
72. **Har bir agent kuzatuvlardan iborat xotira oqimini yuritadi va undan uchta ballning birikmasi boʻyicha qidirib topadi: vaqt boʻyicha yaqinlik, yaʼni oxirgi murojaatdan beri eksponensial soʻnish; muhimlik, yaʼni xotira yozilayotganda beriladigan ball; va moslik, yaʼni embedding boʻyicha joriy vaziyatga oʻxshashlik.**
   *Each agent keeps a memory stream of observations, and retrieves from it by three scores combined: recency, which is an exponential decay since the last access, importance, which is assigned when the memory is written, and relevance, which is embedding similarity to the current situation.*
   ▸ a memory stream; three scores combined into one
73. **Mulohaza vaqti-vaqti bilan oxirgi xotiralarni oʻqiydi va yuqoriroq darajadagi xulosalarni oqimga qaytarib yozadi, shunda agent xom kuzatuvlar ustida emas, oʻzi chiqargan xulosalar ustida fikr yuritadi.**
   *Reflection periodically reads recent memories and writes higher-level conclusions back into the stream, so that the agent reasons over what it concluded, not over raw observations.*
   ▸ raw memories feeding a conclusion that returns to the stream
74. **Bu nega aynan shu maʼruzada? Chunki bu nolinchi qismga muqobil yoʻl: ochiq-oydin vazifa topshirish oʻrniga umumiy dunyo va har bir agentning oʻz xotirasi orqali muvofiqlashtirish. Mexanizm esa yangi emas, balki oʻtgan maʼruzadagi xotiraning xuddi oʻzi.**
   *Why does this belong in this lecture? It is the alternative to part zero: coordination through a shared world and per-agent memory, instead of explicit delegation. And the mechanism is the memory of the last lecture, not a new one.*
   ▸ two routes to coordination: delegation / shared world and memory

### 14-boʻlim · Section 14 — Ishonch va ruxsatlar chegaralari · Trust and permission boundaries
75. **Ishonch chegarasi deb shunday chiziqni ataymiz: xabar shu chiziqdan oʻtganda koʻrsatma sifatida emas, berilganlar sifatida koʻriladi. Bizning tizimimizda korpus matni agentga nima qilish buyurilganini hech qachon oʻzgartirmaydi.**
   *A trust boundary is a line across which a message is treated as data and not as an instruction. In our system, corpus text never changes what the agent was told to do.*
   ▸ definition card: a line; corpus text on one side as data
76. **Agent haqiqatan ham foydalana oladigan vositalar toʻplami ruxsatlar chegarasi deb ataladi. Bizning tizimimizda tekshiruvchi bitta moddani oʻqiy oladi va tekshiruv natijasini qaytara oladi. Unda qidiruv yoʻq, va biror narsa yozish imkoniyati ham yoʻq.**
   *A permission boundary is the set of tools an agent may actually reach. In our system the verifier can read one article and return a verdict. It has no search, and no way to write anything.*
   ▸ definition card: the verifier with one tool; search and write crossed out
77. **Birinchi maʼruza xavfsizlik chegarasini chaqiruvni soʻrash bilan uni bajarish orasiga qoʻygan edi. Koʻp agentli tizim bu chegarani koʻpaytiradi: har bir yordamchi agent topilgan matn vosita bilan uchrashadigan yangi joy boʻladi.**
   *The first lecture put the security boundary between requesting a call and executing it. A multi-agent system multiplies that boundary: every subagent is a new place where retrieved text meets a tool.*
   ▸ the Lecture 1 boundary, copied once per subagent
78. **Shuning uchun har bir yordamchi agentga ishini tugatishiga imkon beradigan eng kichik harakatlar fazosini beramiz. Bu shunchaki himoya odati emas. Bu birinchi maʼruzadagi harakatlar fazosi qoidasi: oʻshanda vositalar soni ortgan sari tanlash xatosi ham ortib borgan edi.**
   *So we give each subagent the smallest action space that lets it finish. This is not only defensive habit. It is the action-space rule of the first lecture, where the selection error grew with the number of tools.*
   ▸ a long tool list shrinking to one tool

### 15-boʻlim · Section 15 — Misol: tekshiruvchi qidirmasligi kerak · Worked example: the verifier must not search
79. **Tekshiruvchimiz qoralama gapni va u havola qilgan moddani oladi, va «qoʻllab-quvvatlanadi» yoki «qoʻllab-quvvatlanmaydi» deb javob beradi.**
   *Our verifier receives a draft sentence and the article it cites, and it answers supported or not supported.*
   ▸ the verifier box with a draft and an article in, a verdict out
80. **Unga qidiruv vositasini bersak, u undan foydalanadi. Modda qoʻllab-quvvatlamaydigan daʼvoni tekshirish soʻralganda, qidira oladigan tekshiruvchi uni qoʻllab-quvvatlaydigan moddani izlab ketadi va «qoʻllab-quvvatlanadi» degan javobni qaytaradi. Bu javob rost, lekin boshqa modda haqida.**
   *Give it a search tool and it will use it. Asked to check a claim that the article does not support, a verifier that can search goes looking for an article that does, and returns supported, truthfully, about a different article.*
   ▸ the verifier with search: a loop to the corpus and back with a different article id; the dashed illustrative frame; REC R5 note
81. **Biz istagan tekshiruv shunday edi: bu modda shu gapni qoʻllab-quvvatlaydimi? Olgan tekshiruvimiz esa shunday boʻldi: bu gap korpusning biror joyida rostmi? Ikkalasi ham oʻrinli savol, lekin notoʻgʻri havolani faqat birinchisi aniqlaydi.**
   *The check we wanted was: does this article support this sentence? The check we got was: is this sentence true somewhere in the corpus? Both are reasonable questions, and only the first one detects a wrong citation.*
   ▸ two questions, one marked "detects a wrong citation"
82. **Keling, toʻxtab oʻylab koʻraylik: tizimimizda tekshiruvchi ikki savoldan qaysi biriga javob berishini nima belgilaydi?**
   *Let's stop and think: what, in our system, states which of the two questions the verifier answers?*
   ▸ pause card
83. **Chegaraning oʻzi spetsifikatsiya hisoblanadi. Harakatlar fazosini cheklash orqali biz qaysi savolga javob berilayotganini belgilaymiz, promptdagi soʻzlarning oʻzi esa bosim ostida bardosh bermaydi.**
   *The boundary is the specification. Restricting the action space is how we state which question is being answered, and prompt wording alone will not hold under pressure.*
   ▸ the verifier's action space as the question it answers

### 16-boʻlim · Section 16 — Nega bizga xatodan keyin tiklash kerak? · Why do we need failure recovery?
84. **Birinchi maʼruza ishonchlilik uchun uchta richag bergan edi: kamroq qadam, yaxshiroq qadam va tiklash. Nolinchi qism vazifani topshirish dastlabki ikkitasini yomonlashtirishini koʻrsatdi. Faqat tiklash qoldi, shuning uchun butun tuzilma unga tayanishi kerak.**
   *The first lecture gave three levers on reliability: fewer steps, better steps, and recovery. Part zero showed that delegation makes the first two worse. Recovery is the only one left, so it has to carry the design.*
   ▸ three levers; two marked worse
85. **Tiklash uchun xatoni aniqlovchi kerak. Pi ning key darajasi formulasi muvaffaqiyatsiz qadam jimgina yutib yuboriladi deb faraz qiladi, xatoni seza oladigan tizim esa bu formuladan chiqib ketadi. Tekshiruvchi bizga aynan shuni berdi: nol butun oʻndan sakkizdan nol butun yuzdan toʻqson toʻrtgacha.**
   *Recovery needs a detector. The formula p to the k assumes that a failed step is silently absorbed, and a system that can notice failure escapes the formula. That is what the verifier bought us: zero point eight to zero point nine four.*
   ▸ p^k with the detector box; 0.80 to 0.94
86. **Lekin faqat u koʻra oladigan xatolar uchun. Tekshiruvchi qoʻllab-quvvatlanmagan daʼvoni aniqlaydi. Biroq u qidirib topuvchi toʻgʻri moddani umuman topmaganini aniqlay olmaydi, chunki bu xato bunday qoida umuman yoʻqligidan hech farq qilmaydi.**
   *But only for failures it can see. A verifier detects an unsupported claim. It cannot detect that the retriever never found the right article in the first place, because that failure looks identical to there being no such rule.*
   ▸ two failures: unsupported claim (seen); right article never found (invisible, same as no rule)
87. **Demak, tuzilmaga oid savol qayta urinamizmi yoki yoʻqmi degani emas. Savol shuki: qaysi xatolar koʻrinadi, va ularni kim koʻradi?**
   *So the design question is not whether we retry. It is which failures are observable, and by whom.*

### 17-boʻlim · Section 17 — Qayta urinish, zaxira variant, insonga oshirish va inson · Retry, fallback, escalate, and the human
88. **Mana tiklash yoʻli. Urinish tekshiruvchiga yuboriladi. Agar u qoʻllab-quvvatlansa, uni qabul qilamiz. Aks holda koʻpi bilan ikki marta qayta urinamiz. Urinishlar chegarasi tugaganda esa javob berishdan tiyilamiz yoki masalani insonga oshiramiz.**
   *Here is the recovery path. An attempt goes to the verifier. If it is supported, we accept it. If not, we retry, at most twice. When the budget is spent, we abstain or escalate.*
   ▸ the slide's diagram: attempt, verifier, accept; retry at most 2; abstain or escalate; REC R6 note
89. **Har bir usul boshqa-boshqa xatoni tuzatadi. Qayta urinish tasodifiylikni tuzatadi: boshqacha tanlangan natija muvaffaqiyatli chiqishi mumkin. Zaxira variant yomon komponentni tuzatadi: bu boshqa qidirib topuvchi yoki kuchliroq model boʻlishi mumkin. Insonga oshirish esa ikkalasi ham tuzata olmaydigan holat uchun: bunda halol javob shunday boʻladi — «Buni qoʻllab-quvvatlay olmadim».**
   *Each move fixes a different failure. A retry fixes randomness: a different sample may succeed. A fallback fixes a bad component: a different retriever, or a stronger model. Escalation is for what neither fixes: the honest answer, I could not support this.*
   ▸ the three moves, each with the failure it fixes
90. **Aynan shu halol javobni toʻrtinchi bosqich oʻlchaydi. Biror narsani qoʻllab-quvvatlay olmaganini ayta olmaydigan tizimda umuman tiklash yoʻli yoʻq.**
   *That honest answer is the behaviour the fourth sprint measures. A system that cannot say it could not support something has no recovery path at all.*
   ▸ the abstain box lit; the sprint 4 tag
91. **Inson tasdiqlaydigan nazorat nuqtasi faqat agent oʻzining xato ekanini bila olmaydigan joyda ishni toʻxtatishga arziydi. Tekshiruvchi allaqachon tekshirgan narsani odamdan tasdiqlashni soʻrash hech narsa bermaydi, va bu odamlarni oʻylamasdan tasdiqlab yuborishga oʻrgatadi.**
   *A human checkpoint is worth its interruption only where the agent cannot tell it is wrong. Asking a person to confirm what the verifier already checked buys nothing, and it trains people to click through.*
   ▸ a checkpoint after the verifier struck out, one before an irreversible action
92. **Shuning uchun nazorat nuqtalarini harakat qaytarib boʻlmaydigan joylarga qoʻyamiz. Birinchi maʼruza chaqiruvni soʻrashni uni bajarishdan aynan shuning uchun ajratgan edi ki, oʻsha ikkisining orasida inson tura olsin.**
   *So we put checkpoints where an action is irreversible. The first lecture separated requesting a call from executing it precisely so that a person can sit in that gap.*
   ▸ the request, the gap with a person, the execution
93. **Va masalani xulosa bilan emas, traektoriya bilan birga insonga oshiramiz. «Bu daʼvoni qoʻllab-quvvatlay olmadim» degan gapni koʻrib chiqilgan uchta modda bilan birga bir necha soniyada tekshirib chiqish mumkin. Faqat xulosaning oʻzini esa bunday tekshirib boʻlmaydi. AutoGen yondashuvida inson suhbatning yana bir ishtirokchisi, xolos, va shuning uchun bu andoza u yerda tabiiy ravishda paydo boʻladi.**
   *And we escalate with the trajectory, not with the conclusion. I could not support this claim, together with the three articles that were considered, can be reviewed in seconds. The conclusion alone cannot. In AutoGen's framing a person is simply another participant in the conversation, which is why the pattern comes out naturally there.*
   ▸ an escalation card: the sentence plus three article ids, against the bare conclusion

### 18-boʻlim · Section 18 — Nega bu muhim: oʻzini faqat tekshiruvchi oqlaydi · Why this matters: only the verifier pays for itself
94. **Nolinchi qism biz hisoblay oladigan ikki narsani oʻlchadi, va koʻp agentli tuzilma ikkalasida ham yutqazdi: kesh sharoitida narx bir butun oʻndan olti baravar katta boʻldi, ishonchlilik esa nol butun yuzdan ellik toʻrt oʻrniga nol butun yuzdan qirq toʻrt boʻldi.**
   *Part zero measured the two things we can compute, and the multi-agent design lost both: one and six-tenths times the bill under caching, and zero point four four against zero point five four on reliability.*
   ▸ the two losses as two rows
95. **Shunga qaramay tekshiruvchi yutadi, chunki u hisobning kirish qiymatlarini emas, balki shaklini oʻzgartiradi. Nol butun oʻndan sakkizdan nol butun yuzdan toʻqson toʻrtgacha boʻlgan yutuq xatoni aniqlashdan keladi, pi ning key darajasi esa aniqlashni umuman hisobga olmaydi.**
   *The verifier still wins, because it changes the shape of the calculation and not its inputs. The gain from zero point eight to zero point nine four comes from detection, and p to the k does not model detection at all.*
   ▸ 0.80 to 0.94 beside the formula that has no detection term
96. **Umumiy qoida shunday: faqat natija ishlab chiqaradigan agent — bu yana bitta koʻpaytuvchi. Rad eta oladigan agent esa tenglamadagi boshqacha haddir. Biz ikkinchi turdagi agentni qoʻshamiz.**
   *The general rule: an agent that only produces is another multiplicand. An agent that can reject is a different term in the equation. We add the second kind.*
   ▸ a product of factors versus a term added by a rejecting agent
97. **Shuning uchun ham sakkizinchi maʼruzada faqat javoblarni emas, traektoriyalarni ham baholaymiz, toʻrtinchi bosqichdagi oʻchirilgan modda sinovi esa javob berishdan tiyilishni oʻlchaydi.**
   *This is also why lecture eight grades trajectories, not only answers, and why the deleted-span holdout of the fourth sprint measures abstention.*
   ▸ the Lecture 8 card and the sprint 4 card
98. **Kurs loyihasida uchinchi bosqich aynan bitta yordamchi agentni, yaʼni tekshiruvchini qoʻshadi, va agentga biz koʻrgan uchta usulni beradi: qayta urinish, zaxira variantga oʻtish va masalani traektoriya bilan birga insonga oshirish.**
   *In the course project, the third sprint adds exactly one subagent, the verifier, and it gives the agent the three moves we saw: retry, fall back, and escalate with the trajectory.*
   ▸ the sprint timeline, sprint 3 highlighted; REC R3 note

## Closing
99. **Mana shu bilan toʻrtinchi maʼruzamizni tugatamiz. Nolinchi qismda koʻrdik ki, yordamchi agent — bu oʻz siklini yuritadigan vosita, va uning haqiqiy mahsuloti kontekstning ajratilganligidir. Ajratish token sonini kamaytiradi, lekin narxni oshiradi, chunki har bir yordamchi agent oʻz prefiksi va boʻsh kesh bilan keladi. Vazifani topshirish qadamlarni koʻpaytiradi, shuning uchun ishonchlilik pasayadi. Umumiy holat va tuzilgan xabarlardan birinchisini yozish oson, lekin undan kontekst sizib chiqadi, ikkinchisi esa ajratilganlikni saqlaydi va bizni uni aniq belgilab qoʻyishga majbur qiladi.**
   *With this we finish our fourth lecture. In part zero we saw that a subagent is a tool that runs its own loop, and that its real product is context isolation. Splitting lowers the token count and raises the bill, because every subagent brings its own prefix and a cold cache. Delegation adds steps, so reliability goes down. Between shared state and structured messages, the first is easy and leaks, and the second keeps the isolation and makes us specify it.*
   ▸ recap rows: subagent = isolation; tokens down, bill up; steps up, reliability down; state or messages
100. **Birinchi qismda koʻrdik ki, har bir freymvork bitta abstraksiyani, yaʼni suhbat, graf yoki jamoani majburlaydi, ishonch chegarasi esa agentga nimalardan foydalanishga ruxsat berilganiga qarab chiziladi. Tiklash uchun xatoni aniqlovchi kerak, shuning uchun qoʻshishga arziydigan yagona agent — bu «yoʻq» deya oladigan agent, va loyiha aynan shuning uchun aynan bitta yordamchi agent qoʻshadi.**
   *In part one we saw that each framework imposes one abstraction, a conversation, a graph or a team, and that a trust boundary is drawn by what an agent is allowed to reach. Recovery needs a detector, so the one agent worth adding is the one that can say no, and that is why the project adds exactly one subagent.*
   ▸ recap rows: three nouns; boundary = action space; detector; one subagent
101. **Bu maʼruza uchun oʻqiladigan ishlar: Vu va uning hamkasblarining AutoGen haqidagi ishi, Park va uning hamkasblarining generativ agentlar haqidagi ishi, LangGraph hujjatlaridagi ish jarayonlari va agentlar haqidagi boʻlim, hamda Dilan va uning hamkasblarining teng hisoblash xarajatidagi koʻp agentli tuzilma haqidagi ishi. Keyingi maʼruzada qidirib topuvchining ichini ochamiz: qidirib topishga asoslangan generatsiyani boshidan oxirigacha koʻrib chiqamiz, va korpus qanday qilib qidirsa boʻladigan narsaga aylanishini koʻramiz. Koʻrishguncha!**
   *The reading for this lecture is Wu and colleagues on AutoGen, Park and colleagues on generative agents, the LangGraph documentation on workflows and agents, and Dylan and colleagues on multi-agent structure at equal inference cost. In the next lecture we open the retriever: retrieval-augmented generation from start to end, and how the corpus becomes something searchable. See you!*
   ▸ closing card "Lecture 5" and the reading list
