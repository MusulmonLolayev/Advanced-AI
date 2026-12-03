# Module 7, Lecture 3 — Memory: in-context memory and external memory — video narration (stage 2, Uzbek draft)

**Stage 2: the Uzbek narration, the scenes, the tested numbers and the labels.** The Uzbek (the bold line of every numbered
item and every section title) is a draft written 2026-11-12 by Opus with the `uzbek-narration` skill and a reviewer pass.
No line is approved: the instructor approves every line before the final video (draft builds carry QORALAMA). The italic
English line under each Uzbek line is the gloss. The file is bilingual and `lecture_kit.parse` needs at least one character
between the asterisks, so an empty bold line (`3. ****`, the studio's "not drafted" mark) would drop out of the scene's line
table. Part titles and cards are labels (`narration/labels.yaml`).

**One video for the lecture**, in two parts like the slides: Part 0 (In-context memory) = sections 1–9, Part 1 (External
and episodic memory) = sections 10–17. A lecture opening, then seventeen sections, each with a short section card, then the
closing (lines in section 17's key range, as in Lecture 2). Each section: problem first → concept as the answer → the real
agent → a hands-on pause where the slide asks a question → the question the next section answers. Built from
`agents/lectures/lecture03_incontext_memory.tex` (Part 0) and `lecture03_external_memory.tex` (Part 1), in their order.
Lines 0–1 open from Lecture 2's closing promise ("the trace stops fitting").

**The agent on screen is our class agent** (`agents/class_agent/`) on the Labor Code (581 articles), as in Lecture 2. Its
memory step (Lecture 3 in `agents/class_agent/README.md`) is **not built yet**: there is no recorded run that summarises a
trace, writes an episodic entry, or recalls one. What is real on screen: the corpus, Article 182, the recorded run
`traces/q1_week.json` (the first question, three steps, cited [Art. 182]) and the Lecture 1–2 recordings. Everything else
about memory is drawn from the slides' own examples and carries the grey "recording needed" note or the dashed
"illustrative shape" frame (`rec_needed`, `hypothetical`, as in Lecture 2).

**Recordings needed** (nothing here is invented; each is a new run to record with `agent.py --record` once the memory step
exists, then assert in `test_class_agent.py`):
- R1, sections 2–3 (lines 10–22): a recorded class-agent run with the
  prompt size in tokens at every turn. The window of 32,000 tokens and the steps of 3,000 and 500 tokens are the slide's
  model; the 1,200-token fixed part and the 500-token step are Lecture 1's tested figures. No measured per-turn count exists.
- R2, section 9 (line 62): the class agent compressing a real multi-question session at a checkpoint
  (working week, overtime, night work, rest days) into a ~600-token summary. Only the first row (Article 182, forty hours) is
  real; the other three rows have no article numbers because no run produced them.
- R3, section 13 (lines 86–89): the Monday write and the Thursday recall: an episodic
  entry written after `q1_week`, then recalled by a new session whose question is "and what about the night shift?", and
  the agent fetching Article 182 again before it states the hours. The question and the cited article of the entry come from
  `q1_week`; the write, the search of the buffer and the second session do not exist.
- R4, section 17 (line 114): the memory step's session log after several answered questions,
  one episodic entry per question (question, article identifiers cited, verdict). The verdict needs Lecture 4's verifier;
  the entry shows it as an open field.

**Voice:** "we", never "you"; only the pause card says *Pause the video*. Names kept as written: MemGPT, Liu, Packer.

**Numbers and their sources** (spoken numbers only; the screen shows digits; every row is asserted in
`video/m7/test_l03.py`, computed in `video/m7/capture_l03.py` → `video/m7/raw/l03_numbers.json`):

| What is said | Line | Source |
|---|---|---|
| bill of 10 turns 34,500 and of 20 turns 119,000 input tokens; 3.4 times | 4 | Lecture 1's `l01_numbers.json` `billed_10`, `billed_20`, `ratio_20_10`; test `test_the_bill_of_10_and_20_turns_by_summing_every_turn` |
| fixed part 1,200 tokens | 11 | `l01_numbers.json` `turn_1` (`test_fixed_part_and_step`) |
| window 32,000; 3,000 per turn with five full articles | 14 | slide "Worked Example: Where the Session Runs Out" (`test_inputs_are_the_slides`) |
| 3.75 %, 41.25 %, 97.5 % full at turns 1, 5, 11 | 14 | the slide's occupancy bars (0.0375, 0.4125, 0.975); `test_the_occupancy_bars_match_the_slide_fractions` |
| 30,800 left; 10.27 → 11 turns; 31,200 fits, 34,200 does not | 18 | `test_turns_that_fit_by_counting_turns`, `test_the_last_turn_fits_and_the_next_does_not` |
| cap of 500: 61.6 → 62 turns; 62 / 11 = 5.6 times | 20 | same tests; `test_capping_buys_5_6_times` (slide: 5.6) |
| pause: a cap of 1,000 gives 30.8 → 31 turns | 24 | `test_turns_that_fit_by_counting_turns` (`fits_pause`); not on the slide, derived from its formula |
| cache prices: 15 cents and 0.3 cent per million, 50 times | 46 | `l01_numbers.json`; `test_prices` |
| turn 11: 6,200 = 5,700 cached + 500 new, 92 millionths of a dollar | 47 | slide "The Cache Tax of Every Rewrite"; `test_the_normal_turn_token_by_token` |
| after a rewrite: 4,500 → 600; 1,200 cached + 1,100 new, 169 millionths; 1.8 times; 13 % | 48 | `test_the_rewrite_turn`, `test_ratio_and_share`; the slide, the video and the recomputation agree (fixed 2026-11-12) |
| 4,500 tokens of history at turn ten | 60 | nine steps of 500: `history_at_turn_10`; slide |
| Article 182, forty hours, three steps | 59 | `traces/q1_week.json` (`test_the_monday_run`); `test_class_agent.py` |
| 7,368 articles, roughly a million words | 66 | cited from `course-map.md` (7,368 articles, ~971k words); `test_581_articles_and_the_course_projects_corpus` |
| 581 articles | 67 | `corpus.ARTICLES` (`test_581_articles_...`) |
| Article 183 without tools, 415 with tools | 96 | `traces/q2_under18_notools.json`, `traces/q2_under18.json` (`test_183_without_tools_415_with`) |
| ten and twenty passages; the curves' shape | 28 | the slide's figure script `generate_memory_graphics.py` (`test_parameters_are_the_figure_scripts`, `test_the_shape`): schematic, not Liu et al.'s data |
| six older observations | 31 | the slide's own wording (`test_six_older_observations_and_the_years`) |
| 2023 (Liu et al., Packer et al.) | 25 | the slides' references (bibliographic facts, not computed) |
| third sprint, fourth sprint | 112 | the slide "In the Capstone: Sprint 3" and `course-map.md`'s sprint list |

**Slide fixed (2026-11-12, instructor).** "The Cache Tax of Every Rewrite" used to count the rewrite turn as 1,800 tokens all uncached
(270 millionths, 2.9 times). The fixed 1,200-token prefix is before the edit point and stays cached, and the turn still sends its own
500 new tokens: 1,200 cached + 1,100 new = 169 millionths of a dollar, 1.8 times a normal turn (92 millionths). The slide, the English
narration (line 48-49), scene S07 and `test_the_rewrite_turn` now agree. The Uzbek of lines 48 and 49 still says the old figures and
must be redrafted.

**Gaps that stay open** (spoken as the slides say them, no number on screen): the "lost in the middle" curves are a sketch
from a formula, never the paper's data (stated in line 27); no measurement of the ordering rule
("last, next to the question") exists for our own agent.

**Terms for the Uzbek pass** (new in this lecture; Lectures 1–2's terms are reused: agent, vosita, harakat, kuzatuv,
traektoriya, kontekst oynasi, tizim koʻrsatmasi, token, kesh, qidiruv / moddani olish, modda, Mehnat kodeksi, verifier):
memory (xotira), in-context / external / episodic memory, key–value store, document store, episodic buffer, truncation,
summarisation, compression, précis, checkpoint, rewrite (the history), free space, fixed prefix, trace (iz), step size,
lost in the middle, MemGPT, main context / external context, recall / archival memory, paging in / out, virtual memory
(RAM / disk), memory pressure, retrieved vs trained-in memory, fine-tuning (maxsus oʻqitish in Lecture 2), write policy,
provenance, inference vs fact, session, Monday / Thursday session, Liu et al., Packer et al. The Latin names the screen shows
(MemGPT, RAM, k, S, a, t) must be said as terms or spelled as spoken, not as letter names, in the cloned voice.

Format per line: **UZ** (your voice) · *EN* (English track) · ▸ visual.

---

## Lecture opening
▸ title card "Module 7 · Lecture 3" → "Agent memory"
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning uchinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada model vositani qanday chaqirishini koʻrdik: sxema matn koʻrinishidagi soʻrovni nom va turi belgilangan argumentlarga aylantiradi, cheklangan dekodlash esa javobning shaklini qatʼiy belgilab beradi.**
   *Hello, dear friends, and welcome to the third lecture of module seven. In the last lecture we saw how a model calls a tool: a schema turns a request in text into a name and typed arguments, and constrained decoding fixes the shape of the answer.*
1. **Oʻtgan maʼruza bir vaʼda bilan yakunlangan edi: iz kontekst oynasiga sigʻmay qoladi. Bugun biz kontekst oynasi toʻlganda agent nimani eslab qolishini, oyna butunlay yoʻqolganda esa nimani eslab qolishini koʻrib chiqamiz. Maʼruza ikki qismdan iborat: nolinchi qismda xotirani kontekst oynasining ichida saqlaymiz, birinchi qismda esa uni oynadan tashqariga chiqaramiz.**
   *The last lecture ended with a promise: the trace stops fitting. Today we ask what the agent remembers when the context window fills up, and what it remembers when the window is gone. The lecture has two parts: in part zero we keep memory inside the context window, in part one we move it outside.*
   ▸ the Lecture 2 closing card "the trace stops fitting" -> a window box with a trace pressed against its edge -> the two parts as chips: inside the window / outside the window

## Part 0 — Kontekst ichidagi xotira
▸ part card "Part 0 · In-context memory"

### 1-boʻlim · Section 1 — Nega uzun kontekst xotira muammosini hal qilmaydi? · Why does a longer context not solve memory?
2. **Avval birinchi maʼruza qayerda tugaganini eslab olaylik. Agentning izi faqat oxiriga qoʻshib boriladi: har bir fikr, harakat va kuzatuv promptda qoladi, va butun prompt har bir navbatda qaytadan yuboriladi. Shuning uchun qoralama kontekst oynasining chetiga borib taqalguncha oʻsib boraveradi.**
   *First let's recall where the first lecture ended. The agent's trace is append-only: every thought, action and observation stays in the prompt, and the whole prompt is sent again on every turn. So the scratchpad grows until it presses against the edge of the context window.*
   ▸ a window box; trace blocks pile up turn by turn until they touch the right edge
3. **Eng oddiy yechim — kattaroq oyna. U yordam beradi, lekin hech narsani hal qilmaydi. Buning uchta sababi bor, va birinchisi — narx.**
   *The obvious fix is a bigger window. It helps, and it settles nothing. There are three reasons, and the first one is cost.*
   ▸ a taller / wider window box; the word cost lit
4. **Birinchi maʼruzadagi hisobni eslaylik: en ta navbatdan iborat traektoriya uchun narx doimiy qismni en ga koʻpaytirganimizga, qoʻshuv qadam hajmini en ga va en minus birga koʻpaytirib, ikkiga boʻlganimizga teng. Oʻn navbat uchun oʻttiz toʻrt ming besh yuz kirish tokeni toʻlandi. Yigirma navbat uchun esa bir yuz oʻn toʻqqiz ming. Traektoriya ikki marta uzunroq, narx esa uch butun oʻndan toʻrt marta katta.**
   *Recall the bill from the first lecture: for a trajectory of n turns it is n times the fixed part, plus the step size times n times n minus one, over two. Ten turns billed thirty-four thousand five hundred input tokens. Twenty turns billed one hundred nineteen thousand. Twice as long, and three and four-tenths times the bill.*
   ▸ the formula, then two bars (10 turns, 20 turns) with the tested token counts and the ratio
5. **Demak, kattaroq oyna shiftni koʻtaradi, lekin oʻsish qiyaligiga tegmaydi. Narx baribir traektoriya uzunligining kvadrati kabi oʻsib boradi.**
   *So a bigger window raises the ceiling, but it does not touch the slope. The bill still grows with the square of the length.*
   ▸ the ceiling line moves up; the curve keeps its shape
6. **Birinchi maʼruzadagi keshni ham eslaylik: bayt-ma-bayt aynan takrorlanadigan prefiks keshdagi narxda hisoblanadi. Buni yodda tutamiz, chunki bugun uchratadigan har bir qayta yozish keshni buzadi.**
   *Recall the cache from the first lecture too: a prefix that repeats byte for byte is billed at the cached rate. Keep that in mind, because every rewrite we meet today breaks it.*
   ▸ the prompt bar with its grey cached prefix, tagged cache
7. **Ikkinchi sabab shundaki, eʼtibor bir tekis taqsimlanmaydi. Bir xil fakt uzun promptning oʻrtasida turganda, uning boshida yoki oxirida turgandagiga qaraganda, model undan kamroq ishonchli foydalanadi. Buni Lyu va uning hamkasblari ikki ming yigirma uchinchi yilda koʻrsatgan. Demak, biz toʻldirgan oyna biz foydalanadigan oyna degani emas.**
   *The second reason is that attention is not uniform. The same fact is used less reliably when it sits in the middle of a long prompt than at either end. Liu and colleagues showed this in twenty twenty-three. So a window we fill is not a window we use.*
   ▸ a prompt strip with one fact at the start / middle / end; the middle one fades
8. **Uchinchi sabab shundaki, chekli narsa baribir chekli boʻlib qoladi. Oyna qanchalik katta boʻlmasin, uzun sessiya unga yetib boradi. Sessiya tugaganda esa oynadagi hamma narsa yoʻqoladi. Bu birinchi qismning muammosi.**
   *The third reason is that finite is still finite. Whatever the size, a long session reaches it. And when the session ends, everything in the window is gone. That is the problem of part one.*
   ▸ the window box fills; then the session end wipes it
9. **Demak, eng tanqis narsa — bu oyna. Keling, uni ochib, ichida aslida nima turganini koʻrib chiqaylik.**
   *So the window is the scarce thing. Let's open it up and look at what actually sits in it.*

### 2-boʻlim · Section 2 — Oynada aslida nima turadi · What actually sits in the window
10. **Oynani oʻlchami qatʼiy belgilangan ish stoli deb tasavvur qilamiz: unga bir nechta koʻrsatma qadab qoʻyilgan, qogʻozlar uyilib boryapti, stolning bir qismi esa hali boʻsh. Keling, bu uch qismga toʻgʻri nom beraylik.**
   *Think of the window as a desk of a fixed size: some instructions pinned to it, papers piling up, and some bare wood left. Let's name these three parts properly.*
   ▸ a desk-shaped window box: pinned note, a pile, an empty area
11. **Oynada uch narsa turadi. Birinchisi — doimiy prefiks, yaʼni tizim koʻrsatmasi va vositalar sxemalari. U yurish davomida hech qachon oʻzgarmaydi, shuning uchun uni bayt-ma-bayt keshlash mumkin. Bizning hisobimizda u bir ming ikki yuz token.**
   *The window holds three things. The first is the fixed prefix: the system prompt plus the tool schemas. It never changes during a run, so it can be cached byte for byte. In our count it is twelve hundred tokens.*
   ▸ a bar: the fixed prefix block in blue, tagged with the tested 1,200 tokens
12. **Ikkinchisi — iz, yaʼni shu paytgacha yozilgan har bir fikr, harakat va kuzatuv. Iz faqat oxiriga qoʻshib boriladi, va har bir navbat unga maʼlum miqdordagi token qoʻshadi. Bu miqdorni ey harfi bilan belgilaymiz.**
   *The second is the trace: every thought, action and observation so far. It is append-only, and each turn adds a certain number of tokens, which we call a.*
   ▸ green blocks added to the bar, one per turn
13. **Uchinchisi — boʻsh joy, yaʼni qolgan hamma joy. U nolga tushganda, agent nima bilan band boʻlishidan qatʼi nazar, yurish toʻxtaydi.**
   *The third is the free space: whatever is left. When it reaches zero, the run stops, whatever the agent was in the middle of.*
   ▸ the empty remainder of the bar; at zero a red stop mark
14. **Keling, bitta oynaning qanday toʻlishini kuzataylik. Uning sigʻimi oʻttiz ikki ming token, va bu misolda vosita har bir navbatda beshta toʻliq moddani, yaʼni taxminan uch ming token qaytaradi. Birinchi navbatda oynada faqat doimiy prefiks bor: bu oynaning uch butun toʻrtdan uch foizi. Beshinchi navbatda oyna qirq bir butun toʻrtdan bir foiz toʻlgan boʻladi. Oʻn birinchi navbatda esa u toʻqson yetti yarim foiz toʻlgan boʻladi.**
   *Let's watch one window fill. It holds thirty-two thousand tokens, and in this example the tool returns five full articles on every turn, about three thousand tokens. At turn one there is only the fixed prefix: three and three-quarters percent of the window. At turn five the window is forty-one and a quarter percent full. At turn eleven it is ninety-seven and a half percent full.*
   ▸ three bars (turn 1, 5, 11) as on the slide; fractions from the numbers file; 'full' marker
15. **Shaklga eʼtibor beraylik. Koʻk blok hech qachon siljimaydi, yashil blok esa har bir navbatda bir xil qadamga oʻsadi. Butun bosim izdan keladi, prefiksdan esa hech qanday bosim kelmaydi.**
   *Notice the shape. The blue block never moves, and the green one grows by the same step on every turn. All the pressure comes from the trace, none of it from the prefix.*
16. **Demak, hamma narsani hal qiladigan son — bu bitta qadamning hajmi. Keling, sessiya aynan nechta navbatga chidashini koʻrib chiqaylik.**
   *So the number that decides everything is a, the size of one step. Let's see exactly how many turns a session survives.*
   ▸ the symbol a lit in the bar

### 3-boʻlim · Section 3 — Sessiya qayerda tugaydi · Where the session runs out
17. **Har bir navbatda doimiy prefiks va undan oldingi qadamlar yuboriladi, yaʼni navbat raqamidan bitta kam qadam. Bu yigʻindi oʻttiz ikki ming tokendan oshmaguncha yurish davom etadi.**
   *Turn t sends the fixed prefix plus t minus one steps. The run survives while that stays at or below thirty-two thousand tokens.*
   ▸ the inequality S + (t-1)a <= 32,000, one term lit at a time
18. **Birinchi holat: kuzatuvlar cheklanmagan, va vositaning har bir natijasi beshta toʻliq modda, yaʼni taxminan uch ming token. Oʻttiz ikki mingdan bir ming ikki yuzni ayirsak, oʻttiz ming sakkiz yuz qoladi. Uni uch mingga boʻlsak, oʻndan sal koʻproq chiqadi, demak, birinchi navbatdan keyin oʻnta toʻliq qadam sigʻadi. Jami oʻn bir navbat.**
   *First case: the observations are uncapped, and every tool result is five full articles, about three thousand tokens. Thirty-two thousand minus twelve hundred leaves thirty thousand eight hundred. Divided by three thousand that is a little over ten, so ten whole steps after the first turn. Eleven turns in all.*
   ▸ the arithmetic, line by line, ending on 11 turns
19. **Oʻn birinchi navbat oʻttiz bir ming ikki yuz token yuboradi, va u sigʻadi. Oʻn ikkinchi navbat esa oʻttiz toʻrt ming ikki yuz token yuborgan boʻlardi, bu esa sigʻmaydi.**
   *Turn eleven sends thirty-one thousand two hundred tokens, and it fits. Turn twelve would send thirty-four thousand two hundred, which does not.*
   ▸ a window bar: turn 11 inside, turn 12 overshooting the edge in red
20. **Ikkinchi holat: kuzatuvlar cheklangan. Vosita faqat modda raqami va mos keladigan jumlani, yaʼni besh yuz token qaytaradi. Oʻttiz ming sakkiz yuzni besh yuzga boʻlsak, oltmish bir butun oʻndan olti chiqadi, demak, birinchi navbatdan keyin oltmish bitta toʻliq qadam sigʻadi. Jami oltmish ikki navbat.**
   *Second case: the observations are capped. The tool returns only the article number and the matching sentence, five hundred tokens. Thirty thousand eight hundred over five hundred is sixty-one point six, so sixty-one whole steps after the first turn. Sixty-two turns in all.*
   ▸ the same arithmetic with a = 500, ending on 62 turns
21. **Kuzatuvni cheklash traektoriya uzunligini besh butun oʻndan olti marta oshirdi. Birinchi maʼruzada xuddi shu richagni narxni nazorat qilish uchun tavsiya qilgan edik. Maʼlum boʻlishicha, u uzunlik uchun ham asosiy richag ekan, va uni ishga solish uchun hech narsa toʻlamaymiz.**
   *Capping the observation bought five and six-tenths times the trajectory length. In the first lecture we recommended the same lever to control the bill. It turns out to be the main lever on length too, and it costs nothing to pull.*
   ▸ two row bars, 11 and 62 turns, the ratio 5.6 between them
22. **Buni boshqacha ham koʻrish mumkin: oynaning bandligi navbat raqamiga nisbatan toʻgʻri chiziq boʻylab oʻsadi, biz toʻlaydigan narx esa barcha yuborishlarning yigʻindisi, yaʼni shu chiziq ostidagi yuza. Shuning uchun traektoriya uzunligi qadam hajmiga teskari proporsional boʻladi: qadamni ikki baravar kichraytirsak, uzunlik taxminan ikki baravar ortadi. Narx esa uzunlikka kvadratik bogʻliq boʻladi.**
   *Another way to see it: the window use is a straight line in t, but what we pay is the sum of all the sends, which is the area under that line. That is why the length is inversely proportional to the size of a step, halve the step and the length roughly doubles, and the bill is quadratic in the length.*
   ▸ the straight line and the shaded area under it
23. **Keling, toʻxtab oʻylab koʻraylik: agar kuzatuv buning oʻrniga bir ming token bilan cheklansa, nechta navbat sigʻadi?**
   *Let's stop and think: if the observation is capped at a thousand tokens instead, how many turns survive?*
   ▸ pause card
24. **Oʻttiz ming sakkiz yuzni bir mingga boʻlsak, oʻttiz butun oʻndan sakkiz chiqadi: birinchi navbatdan keyin oʻttizta toʻliq qadam, demak, oʻttiz bir navbat. Cheklovni bir mingdan besh yuzga, yaʼni ikki marta kamaytirsak, uzunlik taxminan ikki marta oshadi.**
   *Thirty thousand eight hundred over a thousand is thirty point eight: thirty whole steps after the first turn, so thirty-one turns. Halving the cap from a thousand to five hundred roughly doubles the length.*
   ▸ the answer, 31, placed between 11 and 62

### 4-boʻlim · Section 4 — Kontekstdagi oʻrin nega muhim? · Why does position in the context matter?
25. **Endi ikkinchi sababga oʻtamiz. Lyu va uning hamkasblari ikki ming yigirma uchinchi yilda savolga javob beradigan yagona parchani olib, uni uzun promptdagi har bir mumkin boʻlgan oʻringa qoʻyib chiqdilar. Soʻng javob toʻgʻri chiqqan yoki chiqmaganini oʻlchadilar.**
   *Now the second reason. Liu and colleagues, in twenty twenty-three, took the one passage that answers a question and put it at every possible position in a long prompt. Then they measured whether the answer came out right.*
   ▸ a row of passage slots with one lit passage sliding along
26. **Aniqlik oʻsha parcha promptning eng boshida yoki eng oxirida turganda eng yuqori boʻladi, oʻrtada esa pasayib ketadi. Bu hodisa «oʻrtada yoʻqolish» deb ataladi.**
   *Accuracy is highest when that passage sits at the very start or the very end, and it sags in the middle. This is the lost in the middle effect.*
   ▸ the U-shaped curve drawn from the schematic formula
27. **Halollik uchun bir izoh: ekrandagi egri chiziq oʻsha mualliflar keltirgan shaklning taxminiy chizmasi, xolos. U oddiy formuladan chizilgan, shuning uchun uni ularning berilganlari bilan adashtirib boʻlmaydi.**
   *A note of honesty: the curve on screen is a sketch of the shape those authors report. It is drawn from a simple formula, so nothing about it can be mistaken for their data.*
   ▸ caption: illustrative shape, not their measurement
28. **Mana ikkita egri chiziq: biri oʻnta parcha uchun, ikkinchisi yigirmata parcha uchun. Uzunroq promptning egri chizigʻi pastroq, undagi botiqlik esa chuqurroq. Prompt uzaygan sari butun egri chiziq pastga tushadi.**
   *Here are two curves, one for ten passages and one for twenty. The longer prompt has a lower curve and a deeper dip. The whole curve drops as the prompt grows.*
   ▸ two curves; the ends and the dip marked
29. **Demak, oynasi uzunroq deb reklama qilingan model bu oynadan avtomatik ravishda yaxshiroq foydalanmaydi. Fakt qayerda turishi undan foydalanilishi yoki foydalanilmasligini oʻzgartiradi.**
   *So a model advertised with a longer window is not automatically better at using it. Where a fact sits changes whether it is used.*

### 5-boʻlim · Section 5 — Nega bu muhim: tartib bepul · Why this matters: ordering is free
30. **Oʻrin — bu biz boshqara oladigan narsa. Tartibni oʻzgartirish na token, na model chaqiruvini talab qiladi, shuning uchun bu qidirib topishni yaxshilashning bizdagi eng arzon usuli.**
   *Position is something we control. Reordering costs no tokens and no model call, which makes it the cheapest retrieval improvement we have.*
   ▸ a prompt strip; two blocks swap places
31. **Qoida shunday: topilgan moddani u javob beradigan savolning yoniga qoʻyamiz, amalda bu eng oxiriga degani. Uni oltita eskiroq kuzatuv ostiga koʻmib tashlamaymiz.**
   *The rule: put the retrieved article next to the question it answers, which in practice means last. We do not bury it under six older observations.*
   ▸ the strip: old observations, then the article, then the question
32. **Aniqroq aytsak, moddani oʻsha oltita kuzatuvning boshidan oxiriga koʻchiramiz. Hech qanday token tejamaymiz va hech qanday token sarflamaymiz: faqat uning oʻrni oʻzgardi.**
   *Concretely, we move the article from the front of those six observations to the end. We save no token and we spend no token: only its position changed.*
   ▸ the article block slides from the front of the six old blocks to the end
33. **Lekin prefiksga tegmaymiz. Birinchi maʼruzani eslaylik: boshiga yaqin joydagi biror narsaning tartibini oʻzgartirsak, kesh oʻsha baytdan boshlab yaroqsiz boʻlib qoladi. Shuning uchun tizim koʻrsatmasi va vositalar sxemalari oʻz joyida qoladi.**
   *But not the prefix. Remember the first lecture: reordering anything near the front invalidates the cache from that byte onward. So the system prompt and the tool schemas stay where they are.*
   ▸ the prefix block locked; the cache-lost mark if it moves
34. **Bu ikki qoida hech qachon bir-biriga zid keladimi? Yoʻq, zid kelmaydi. Biz eng koʻp oʻqilishini istagan parcha — bu hozirgina topib olganimiz, va u allaqachon oxirida turibdi.**
   *Do these two rules ever collide? They do not. The passage we most want read is the one we just retrieved, and it is already at the end.*
   ▸ the strip with both rules satisfied
35. **Demak, tartib bepul, va biz undan foydalanamiz. Lekin ertami-kechmi oyna deyarli toʻladi, va shunda joy boʻshatishga toʻgʻri keladi.**
   *So ordering is free, and we use it. But sooner or later the window is nearly full, and then we have to make room.*

### 6-boʻlim · Section 6 — Joy boʻshatishning uch yoʻli · Three ways to make room
36. **Oyna deyarli toʻlganda joy boʻshatishning uchta yoʻli bor: kesib tashlash, xulosalash va siqish. Ularning har biri tarixni qayta yozadi, va har birining oʻz narxi bor.**
   *When the window is nearly full there are three ways to make room: truncation, summarisation and compression. Each one rewrites the history, and each one has a different cost.*
   ▸ three cards: truncation, summarisation, compression
37. **Kesib tashlash eng eski navbatlarni butunlay olib tashlaydi. U hech narsaga tushmaydi, lekin aynan tashlab yuborganimizni yoʻqotadi, shu jumladan ikki navbatdan keyin kerak boʻladigan faktni ham.**
   *Truncation drops the oldest turns outright. It costs nothing, and it loses exactly what we dropped, including the fact we will need in two turns.*
   ▸ the oldest blocks fall away; a red mark on the one we need later
38. **Xulosalash eski navbatlarni model yozgan qisqa xulosa bilan almashtiradi. U asosiy mazmunni saqlab qoladi. Lekin buning uchun qoʻshimcha model chaqiruvi kerak, xulosaning oʻzi ham model yozgan matn boʻlgani uchun esa unda asl matnda boʻlmagan xatolar paydo boʻlishi mumkin.**
   *Summarisation replaces old turns with a short précis written by the model. It keeps the gist. But it costs an extra model call, and the précis is itself model output, so it can be wrong in ways the original was not.*
   ▸ old blocks -> a model call -> one small block; a warning mark
39. **Siqish tarixni model chaqiruvisiz kichraytiradi. Takrorlangan kuzatuvlarni olib tashlaymiz, vositalarning takrorlanuvchi xizmat matnini tozalaymiz, va qayta-qayta muvaffaqiyatsiz boʻlgan harakatlarni bitta qatorga yigʻamiz: «allaqachon sinab koʻrilgan». Bu usul xavfsiz, lekin u qancha joy yutib bera olishining chegarasi bor.**
   *Compression shrinks the history without a model call. We drop duplicate observations, strip the tool boilerplate, and collapse repeated failed actions into one line: already tried. It is safe, but there is a floor to how much it can win.*
   ▸ duplicate blocks merge; a failed-action line collapses
40. **Qaysi birini birinchi qoʻllaymiz? Ularni tejashga qarab emas, xavfga qarab tartiblaymiz: avval siqish, chunki u hech narsani oʻzidan toʻqib chiqarmaydi; keyin kesib tashlash, chunki u nima yoʻqolganini halol koʻrsatadi; xulosalash esa eng oxirida.**
   *Which one first? We order them by risk, not by saving: compression first, because it invents nothing; then truncation, which is honest about what is gone; summarisation last.*
   ▸ the three cards re-ordered: compression, truncation, summarisation, with a risk arrow
41. **Ish stolimiz misolida aytsak, kesib tashlash — bu qogʻozlarni uloqtirib yuborish. Xulosalash — qoʻlda qisqa eslatma yozib, keyin qogʻozlarni uloqtirish. Siqish esa faqat takroriy nusxalarni va stepler skobalarini olib tashlash.**
   *On our desk: truncation is throwing papers away. Summarisation is writing a note by hand and then throwing the papers away. Compression is only taking out the duplicates and the staples.*
   ▸ the desk picture: three actions on the pile
42. **Keling, toʻxtab oʻylab koʻraylik: izda bitta kuzatuv ikki marta uchraydi, allaqachon sinab koʻrilgan muvaffaqiyatsiz harakat bor, va bitta tugallangan kichik savol bor. Uchala yoʻldan qaysi biri ularning har biriga mos keladi?**
   *Let's stop and think: a trace holds the same observation twice, a failed action we have already tried, and one finished sub-question. Which of the three ways fits each?*
   ▸ pause card
43. **Takrorlangan kuzatuv va muvaffaqiyatsiz harakat uchun siqish mos keladi. Tugallangan kichik savol uchun esa, agar keyinroq uning asosiy mazmuni kerak boʻlsa, xulosalash, kerak boʻlmasa, kesib tashlash mos keladi.**
   *The duplicate and the failed action go to compression. The finished sub-question goes to summarisation, if we need its gist later, or to truncation, if we do not.*
   ▸ each item routed to its card
44. **Lekin uchala yoʻl ham tarixni qayta yozadi, va buning biz hali hisoblamagan narxi bor.**
   *But all three ways rewrite the history, and that has a price we have not counted yet.*

### 7-boʻlim · Section 7 — Har bir qayta yozishning kesh soligʻi · The cache tax of every rewrite
45. **Birinchi maʼruzadan eslaylik, qaysi tokenlar keshdan olinadi: oldingi navbatdagi prompt bilan uning eng birinchi baytidan boshlab aynan bir xil boʻlgan tokenlar. Uchala yoʻl ham promptni tahrir nuqtasidan boshlab oʻzgartiradi, va kesh aynan shu yerdan boshlab yoʻqoladi. Bu birinchi maʼruzada keyinga qoldirilgan narxdir.**
   *Recall from the first lecture which tokens are cached: the ones that are identical to the previous turn's prompt, from its very first byte on. All three change the prompt from the edit point onward, and the cache is lost from there on. This is the cost the first lecture deferred.*
   ▸ the prompt bar: blocks before the edit stay grey-cached; from the edit on, the cache-lost mark
46. **Keling, buni oʻz sonlarimiz bilan hisoblaylik: doimiy qism bir ming ikki yuz token, har bir navbatda besh yuz token, va arzon modelning band boʻlmagan soatlardagi narxlari. Millionta yangi token oʻn besh sent turadi, millionta keshdagi token esa nol butun oʻndan uch sent, yaʼni ellik baravar arzon.**
   *Let's count it with our numbers: a fixed part of twelve hundred tokens, five hundred tokens per turn, and the cheap model's off-peak rates. A new token costs fifteen cents per million, a cached one three-tenths of a cent: fifty times less.*
   ▸ the two prices, per million tokens, as numbers beside the words new / cached
47. **Qayta yozishsiz oʻn birinchi navbat olti ming ikki yuz token yuboradi. Ulardan besh ming yetti yuztasi oldingi navbatdagi bilan bir xil, shuning uchun ular keshdan olinadi; besh yuztasi esa yangi. Bu navbat dollarning milliondan toʻqson ikki ulushiga tushadi.**
   *Without a rewrite, turn eleven sends six thousand two hundred tokens. Five thousand seven hundred of them are the same as in the last turn, so they are cached; five hundred are new. The turn costs ninety-two millionths of a dollar.*
   ▸ the bar: 5,700 cached + 500 new = 6,200; the price
48. **Endi xuddi shu navbatni qayta yozishdan keyin koʻraylik. Tarixdagi toʻrt ming besh yuz token olti yuz tokenlik xulosaga aylantiriladi. Doimiy qism tahrir nuqtasidan oldin turadi, shuning uchun uning bir ming ikki yuz tokeni keshda qoladi; xulosa va navbatning oʻz besh yuz tokeni esa yangi, jami bir ming bir yuz token. Bu navbat dollarning milliondan bir yuz oltmish toʻqqiz ulushiga tushadi.**
   *Now the same turn after a rewrite. Four thousand five hundred tokens of history are compressed into a summary of six hundred. The fixed part sits before the edit point, so its twelve hundred tokens stay cached; the summary and the turn's own five hundred tokens are new, eleven hundred in all. The turn costs one hundred sixty-nine millionths of a dollar.*
   ▸ the bar: the fixed prefix in the cached colour, the summary and the new step in the new-token colour; the price
49. **Demak, qayta yozilgan navbat oddiy navbatdan taxminan bir butun oʻndan sakkiz marta qimmatga tushadi. Va biz tarixda aytilganlarning oʻn uch foizini saqlab qoldik.**
   *So the rewrite turn costs about one and eight-tenths times a normal turn. And we kept thirteen percent of what the history said.*
   ▸ the two prices side by side with the ratio; 600 of 4,500 as 13 percent
50. **Bu ikkala narx ham oxir-oqibat toʻlashga arziydi. Lekin ularning hech birini erta toʻlashga arzimaydi. Bu haqda keyingi boʻlimda gaplashamiz.**
   *Both of those are prices worth paying eventually. Neither is worth paying early. That is the next section.*

### 8-boʻlim · Section 8 — Qachon xulosalaymiz: nazorat nuqtasi qoidasi · When to summarise: the checkpoint rule
51. **Qoida shunday: tarixni narx koʻtarilganda emas, oyna tor kelganda qayta yozamiz.**
   *Here is the rule: rewrite history when the window binds, not when the bill does.*
   ▸ the rule as one line, window lit, bill struck out
52. **Nega? Boʻsh joy bor ekan, oxiriga qoʻshish deyarli bepul: eski tokenlar keshdan olinadi, va ularning millioni nol butun oʻndan uch sent turadi. Ularni xulosalash esa bitta model chaqiruviga, ustiga-ustak undan keyingi hamma narsa uchun toʻliq narxga tushadi. Pul tejash uchun shuni toʻlash — teskari mantiq.**
   *Why? While free space remains, appending is nearly free: the old tokens are a cache hit at three-tenths of a cent per million. Summarising them costs a model call, plus the full rate on everything after. Paying that to save money is backwards.*
   ▸ the two options priced: append (cached) / summarise (call + uncached)
53. **Qayerda? Tabiiy chegarada, yaʼni kichik vazifa tugaganda yoki kichik savolga javob berilganda. Shunda xulosada jamlanadigan yaxlit mazmun boʻladi. Fikr oʻrtasida xulosa qilsak, yarim argumentning xulosasi chiqadi.**
   *Where? At a natural boundary: a finished sub-task, an answered sub-question. Then the summary has something coherent to compress. Summarising in the middle of a thought produces a précis of half an argument.*
   ▸ the trace with a boundary marker after a finished sub-question; a half-argument crossed out
54. **Bu oʻyinni saqlashga oʻxshaydi: oʻyinni jang oʻrtasida emas, xavfsiz joyda saqlaymiz.**
   *It is like saving a game: we save at a safe place, not in the middle of a fight.*
   ▸ a save icon at the boundary marker
55. **Hech qachon xulosalanmaydigan narsa esa tizim koʻrsatmasi va vositalar sxemalaridir. Ular tarix emas, va ular keshlanishi kafolatlangan yagona qismdir.**
   *And what never gets summarised: the system prompt and the tool schemas. They are not history, and they are the only part guaranteed cacheable.*
   ▸ the fixed prefix locked with a padlock mark
56. **Keling, toʻxtab oʻylab koʻraylik: boʻsh joy hali koʻp, lekin narx oʻsib boryapti. Hozir xulosalaymizmi?**
   *Let's stop and think: free space is still large, but the bill is climbing. Do we summarise now?*
   ▸ pause card
57. **Yoʻq. Oyna tor kelmayapti, oxiriga qoʻshish deyarli bepul, va kesh ishlab turibdi. Biz nazorat nuqtasini kutamiz, yaʼni oynada joy kam qolgan paytdagi tabiiy chegarani.**
   *No. The window does not bind, appending is nearly free and the cache is working. We wait for the checkpoint: a boundary, with the window running low.*
   ▸ the window with plenty of free space; a tick on wait

### 9-boʻlim · Section 9 — Misol: nazorat nuqtasida xulosalash · Worked example: summarising at a checkpoint
58. **Keling, bu qoidani sinf agentimizning vazifasida sinab koʻraylik. Foydalanuvchi ish haftasining chegarasi haqida soʻraydi, keyin savollarini davom ettiradi: ish vaqtidan tashqari ishlar, tungi ish, dam olish kunlari, va har bir javob alohida qidirib topishni talab qiladi.**
   *Let's run the rule on our class agent's task. A user asks about the working-week limit, then keeps going: overtime, night work, rest days, and each answer needs its own retrieval.*
   ▸ four sub-question chips: working week, overtime, night work, rest days
59. **Birinchi savolni haqiqiy yurishda koʻrgan edik. Agent qidirdi, bir yuz sakson ikkinchi moddani oldi va javob berdi: haftasiga qirq soat. Uch qadam, va modda raqami javobning ichida turibdi.**
   *The first question we have already seen in a real run. The agent searched, fetched Article one hundred eighty-two, and answered: forty hours a week. Three steps, and the article number is in the answer.*
   ▸ the recorded run q1_week: its three turns; the answer with [Art. 182]
60. **Faraz qilaylik, sessiya davom etadi. Oʻninchi navbatga kelib izda javob berilgan toʻrtta kichik savol va toʻrt ming besh yuz tokenlik kuzatuvlar boʻladi, ularning aksariyati allaqachon havola qilingan va endi toʻliq holda kerak boʻlmagan moddalar.**
   *Suppose the session goes on. By turn ten the trace holds four answered sub-questions and four thousand five hundred tokens of observations, most of them articles already cited and no longer needed in full.*
   ▸ the trace bar at turn 10: 4,500 tokens of history, four answered chips
61. **Nazorat nuqtasiga yetdik: toʻrtinchi kichik savolga javob berildi, boʻsh joy esa tugab bormoqda. Bu toʻrtta savol-javobni olti yuz tokenlik xulosaga jamlaymiz: savollar, havola qilingan modda raqamlari va har bir javobning bir qatorlik mazmuni.**
   *The checkpoint is reached: the fourth sub-question is answered, and free space is running low. We compress those four exchanges into six hundred tokens: the questions, the article numbers cited, and a one-line holding of each.*
   ▸ the four exchanges shrink into one block of 600 tokens
62. **Mana nima saqlanadi: bir yuz sakson ikkinchi modda, normal ish vaqti haftasiga koʻpi bilan qirq soat, havola qilindi va javob berildi. Mana nima tashlab yuboriladi: bir yuz sakson ikkinchi moddaning toʻliq matni va qidiruv qoʻshimcha ravishda qaytargan, deyarli mos kelgan parchalar.**
   *Here is what is kept: Article one hundred eighty-two, normal working time at most forty hours a week, cited and answered. And here is what is dropped: the full text of Article one hundred eighty-two, and the near-miss passages the search also returned.*
   ▸ the kept entry (from the corpus and the recorded run) beside a faded full article; REC R2 note on the other three rows
63. **Agent havola qilgan narsasiga hali ham havola qila oladi. Lekin saqlab qolmagan narsasidan endi iqtibos keltira olmaydi. Aynan shuning uchun xulosada faqat yakuniy javoblar emas, modda raqamlari ham qayd etilishi kerak.**
   *The agent can still cite what it has cited. It can no longer quote what it did not keep. That is exactly why the summary must record article numbers, and not only conclusions.*
   ▸ the cited / quote contrast: tick on cite, cross on quote
64. **Mana shu bilan nolinchi qismni tugatamiz: oynada nima turishini, u qanchaga yetishini, qanday qilib joy boʻshatishni, buning narxi qancha ekanini va qachon toʻlashni koʻrdik. Endi oynadan tashqariga chiqamiz.**
   *That finishes part zero: what sits in the window, how far it goes, how to make room, what it costs, and when to pay. Now we leave the window.*

## Part 1 — Tashqi va epizodik xotira
▸ part card "Part 1 · External and episodic memory"

### 10-boʻlim · Section 10 — Oynadan tashqaridagi xotira nega kerak? · Why do we need memory outside the window?
65. **Nolinchi qism oynani uzoqroqqa yetkazdi, lekin uning omon qolishini taʼminlay olmaydi. Ikki narsa baribir oynaning chetidan tushib qoladi.**
   *Part zero made the window go further, but it cannot make it survive. Two things still fall off the end.*
   ▸ the window box with two items falling off its right edge
66. **Birinchisi — oynada saqlash uchun juda katta narsa. Kurs loyihasida korpus yetti ming uch yuz oltmish sakkizta moddadan, yaʼni taxminan bir million soʻzdan iborat. U hech qachon promptga kirmas edi, va aynan shuning uchun bizda qidiruv vositasi umuman bor.**
   *The first is: too big to hold. In the course project the corpus is seven thousand three hundred sixty-eight articles, roughly a million words. It was never going into the prompt, and that is why there is a search tool at all.*
   ▸ the corpus as a stack of articles beside a small window; the count and the word count
67. **Sinf agentimizning korpusi kichikroq: bu Mehnat kodeksi boʻlib, u besh yuz sakson bitta moddadan iborat. Oʻlcham boshqa, sabab esa xuddi oʻsha.**
   *Our class agent has a smaller corpus: the Labor Code, with five hundred eighty-one articles. The size is different, the reason is the same.*
   ▸ the 581 articles as a smaller stack
68. **Ikkinchisi — yurishdan uzoqroq yashashi kerak boʻlgan narsa. Sessiya tugaganda oyna tashlab yuboriladi. Ertangi sessiya hech narsani bilmasdan boshlanadi, shu jumladan kecha shu foydalanuvchiga nima deganini ham.**
   *The second is: longer-lived than the run. When the session ends the window is discarded. Tomorrow's session starts knowing nothing, including what it already told this user yesterday.*
   ▸ two session windows, Monday and Thursday; Monday's wiped
69. **Bu ikki tomonni odamlardagi kabi nomlash qulay: oyna — bu ishchi xotira, yaʼni qisqa muddatli ish stoli, tashqarida turgan narsa esa uzoq muddatli xotira, yaʼni arxiv.**
   *It helps to name the two sides the way we do for people: the window is working memory, the short-term desk, and what lies outside is long-term memory, the archive.*
   ▸ desk (window) and archive (outside) icons
70. **Demak, xotira ikkiga boʻlinadi: model shu navbatda koʻra oladigan narsa va u olib kela oladigan narsa. Bu maʼruzadagi hamma narsa elementlarni shu ikkisi orasida koʻchirish haqida.**
   *So memory splits in two: what the model can see this turn, and what it can fetch. Everything in this lecture is about moving items between those two.*
   ▸ two zones: see / fetch, with arrows between them

### 11-boʻlim · Section 11 — Oynadan tashqaridagi uch ombor · Three stores outside the window
71. **Oynadan tashqarida uch xil ombor bor, va ularning har biri boshqa-boshqa narsa uchun moʻljallangan.**
   *Outside the window there are three kinds of store, and each is for something different.*
   ▸ three cards: key-value store, document store, episodic buffer
72. **Birinchisi — kalit–qiymat ombori. Unda nomi bor kichik faktlar saqlanadi, ular kalit boʻyicha olinadi va hech qachon qidirilmaydi. Bizning agentimizda bu afzal koʻrilgan til — oʻzbek tili, yurisdiksiya esa Oʻzbekiston boʻlardi. Bu ombor arzon, aniq va juda kichik.**
   *First, the key-value store: small named facts, fetched by key and never searched. In our agent that would be preferred language equals uz, and jurisdiction equals UZ. It is cheap, exact and tiny.*
   ▸ the two key=value pairs from the slide, in a small table
73. **Ikkinchisi — hujjatlar ombori, yaʼni korpusning oʻzi, u mazmuni boʻyicha qidiriladi. Bizda bu qidiruv vositasi ortidagi moddalar. Beshinchidan yettinchi maʼruzagacha toʻliq shu omborni tez va aniq qilishga bagʻishlangan.**
   *Second, the document store: the corpus itself, searched by content. Here it is the articles behind the search tool. Lectures five to seven are entirely about making that fast and accurate.*
   ▸ the article stack with a search box
74. **Uchinchisi — epizodik bufer. Unda oʻtgan navbatlar va oʻtgan sessiyalar tartib bilan saqlanadi, va ularni vaqt yoki mavzu boʻyicha qidirish mumkin. Bizda savol shunday boʻlardi: men bu foydalanuvchiga ish vaqti haqida allaqachon nima degan edim?**
   *Third, the episodic buffer: past turns and past sessions, kept in order and searchable by time or by topic. Here the question would be: what did I already tell this user about working hours?*
   ▸ a timeline of session entries; the question as a query
75. **Birinchi ikkisini ajratishning tez yoʻli shunday: agar narsaning aniq nomini bilsak, u kalit–qiymat omborida; agar faqat nima haqida ekanini bilsak, u hujjatlar omborida.**
   *A quick way to tell the first two apart: if we know the exact name of the thing, it is the key-value store; if we only know what it is about, it is the document store.*
   ▸ name known -> key-value; topic known -> document store
76. **Hujjatlar omborida haqiqat boʻlgan narsalar saqlanadi. Epizodik buferda esa sodir boʻlgan narsalar saqlanadi. Agar bu ikkisini adashtirsak, agent oxir-oqibat oʻzining oldingi gapini qonun sifatida keltira boshlaydi.**
   *The document store holds things that are true. The episodic buffer holds things that happened. Confusing the two is how an agent ends up citing its own past sentence as law.*
   ▸ true / happened labels on the two stores; a red cross on 'cite memory as law'
77. **Keling, toʻxtab oʻylab koʻraylik: foydalanuvchining afzal koʻrgan tili, bir yuz sakson ikkinchi moddaning matni va dushanba kuni bergan javobimiz. Ularning har biri qaysi omborga tegishli?**
   *Let's stop and think: the user's preferred language, the text of Article one hundred eighty-two, and what we answered on Monday. Which store does each belong in?*
   ▸ pause card
78. **Afzal koʻrilgan til kalit–qiymat omboriga tushadi. Bir yuz sakson ikkinchi modda hujjatlar omborida turadi. Dushanbadagi javob esa hodisa, shuning uchun u epizodik buferga tushadi.**
   *The preferred language goes in the key-value store. Article one hundred eighty-two is in the document store. And Monday's answer is an event, so it goes in the episodic buffer.*
   ▸ each item dropped into its store

### 12-boʻlim · Section 12 — MemGPT: model oʻz xotirasini oʻzi sahifalaydi · MemGPT: the model pages its own memory
79. **Oyna bilan tashqi omborlar orasida elementlarni kim koʻchiradi? Paker va uning hamkasblari ikki ming yigirma uchinchi yilda taklif qilgan MemGPTʼda bu savolning javobi shunday: modelning oʻzi.**
   *Who moves items between the window and the outside? In MemGPT, by Packer and colleagues in twenty twenty-three, the answer is: the model itself.*
   ▸ the MemGPT diagram appears: main context | external context
80. **Bu yerdagi oʻxshatish — operatsion tizimdagi virtual xotira. Asosiy kontekst operativ xotira vazifasini, tashqi kontekst esa disk vazifasini bajaradi.**
   *The analogy is virtual memory in an operating system. The main context is the RAM, and the external context is the disk.*
   ▸ RAM / disk labels beside the two boxes
81. **Asosiy kontekstda model shu navbatda koʻradigan narsa turadi: tizim koʻrsatmalari, ishchi kontekst va xulosa bilan birga xabarlar qatori. Tashqi kontekst esa qidirsa boʻladigan ikki qismdan iborat: eslab olish xotirasi, yaʼni hodisalarning toʻliq jurnali, va arxiv xotirasi, yaʼni yozib qoʻyilgan qaydlar.**
   *The main context holds what the model sees this turn: the system instructions, a working context, and a queue of messages together with a summary. The external context holds two searchable parts: recall, the full event log, and archival, the written notes.*
   ▸ the five boxes lit in turn
82. **Eng qiziq jihati — sahifalashni kim bajarishida. Buni operatsion tizim emas, modelning oʻzi bajaradi, va u buni oddiy vosita chaqiruvlari orqali qiladi, yaʼni oʻtgan maʼruzada uchratgan chaqiruvlarimizning xuddi oʻzi orqali.**
   *The twist is who does the paging. It is not the operating system, it is the model, by emitting ordinary tool calls, the same kind of call we met in the last lecture.*
   ▸ a tool call arrow from the model box to the external context
83. **Oyna toʻlganda model sahifani tashqariga chiqaradi: nimani chiqarib tashlashni oʻzi hal qiladi va uni tashqariga yozadi. Biror narsa yana kerak boʻlganda u qidiradi, va natija ichkariga yuklanadi.**
   *When the window is full, the model pages out: it decides what to evict and writes it outside. When it needs something back, it searches, and the result is paged in.*
   ▸ page out arrow (blue), page in arrow (green)
84. **Boʻsh joy kamayib qolganda kontekstga xotira bosimi haqida ogohlantirish qoʻshiladi. Bu faqat signal, qarorni esa model qabul qiladi.**
   *A memory-pressure warning is inserted into the context when free space runs low. That is the signal, and the decision is the model's.*
   ▸ the warning message inside the main context
85. **Bu nega jozibali? Joriy vazifaga nima kerakligini biladigan yagona qism — bu model, shuning uchun nimani koʻz oldida tutish kerakligini eng yaxshi u hal qiladi. Bu nega xavfli? Oʻz xotirasini tahrirlaydigan model uni notoʻgʻri tahrirlashi mumkin. Bu yozish siyosati masalasi boʻlib, unga tez orada yetib kelamiz.**
   *Why is this attractive? The model is the only part that knows what the current task needs, so it is the best judge of what to keep in view. Why is it risky? A model that edits its own memory can edit it wrongly, and that is the question of the write policy, which we reach shortly.*
   ▸ two columns: judge of relevance / can write wrongly

### 13-boʻlim · Section 13 — Misol: keyingi sessiya · Worked example: the session after
86. **Birinchi maʼruzada agent bilgan hamma narsa izda yashar va yurish bilan birga yoʻqolar edi. Endi uning bir qismiga yurishdan keyin ham yashashga imkon beramiz. Keling, bitta foydalanuvchini ikki kun davomida kuzatib boraylik. Dushanba kuni foydalanuvchi ish haftasi haqida soʻraydi. Agent bir yuz sakson ikkinchi moddaga tayanib javob beradi va bitta epizodik yozuv yozadi: haftalik soatlar haqida soʻraldi, bir yuz sakson ikkinchi moddaga havola qilindi, javob berildi.**
   *In the first lecture everything the agent knew lived in the trace and died with the run. Now we let some of it outlive the run. Let's follow one user over two days. On Monday the user asks about the working week. The agent answers with Article one hundred eighty-two, and it writes one episodic entry: asked about weekly hours, cited Article one hundred eighty-two, answered.*
   ▸ the Monday window; the entry written to the episodic buffer; question and article id from the recorded run; REC R3 note
87. **Payshanba kuni yangi sessiya boshlanadi, oyna esa boʻsh. Foydalanuvchi soʻraydi: tungi smenada-chi? Bu savoldagi «-chi» qoʻshimchasi model hech narsa eslamaydigan suhbatga ishora qiladi.**
   *On Thursday there is a new session and an empty window. The user asks: and what about the night shift? The word and refers to a conversation the model has no memory of.*
   ▸ the Thursday window, empty; the question in a bubble with 'and' lit
88. **Agent epizodik buferdan shu foydalanuvchiga tegishli yozuvlarni qidiradi, dushanbadagi yozuvni topadi, va endi «-chi» nimaga ishora qilayotganini aniqlay oladi. Bu yozuv boʻlmaganda yagona halol javob shunday boʻlardi: tungi smena nimaga nisbatan?**
   *The agent searches the episodic buffer for this user, recovers Monday's entry, and can now resolve what and points at. Without it, the only honest reply is: the night shift compared with what?*
   ▸ search arrow into the buffer; Monday's entry comes back; the 'compared with what?' reply faded
89. **Endi tuzoqqa eʼtibor beraylik. Oʻsha yozuvda bir yuz sakson ikkinchi moddaga havola qilingani aytilgan. Lekin moddada nima yozilgani aytilmagan. Bu yozuv hodisaning qaydi boʻlib, qonun manbasi emas.**
   *Now the trap. That entry says Article one hundred eighty-two was cited. It does not say what the article says. It is a record of an event, not a source of law.*
   ▸ the entry with its fields; 'cited' lit, 'what it says' absent
90. **Shuning uchun biror chegarani iqtibos qilib keltirishdan oldin agent moddani qaytadan oladi. Xotira unga qayerga qarash kerakligini aytadi, nimani daʼvo qilishni esa hech qachon aytmaydi.**
   *So before quoting a limit, the agent retrieves the article again. The memory tells it where to look, and never what to claim.*
   ▸ memory -> where to look -> fetch_article[182] -> the real text
91. **Keling, toʻxtab oʻylab koʻraylik: dushanbadagi yozuvda faqat qaysi moddaga havola qilingani aytilgan. Payshanbadagi javob esa soatlar sonini aytishi kerak. Bu son qayerdan olinadi?**
   *Let's stop and think: Monday's entry says only which article was cited. Thursday's answer wants to state a number of hours. Where does that number come from?*
   ▸ pause card
92. **Qaytadan olingan moddaning oʻzidan, yozuvdan emas. Yozuv yoʻl koʻrsatadi, daʼvoni esa korpus qiladi.**
   *From the article itself, fetched again, and not from the entry. The entry points, the corpus asserts.*
   ▸ the number 40 traced to Article 182's text in the corpus

### 14-boʻlim · Section 14 — Qidirib topiladigan xotirami yoki oʻqitishda singdirilgan xotirami? · Retrieved memory or trained-in memory?
93. **Modelga biror narsani bildirishning ikkinchi yoʻli ham bor: uni vaznlarga joylash. Qoʻshimcha oʻqitish (fine-tuning) ham xotiraning bir turi, faqat uning narxlar tuzilishi butunlay boshqacha.**
   *There is a second way to make a model know something: put it in the weights. Fine-tuning is memory too, with a very different cost profile.*
   ▸ two cards: retrieved / trained in
94. **Qidirib topiladigan xotira biz omborga yozgan zahotiyoq yangilanadi, va har bir daʼvoni u olingan parchagacha kuzatib borish mumkin. Uning narxi — bitta qidiruv va parcha egallaydigan kontekst tokenlari.**
   *Retrieved memory is updated the instant we write to the store, and every claim can be traced to the passage it came from. It costs a lookup and the context tokens that the passage occupies.*
   ▸ the retrieved card: write -> instantly readable; claim -> passage
95. **Oʻqitish orqali singdirilgan xotira javob hosil qilish paytida qidirib topishni talab qilmaydi, va bilim doim joyida turadi. Lekin uni yangilash uchun yana bir marta oʻqitish kerak, va shundan keyin havola qilsa boʻladigan hech narsa qolmaydi.**
   *Trained-in memory needs no retrieval at inference time, and the knowledge is always there. But updating it means another training run, and afterwards there is nothing to point at.*
   ▸ the trained card: another training run; no pointer
96. **Buning narxini biz allaqachon koʻrganmiz. Birinchi maʼruzada vositasiz model raqamlarni toʻgʻri yozgan, lekin oʻz vaznlaridan olib, bir yuz sakson uchinchi moddaga havola qilgan edi. Korpusni oʻqigan agent esa toʻrt yuz oʻn beshinchi moddaga havola qildi.**
   *We have already met the cost of this. In the first lecture the model without tools wrote the right numbers, but it cited Article one hundred eighty-three, from its own weights. The agent that read the corpus cited Article four hundred fifteen.*
   ▸ the recorded runs: without tools cites Art. 183; with tools cites Art. 415
97. **Bu modul uchun tanlovni loyiha shartlari hal qilib qoʻygan: kurs loyihasi modda identifikatoriga havola qilishi shart. Vaznga esa havola qilib boʻlmaydi.**
   *For this module the choice is settled by the brief: the capstone must cite an article identifier. And we cannot cite a weight.*
   ▸ the citation slot [Art. ?] with a weight icon crossed out
98. **Demak, qoʻshimcha oʻqitish agentga oʻzini qanday tutishni oʻrgatish usuli boʻlsa, qidirib topish uning daʼvo qilishga tayyor boʻlgan har qanday bilimni olish usulidir.**
   *So fine-tuning is how we teach the agent to behave, and retrieval is how it knows anything it is willing to assert.*
   ▸ behave -> fine-tuning; assert -> retrieval

### 15-boʻlim · Section 15 — Nega bu muhim: xotira — boshqa nom ostidagi qidirib topish · Why this matters: memory is retrieval wearing a hat
99. **Xotira oynadan tashqarida yashay boshlagach, «men nimani eslayman?» degan savol «qidiruvim nimani qaytaradi?» degan savolga aylanadi. Bu qidirib topishga bagʻishlangan maʼruzalar javob beradigan savolning xuddi oʻzi.**
   *Once memory lives outside the window, the question what do I remember becomes the question what does my search return. It is the same question the retrieval lectures answer.*
   ▸ memory query -> store -> results
100. **Epizodik bufer — bu hujjatlari bizning oʻz oʻtgan navbatlarimizdan iborat boʻlgan hujjatlar ombori. U boshqa har qanday korpus kabi boʻlaklarga ajratiladi, vektorlarga aylantiriladi va indekslanadi, xuddi beshinchidan yettinchi maʼruzagacha qiladiganimiz kabi.**
   *The episodic buffer is a document store whose documents are our own past turns. It is chunked, embedded and indexed like any other corpus, as we will do in lectures five to seven.*
   ▸ past turns as documents in a store, same pipeline as the corpus
101. **Bu shuni anglatadiki, unutish xatosi va qidirib topish xatosi aslida bitta xato, va ikkalasini bitta oʻlchov ushlaydi: kerakli element eng yuqoridagi key ta natija ichida qaytdimi?**
   *This means that a forgetting bug and a retrieval bug are the same bug, and the same metric catches both: did the right item come back in the top k?*
   ▸ top-k list with the right item present / absent
102. **Bu, shuningdek, nolinchi qismdagi «oʻrtada yoʻqolish» natijasi topilgan moddalarga qanday tegishli boʻlsa, esga olingan xotiralarga ham aynan shunday tegishli ekanini anglatadi. Kerakli xotirani topib, keyin uni promptning oʻrtasiga koʻmib qoʻysak, qidiruv behuda ketadi.**
   *It also means that the lost in the middle result from part zero applies to recalled memories exactly as it does to retrieved articles. Fetching the right memory and then burying it mid-prompt wastes the fetch.*
   ▸ the U curve again, with a recalled memory in the dip
103. **Demak, xotiraning oʻqish tomoni — bu qidirib topish, va uning uchun bizda oʻlchov bor. Yozish tomoni esa qiyinroq.**
   *So the read side of memory is retrieval, and we have a metric for it. The write side is harder.*

### 16-boʻlim · Section 16 — Eng qiyini — yozish siyosati · The hard part is the write policy
104. **Oʻqish — bu oʻlchovi bor qidirib topish masalasi. Yozish esa yaqqol oʻlchovi boʻlmagan, mulohaza bilan qabul qilinadigan qaror, va yomon yozish, yomon oʻqishdan farqli ravishda, oʻchmas oqibat qoldiradi.**
   *Reading is a retrieval problem with a metric. Writing is a judgement call with no obvious metric, and a bad write is permanent in a way a bad read is not.*
   ▸ read / write two columns; metric present / absent
105. **Nega yomon yozish oʻchmas oqibat qoldiradi? Yomon oʻqish bitta javobni buzadi. Yomon yozilgan narsani esa keyingi har bir sessiya qaytadan oʻqiydi.**
   *Why is a bad write permanent? A bad read spoils one answer. A bad write is read again by every later session.*
   ▸ one bad read vs a bad write fanning out to later sessions
106. **Birinchi qoida: sukut boʻyicha unutamiz. Faqat barqaror, qayta hisoblash qimmatga tushadigan, va taxmin qilingan emas, balki aniq aytilgan narsani yozamiz.**
   *The first rule: default to forgetting. We write only what is stable, expensive to recompute, and stated rather than guessed.*
   ▸ three filters: stable, expensive, stated
107. **Ikkinchi qoida: taxminiy xulosani hech qachon fakt sifatida saqlamaymiz. Bitta savoldan chiqarilgan «foydalanuvchi ishlab chiqarishda ishlaydi» degan yozuv keyingi har bir sessiya uchun notoʻgʻri asosga aylanadi, va unga hech narsa hech qachon zid kelmaydi, chunki uni hech narsa qayta tekshirmaydi.**
   *The second rule: never store an inference as a fact. User works in manufacturing, inferred from one question, becomes a false premise for every future session, and nothing will ever contradict it, because nothing re-checks it.*
   ▸ the inferred entry in red; a chain to later sessions
108. **Uchinchi qoida: har bir yozuvning kelib chiqishini qayd etamiz, yaʼni qaysi sessiya, qaysi navbat, va u foydalanuvchidan, vositadan yoki modeldan kelganini.**
   *The third rule: give every entry a provenance. Which session, which turn, and whether it came from the user, from a tool, or from the model.*
   ▸ an entry with its provenance fields: session, turn, source
109. **Sakkizinchi maʼruzada daʼvolarni manbaga olib borish yoki olib bormasligiga qarab baholaymiz. Kelib chiqishi koʻrsatilmagan xotira bu tekshiruvdan hech qachon oʻta olmaydi.**
   *In lecture eight we grade claims by whether they trace to a source. A memory with no provenance can never pass.*
   ▸ an entry without provenance, failing the trace check
110. **Keling, toʻxtab oʻylab koʻraylik: foydalanuvchi tungi ish haqida ikki marta soʻradi. «Foydalanuvchi ishlab chiqarishda ishlaydi» deb yozamizmi? Va biz yozadigan yozuvda nimalar boʻlishi shart?**
   *Let's stop and think: a user asked about night work twice. Do we write user works in manufacturing? And what must an entry we do write contain?*
   ▸ pause card
111. **Taxminiy xulosa yozilmaydi. Nima soʻralganini va qaysi moddalarga havola qilinganini yozishimiz mumkin, va har bir yozuvda uning sessiyasi, navbati va manbasi koʻrsatiladi.**
   *No inference. We may write what was asked and which articles were cited, and every entry carries its session, its turn and its source.*
   ▸ the allowed entry with provenance; the inferred one struck out

### 17-boʻlim · Section 17 — Kurs loyihasida: uchinchi bosqich · In the capstone: Sprint 3
112. **Kurs loyihasida bu maʼruza va keyingisi birgalikda uchinchi bosqichni tashkil qiladi: koʻp navbatli xotira va har bir daʼvoni u havola qilgan moddaga solishtirib tekshiradigan tekshiruvchi yordamchi agent.**
   *In the course project this lecture and the next make up the third sprint: multi-turn memory, and a verifier subagent that checks each claim against the article it cites.*
   ▸ the sprint timeline, sprint 3 highlighted
113. **Birinchi bosqichda agent bir vaqtda bitta savolga javob berardi. Xotira bilan esa u keyingi savolga ham javob bera oladi.**
   *In the first sprint the agent answered one question at a time. With memory it can answer the next question too.*
   ▸ sprint 1: single questions; sprint 3: a chain of questions
114. **Aniqroq aytsak, sessiya jurnalini yuritamiz, nolinchi qismdagi qoidaga koʻra nazorat nuqtalarida xulosalaymiz, va javob berilgan har bir savol uchun bitta epizodik yozuv saqlaymiz: savol, havola qilingan modda identifikatorlari va tekshiruv natijasi.**
   *Concretely: we keep a session log, we summarise at checkpoints by the rule of part zero, and we store one episodic entry per answered question: the question, the article identifiers cited, and a verdict.*
   ▸ an entry with three fields; the question and the article id from the recorded run q1_week; verdict left open; REC R4 note
115. **Bu bizga baholashda nima beradi? Qoʻshimcha savollarga javob berish mumkin boʻladi, tekshiruvchi esa nima daʼvo qilinganining qaydini oladi va daʼvolarni shu qaydga solishtirib tekshiradi.**
   *What it buys us in the evaluation: follow-up questions become answerable, and the verifier gets a record of what was claimed, to check against.*
   ▸ follow-up resolved; the verifier box reading the entry
116. **Nimadan ehtiyot boʻlamiz? Qonunga ishora qilish oʻrniga uni oʻzi daʼvo qiladigan xotira gallyutsinatsiyalar ulushini jimgina oshiradi, va toʻrtinchi bosqichdagi baholash muhiti buni topadi. Bu tasodif emas, balki oldindan koʻzda tutilgan saboq.**
   *What to watch: a memory that asserts law, rather than pointing at it, will quietly raise the hallucination rate, and the harness in the fourth sprint will find it. That is the intended lesson, not an accident.*
   ▸ an asserting memory raising a rate bar; the harness box

## Closing
117. **Mana shu bilan uchinchi maʼruzamizni tugatamiz. Nolinchi qismda koʻrdikki, uzunroq oyna xotira emas, faqat joy beradi: narx baribir kvadrat boʻyicha oʻsadi, eʼtibor baribir oʻrtada pasayadi, sessiya esa baribir tugaydi. Oyna ichida bizda uchta yoʻl bor: kesib tashlash, xulosalash va siqish. Uchalasi ham keshni tahrir nuqtasidan boshlab yoʻqotadi, shuning uchun bu narxni xarajat oshganda emas, oyna tor kelganda toʻlaymiz.**
   *With this we finish our third lecture. In part zero we saw that a longer window buys room, not memory: the cost still grows with the square, attention still sags in the middle, and the session still ends. In the window we have three moves, truncate, summarise and compress, and all three lose the cache from the edit point on, so we pay that price when the window binds, and not when the bill does.*
   ▸ recap rows: window 32,000; 11 vs 62 turns; three ways; checkpoint rule
118. **Birinchi qismda oynadan tashqaridagi uchta omborni koʻrdik: kichik faktlar uchun kalit–qiymat ombori, korpus uchun hujjatlar ombori va sodir boʻlgan narsalar uchun epizodik bufer. MemGPT modelni oʻz xotirasining boshqaruvchisiga aylantiradi, va model ikki daraja orasidagi sahifalashni oddiy vosita chaqiruvlari orqali bajaradi. Va nihoyat, xotira hodisalarni qayd etadi, daʼvolar esa korpusda turadi: ularni bir-biridan ajratib saqlaymiz, aks holda agent oʻzini oʻzi manba qilib keltiradi.**
   *In part one we saw the three stores outside the window: a key-value store for small facts, a document store for the corpus, and an episodic buffer for what happened. MemGPT makes the model its own memory manager, paging between the two tiers with ordinary tool calls. And memory records events while the corpus holds claims: we keep them apart, or the agent will cite itself.*
   ▸ recap rows: three stores; MemGPT; events vs claims
119. **Bu maʼruza uchun oʻqiladigan ishlar: Paker va uning hamkasblarining MemGPT haqidagi ishi hamda Lyu va uning hamkasblarining «oʻrtada yoʻqolish» haqidagi ishi. Keyingi maʼruzada bitta agent yetmay qoladi: vazifani qismlarga ajratish, orkestrator va yordamchi agent andozasi, hamda bir nechta agent bitta xotirani birgalikda ishlatganda xotiraga nima boʻlishi haqida gaplashamiz. Koʻrishguncha!**
   *The reading for this lecture is Packer and colleagues on MemGPT, and Liu and colleagues on lost in the middle. In the next lecture one agent is not enough: task decomposition, the orchestrator and subagent pattern, and what happens to memory when several agents share it. See you!*
   ▸ closing card "Lecture 4" and the reading list
