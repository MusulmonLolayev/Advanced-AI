# Module 7, Lecture 2 — Vositalarni chaqirish — video narration (draft 1, for approval)

**The English video will have its own narration** (`m7_lecture02_en.md`, on UK law) when this one is approved; the
italic English lines here are a gloss of the Uzbek, for review only. No English file exists yet.

**One video for the lecture**, in two parts like the slides: Part 0 (Funksiyani chaqirish) = sections 1–9, Part 1
(Tuzilgan javoblar) = sections 10–16. A lecture opening, then sixteen sections, each with a short section card
("3-boʻlim · Qidiruv vositasi"). Each section: problem first → concept as the answer → the real agent → a hands-on
pause → the question the next section answers. Built from `agents/lectures/lecture02_function_calling.tex` (Part 0) and
`lecture02_structured_outputs.tex` (Part 1), in their order. Lines 0–1 open from Lecture 1's closing promise.

**The agent on screen is our class agent** (`agents/class_agent/`), the Lecture 1 agent on the real Labor Code of
Uzbekistan (581 articles). Every run quoted is a recording in `agents/class_agent/traces/`, and every fact quoted is
asserted in `test_class_agent.py`. The class agent as recorded writes its action as text (`Action: fetch_article[182]`)
and a regex reads it; native tool calling, parallel calls and a constrained citation have **no recorded run yet** (see
below), so those scenes are narrated in general words and carry a recording-needed visual.

**Recordings needed** (nothing here is invented; each is a new run to record with `agent.py --record`, then assert in
`test_class_agent.py`):
- R1, line 7: the class agent on the first question with a native tool schema: the model's turn is a tool call
  (name + typed arguments), no `Action:` text and no regex. Same question as `traces/q1_week.json`.
- R2, line 53: a parallel run of the under-18 question: after the first search, the two `fetch_article` calls (182
  and 415) issued in one turn, results returned each with its call identifier.
- R3, line 80: the class agent with the shape constrained (the action as a schema-checked object): a run in which an
  unreadable turn can no longer happen.
- R4, line 121: the class agent's final answer as a structured citation object `{claim, quote, article_id}` with
  `article_id` an enum over the 581 article numbers.
- R5, line 89: a short screen recording of one token step under a mask (the masked-token table is on the slide;
  its scores need a script, see the list below).

**Voice:** "we", never "you"; only the pause card says *Videoni toʻxtating*. No Latin letter names in the narration
(the cloned voice blurs them): the screen shows JSON, API, `enum`, `required`, `q0 … q3`; the voice says the term.
Where an English name cannot be avoided (Jeyson, Oupenapi, Toolformer, Gorilla, outlines) it is spelled as spoken and
listed below.

**New terms — please approve or correct** (Lecture 1's terms are reused: agent, vosita, harakat, kuzatuv, traektoriya,
kontekst oynasi, tizim koʻrsatmasi, token, kesh, qidiruv / moddani olish / javob, Mehnat kodeksi, modda, ishonchlilik,
qayta urinish, «Riekt»):

| English | Uzbek (proposed) | note |
|---|---|---|
| function calling / tool calling | funksiyani chaqirish / vositani chaqirish | the model's request to run a tool |
| call (one request) | chaqiruv | |
| tool schema | vosita sxemasi | Lecture 1's closing already says «vositalar sxemasi» |
| JSON | «Jeyson» (spoken) | the screen shows JSON; please say how you pronounce it |
| JSON Schema | Jeyson sxemasi | |
| OpenAPI | «Oupenapi» (spoken) | the screen shows OpenAPI; please say how you pronounce it |
| API | dasturiy interfeys | the voice never says the letters; the screen shows API |
| argument / parameter | argument | |
| required field | majburiy maydon | `required` |
| optional | ixtiyoriy | |
| enum | ruxsat etilgan qiymatlar roʻyxati | `enum`; long, but no English word and no letters; shorter: «qiymatlar roʻyxati» |
| description | tavsif | `description` |
| type | tur | `type` |
| dispatch (on the name) | nomiga qarab kerakli funksiyaga yoʻnaltirish | |
| prompt | prompt | as in Lecture 1's mentions; or «soʻrov matni» if you prefer |
| fine-tuning | maxsus oʻqitish | |
| Toolformer | «Tulformer» (spoken) | name of a paper; please say how you pronounce it |
| Gorilla | Gorilla | name of a paper |
| retriever | qidirib topuvchi | the component that fetches documentation |
| retriever-aware training | qidirib topuvchi bilan birga oʻqitish | |
| AST matching | sintaksis daraxti bilan solishtirish | |
| parallel / sequential calls | parallel / ketma-ket chaqiruvlar | |
| result injection | natijani kontekstga qaytarish | |
| structured output | tuzilgan javob | Lecture 1's closing says «tuzilgan javoblar» |
| validation | tekshirish | |
| retry | qayta urinish | already in Lecture 1 |
| constrained decoding | cheklangan dekodlash | |
| mask | niqob | |
| guide (the rule the mask comes from) | qoida | |
| regular expression | regulyar ifoda | |
| finite-state machine / state | chekli avtomat / holat | |
| index (precomputed lookup) | indeks | the book-index picture |
| context-free grammar | kontekstga bogʻliq boʻlmagan grammatika | |
| pushdown automaton / stack | stekli avtomat / stek | |
| grammar-guided sampling | grammatika bilan boshqariladigan tanlash | |
| outlines (library) | «autlaynz» (spoken) | please say how you pronounce it |
| shape / truth (of an output) | shakl / haqiqat | |
| hallucination | gallyutsinatsiya | |
| verifier | tekshiruvchi | the capstone's Sprint 3 subagent |
| Willard & Louf | Villard va Luf | |
| Magesh et al. | Magesh va hamkasblari | |

**Numbers and their sources** (spoken numbers only; the screen shows digits):

| What is said | Line(s) | Source |
|---|---|---|
| 581 articles (besh yuz sakson bir) | 30 | `agents/class_agent/test_class_agent.py` `test_the_file_is_the_pinned_one` (`len(ARTICLES) == 581`) |
| Article 182 (yuz sakson ikkinchi) | 3, 81, 50 | `traces/q2_under18.json` step 2; `test_facts_the_session_quotes` |
| Articles 182 and 415 in the first search result | 50 | `traces/q2_under18.json` step 1 observation (lists Art. 182 and Art. 415); `test_q2_the_second_lookup_finds_415` |
| Article 183 cited without tools, Article 415 with tools | 43, 115 | `traces/q2_under18_notools.json`, `traces/q2_under18.json`; `test_without_tools_the_citations_are_wrong`; `test_facts_the_session_quotes` (Art. 183 exists and states no hours) |
| Article 1182 does not exist (bir ming bir yuz sakson ikkinchi) | 59 | `test_class_agent.py` `test_fetch` (`fetch_article('1182')` is None; observation 'there is no article 1182') |
| seven steps of the minimum-wage run (yetti qadamli) | 54 | `traces/q3_min_wage.json` (7 steps); `test_q3_says_the_code_has_no_amount` |
| fixed part 1,200 tokens (bir ming ikki yuz) | 63 | `video/m7/raw/l01_numbers.json` `turn_1` = 1200 (`capture_l01.py`, `test_l01.py`) |
| cached run five and a half times cheaper (besh yarim marta) | 65 | `video/m7/raw/l01_numbers.json` `cache_ratio` = 5.5 |
| p = 0.95 per step, ten steps, 0.599 (yuzdan toʻqson besh; nol butun mingdan besh yuz toʻqson toʻqqiz) | 72 | `video/m7/raw/l01_numbers.json` `p_good_k_long` = 0.599 (same wording as `narration/m7_lecture01.md` line 79) |
| article number 999 (toʻqqiz yuz toʻqson toʻqqiz) is not an article | 112 | `corpus.fetch_article('999')` returns None (581 articles, numbered 1–581); no test yet, see below |
| citation years: ikki ming yigirma uchinchi (Willard & Louf), ikki ming yigirma toʻrtinchi (Magesh et al.) | 94, 122 | the slides' reference list (bibliographic facts, not computed) |
| counts of things: three routes, three levels, four spellings, five candidates, three calls (uch, toʻrt, beshta) | 32, 36, 89 | counted directly from the slides' own lists (not measured quantities) |

One gap: the `999` claim has no test. A one-line `assertIsNone(fetch_article('999'))` in `test_class_agent.py` closes it (not added; this task touches only the narration).

**Numbers needing a script** (on the slides, but no script or test computes them yet; **not spoken** anywhere in this
draft, and no visual shows them until a script exists):
- the corpus size of the course project: 25 documents, 7,368 article identifiers (`course-map.md` states 7,368, no test);
- APIBench: 94 TorchHub + 626 TensorHub v2 + 925 HuggingFace = 1,645 calls (Patil et al., arXiv 2305.15334, Fig. 2; the paper also says 696 for TensorHub elsewhere);
- the schema-cost example: a 400-token schema block over 10 steps = 4,000 billed tokens (replaced in the narration by
  Lecture 1's tested fixed part, 1,200 tokens);
- the format-reliability example: q = 0.98, 0.98^10 = 0.82 (replaced in the narration by Lecture 1's tested
  0.95^10 = 0.599);
- the masked-token table: scores −0.4, −1.9, −3.1, −4.0, −4.6 (illustrative; the narration names the candidates only);
- "a vocabulary runs past 100,000 tokens";
- Magesh et al. 17–33 % hallucination rate (a citation; not spoken);
- (fixed 2026-11-12: the Sprint 1 frame now says 5.5 times, as the narration).

Format per line: **UZ** (your voice) · *EN* (English track) · ▸ visual.

---

## Lecture opening
▸ title card "7-modul · 2-maʼruza" → "Vositalarni chaqirish"
0. **Assalomu alaykum, aziz doʻstlar! Yettinchi modulning ikkinchi maʼruzasiga xush kelibsiz. Oʻtgan maʼruzada biz agent nima ekanligi va uning ishlash sikli qanday kechishini koʻrib chiqqan edik.**
   *Hello, dear friends, and welcome to the second lecture of module seven. In the last lecture we saw what an agent is and how its loop works.*
1. **Birinchi maʼruza bir chegara nuqtasida yakunlangan edi: model faqat soʻrov yozadi, uni bajarish yoki bajarmaslikni esa bizning kodimiz hal qiladi. Bugun biz oʻsha soʻrovning aniq qanday yozilishi haqidagi savolga javob izlaymiz. Maʼruza ikki qismdan iborat: nol-qismda modelning vositani (tool) qanday chaqirishini, birinchi qismda esa tuzilmali chiqishlarni (structured outputs) — yaʼni, notoʻgʻri chaqiruv amalga oshirilishining oldini olish usulini koʻrib chiqamiz.**
   *The first lecture ended on a boundary: the model only writes a request, and our code decides whether to carry it out. Today we look for the exact answer to how that request is written. The lecture has two parts: in part zero we see how a model calls a tool, in part one the structured outputs, that is, the way to make a wrong call impossible.*
   ▸ the Lecture 1 boundary picture: model box → slip → code box → tool

## Part 0 — Funksiyani chaqirish
▸ part card "0-qism · Funksiyani chaqirish"

### 1-boʻlim · Section 1 — Nega sxema kerak? · Why does the model need a schema at all?
2. **Avval birinchi maʼruzadan eslab olamiz. Agent sikl ichida ishlaydi: model fikr yozadi, harakat tanlaydi, bizning kodimiz uni bajaradi va natijani kuzatuv sifatida qaytaradi. Model hech narsani oʻzi bajarmaydi, u faqat soʻrov yozadi.**
   *First let's recall the first lecture. An agent works inside a loop: the model writes a thought, picks an action, our code carries it out and hands the result back as an observation. The model executes nothing itself; it only writes a request.*
3. **Soʻrov esa oddiy matn, matnni esa oʻqish kerak. Bizning sinf agentimizda model «harakat: moddani olish, yuz sakson ikki» deb yozardi, kodimiz uni regulyar ifoda bilan topardi. Bu ishlaydi, lekin faqat model satrni aynan shunday yozsa.**
   *But a request is plain text, and text has to be read. In our class agent the model wrote "action: fetch article, one hundred eighty-two", and our code found it with a regular expression. That works, but only if the model writes the line exactly like that.*
   ▸ agent.py's ACTION line: `^Action:\s*(\w+)\[(.*)\]\s*$`; beside it `fetch_article[182]`
4. **Birinchi maʼruzada bu qoidaning buzilgan ikki holatini koʻrdik. Model satrni oʻqib boʻlmaydigan qilib yozsa, kodimiz «harakatni oʻqiy olmadim» deb javob qaytaradi. Nomaʼlum harakat yozsa, «nomaʼlum harakat» deydi. Xato qayta ishlandi, lekin bir qadam yoʻqoldi.**
   *In the first lecture we saw two ways this rule breaks. If the model writes a line we cannot read, our code answers "I could not read an action". If it writes an unknown action, it says "unknown action". The error was handled, but a step was lost.*
   ▸ `could not read an action` · `unknown action …` (from `agent.act`, asserted in `test_class_agent.py`)
5. **Endi sxemasiz holatni tasavvur qilaylik. Model «ish vaqti haqidagi moddani qidirib koʻrishim kerak» deb yozdi. Kodimiz qiynalib qoladi: qaysi funksiya bu? Qanday argument bilan? Taxmin qilishga majbur.**
   *Now let's picture the case without a schema. The model writes "I should look up the working-time article." Our code is stuck: which function is that? With what argument? It has to guess.*
   ▸ a prose slip with two red question marks: "which function?" "which argument?"
6. **Sxema bilan esa model nom va tur jihatidan aniq argumentlarni yozadi: qidiruv, soʻrov — «normal ish vaqti». Kodimiz nomga qarab kerakli funksiyaga yoʻnaltiradi. Hech qanday matn tahlil qilinmaydi.**
   *With a schema the model writes a name and typed arguments: search, query "normal working time". Our code dispatches on the name. No text is parsed.*
   ▸ the slip becomes `search(query="normal working time", code="labor")`; the code box reads the name and routes it
7. **Hozir koʻrgan yurishimizda model bunday chaqiruvni oʻzi yozadi, bizga esa regulyar ifoda kerak emas. Qaysi funksiya, qaysi argument — hammasi alohida maydonda keladi.**
   *In the run on screen the model writes such a call itself, and we need no regular expression. Which function, which argument: each arrives in its own field.*
   ▸ [recording needed: R1 — the class agent on the first question (`traces/q1_week.json`'s question) with native tool calling; the model's turn shows as a tool call with name and typed arguments, no `Action:` text]
8. **Yana bir muhim narsa: sxema modelning yagona hujjati. Model uni dasturimiz kodidan emas, promptdan, ishlash paytida oʻqiydi. Tavsif yomon boʻlsa, bu xato, lekin uni hech qanday kompilyator topmaydi.**
   *One more important thing: the schema is the model's only documentation. The model reads it not from our program's code but from the prompt, at the moment it runs. If the description is bad, that is a bug, and no compiler will catch it.*
9. **Bir daqiqaga toʻxtaymiz. Birinchi maʼruzadagi uchta harakatimizdan bittasini tanlab, uni bitta gap bilan tasvirlaymiz. Model shu gapdan boshqa hech narsani bilmaydi. Shu gapdan u vositani qachon chaqirishni tushunadimi?**
   *Let's pause for a minute. We pick one of our three actions from the first lecture and describe it in one sentence. The model knows nothing but that sentence. Does it tell the model when to call the tool?*
   ▸ pause card
10. **Demak, sxema oddiy matn koʻrinishidagi soʻrovni nom va maʼlum turdagi argumentlarga aylantiradi. Keling, endi sxema nimalardan iborat ekanligini koʻrib chiqaylik.**
    *So a schema turns a request in prose into a name and typed arguments. Now let's see what a schema is made of.*

### 2-boʻlim · Section 2 — Vosita sxemasi, Jeyson sxemasi, Oupenapi · Tool schema, JSON Schema, OpenAPI
11. **Birinchi tushuncha — bu vosita sxemasi (tool schema). Bu bitta vositaga oid, mashina oʻqiy oladigan taʼrif boʻlib, u vositaning nomi, vazifasi hamda argumentlarining tuzilishini oʻz ichiga oladi. Bizning qidiruv vositamiz misolida: matn koʻrinishidagi soʻrov va ixtiyoriy hujjat filtri mavjud.**
    *The first concept is the tool schema. It is a machine-readable declaration of one tool: its name, what it is for, and the shape of its arguments. For our search tool: a query, which is text, and an optional document filter.*
12. **Argumentlar shaklini tavsiflovchi til — bu JSON Schema. U bir nechta asosiy elementlardan iborat: turi (type), majburiy maydonlar, ruxsat etilgan qiymatlar roʻyxati va tavsif. "Asbob sxemasi" (tool schema) — bu shunchaki oldida nomi koʻrsatilgan JSON Schema xolos, boshqa hech narsa emas.**
    *The language that describes the shape of the arguments is JSON Schema. It has a few key words: type, required fields, the list of allowed values, and description. A tool schema is a JSON Schema with a name in front of it, nothing more.*
    ▸ four keys light up one by one: `type` · `required` · `enum` · `description`
13. **Uchinchisi — OpenAPI. U bitta vositani emas, balki butun bir xizmatni: har bir soʻrov nuqtasi (endpoint), uning parametrlari va javoblarini tavsiflaydi. Agar bizning toʻplamimiz (corpus) HTTP orqali ishlaydigan xizmat tarkibida joylashgan boʻlsa, bitta OpenAPI hujjati barcha vositalar uchun sxemalarni avtomatik tarzda yaratib beradi.**
    *The third is OpenAPI. It describes not one tool but a whole service: every endpoint, its parameters and its responses. If our corpus sits behind a service over HTTP, one OpenAPI document generates all the tool schemas mechanically.*
    ▸ one OpenAPI document on the left; three tool schemas fall out of it on the right
14. **Qisqasi: agar hammasini oʻzimiz yozsak, JSON Schemaʼdan foydalanamiz. Agar xizmatni boshqa birov yozib boʻlgan boʻlsa, u holda OpenAPI mavjud.**
    *In short: when we write everything ourselves, we use JSON Schema. When somebody else has already written the service, there is OpenAPI.*
15. **Toʻxtab oʻylaymiz: ushbu kalitlardan qaysi biri modelga «bu argumentsiz chaqiruvning maʼnosi yoʻq» deb aytadi?**
    *Let's stop and think: which of these keys tells the model "a call without this argument makes no sense"?*
    ▸ pause card
16. **Endi bu kalitlarni bitta haqiqiy vositada, qidiruvda koʻramiz.**
    *Now let's see these keys in one real tool, search.*

### 3-boʻlim · Section 3 — Qidiruv vositasi eʼlon qilingan · The search tool, declared
17. **Keling, birinchi maʼruzadagi qidiruv vositasi modelga aynan qanday taqdim etilishini yozib chiqaylik. Uning nomi — `search`. Tavsifi: qonunchilik hujjatlari toʻplami boʻylab toʻliq matnli qidiruvni amalga oshiradi; natijada modda raqamlari va mos keluvchi jumlalarni qaytaradi.**
    *Let's write out exactly how the model receives the search tool from the first lecture. Its name is search. Its description: full-text search over the legislation corpus, returns article numbers and matching sentences.*
    ▸ the JSON block builds line by line: `"name": "search"`, then `"description": …`
18. **Endi esa argumentlar. Birinchisi — `query` (soʻrov): matn turi; tavsifi — modda matnida boʻlishi kutilayotgan soʻzlar. Ikkinchisi — `document` (hujjat): bu ham matn, ammo faqat ruxsat etilgan qiymatlardan biri boʻlishi mumkin. Tavsifi: qidiruvni bitta hujjat bilan cheklaydi; agar koʻrsatilmasa, barcha hujjatlar boʻyicha qidiruv amalga oshiriladi.**
    *Then the arguments. The first is the query: type text, description: words expected in the article text. The second is the document: also text, but only one of the allowed values. Its description: restrict to one document; leave it out to search all.*
    ▸ `"query": {"type": "string", …}` then `"code": {"type": "string", "enum": [… ], …}`
19. **Majburiy maydonlar roʻyxatida faqat soʻrov bor. Yaʼni soʻrov majburiy, hujjat esa ixtiyoriy.**
    *The list of required fields has only the query. So the query is required, and the document is optional.*
    ▸ `"required": ["query"]` lit
20. **Endi nima imkonsiz boʻlib qoldi? Soʻrovsiz murojaat. Soʻrov oʻrniga raqam. Roʻyxatda mavjud boʻlmagan hujjat. Hozircha bularni faqat kodimiz tekshirib, rad etmoqda. Keyingi bosqichda esa modelning oʻzi ham bunday narsalarni yozolmaydigan boʻladi.**
    *What has now become impossible? A call with no query. A number in place of the query. A document that is not on the list. For now only our code checks and rejects these. In the next part the model cannot even write them.*
    ▸ three red ✗ rows: no `query` · `query: 5` · `code` outside the list
21. **Bir narsani aytib oʻtamiz: bizning sinf agentimizda bitta kodeks, yaʼni Mehnat kodeksi bor edi, shuning uchun unda hujjat argumenti yoʻq. Kurs loyihasida bir nechta hujjat boʻladi, shuning uchun u yerda bu argument kerak.**
    *One remark: our class agent had a single code, the Labor Code, so it has no document argument. The course project will have several documents, so it needs this argument there.*
22. **Toʻxtaymiz va oldindan oʻylaymiz: qidiruvga bob raqamini qoʻshsak, uning sxemasi qanday boʻladi? Tur nima, tavsif nima, majburiymi yoki ixtiyoriy?**
    *Let's stop and think ahead: if we add a chapter number to search, what does its schema look like? What type, what description, required or optional?*
    ▸ pause card
23. **Sxemadagi hujjat argumenti bizga yana bir narsani koʻrsatadi: ruxsat etilgan qiymatlar roʻyxati nega oddiy jumladan yaxshi. Buni keyingi boʻlimda koʻramiz.**
    *The document argument in the schema shows us one more thing: why a list of allowed values beats an ordinary sentence. We see that in the next section.*

### 4-boʻlim · Section 4 — Roʻyxat jumladan yaxshi · Why an enum beats a sentence
24. **Qoida shunday: nimani matndan olib turga, yaʼni sxemaga koʻchira olsak, uni modelga taxmin qildirmaymiz.**
    *The rule is this: whatever we can move out of prose and into the type, we do not make the model guess.*
25. **Agar document argumentini oddiy matn qilib qoldirsak, nima boʻladi? Model bitta hujjatning oʻzini toʻrt xil yozadi: «Mehnat kodeksi», «Labor Code», «Labour Code» va qisqartma. Hujjatni izlaydigan kodimiz esa ulardan faqat bittasini taniydi, qolgan uchtasini topa olmaydi.**
    *What happens if we make the document argument plain text? The model writes one document several ways: "Labor Code", "Labour Code", an abbreviation. Our lookup recognises only one and misses two.*
    ▸ four spellings; one green, three red
26. **Ruxsat etilgan qiymatlar roʻyxati boʻlsa, faqat aniq identifikatorlargagina yoʻl qoʻyiladi. Keyingi qismda esa koʻramizki, agar dekodlashni cheklasak, modelning oʻzi boshqa yozilishni hatto tanlay ham olmaydi.**
    *With a list of allowed values, only the exact identifiers are legal. In the next part we will see that if we constrain decoding, the model itself cannot even pick any other spelling.*
27. **Birinchi maʼruzada qoida shunday edi: yangi vosita qoʻshgandan koʻra, argument qoʻshgan maʼqul. Bugungi qoida esa uni toʻldiradi: erkin matndan koʻra roʻyxat maʼqul. Umuman olganda, oldindan biladigan har bir yopiq toʻplamni sxemaga kiritamiz.**
    *In the first lecture the rule was: prefer an argument to a new tool. Today's rule is its companion: prefer a list to free text. More generally, we put every closed set we already know into the schema.*
28. **Roʻyxatning yana bir tomoni bor: u bir vaqtning oʻzida tavsif vazifasini ham bajaradi. Model qaysi qiymatlar borligini sxemaning oʻzidan oʻqiydi, shuning uchun ularni taxmin qilishiga hojat qolmaydi.**
    *The list has another side: it is also documentation. The model reads from the schema which values exist; it does not have to guess them.*
29. **Odatiy xato shundan iborat: roʻyxatni sxemaga kiritmasdan, promptga «faqat quyidagilardan birini ishlat» deb yozib qoʻyish. Bu baribir iltimos boʻlib qoladi. Sxemadagi roʻyxat esa qoidadir.**
    *A typical mistake is to leave the list out of the schema and write "use only one of the following" in the prompt. That is still a request. A list in the schema is a rule.*
    ▸ left: prompt sentence "please use only…" (a request); right: `"enum": […]` (a rule)
30. **Bir daqiqaga toʻxtaymiz. Vositalarimizdan qaysi biriga roʻyxat koʻrinishidagi argument foyda keltirardi? Kichik bir ishora: Mehnat kodeksida besh yuz sakson bir modda bor.**
    *Let's pause for a minute. Which of our tools would gain from an argument that is a list? A hint: the Labor Code has five hundred eighty-one articles.*
    ▸ pause card
31. **Sxemani yozib boʻldik. Endi savol tugʻiladi: model sxemani qanday tushunadi va vositalarni chaqirishni qayerdan oʻrganadi?**
    *We have written the schema. Now the question: how does the model understand a schema, where does it learn to call tools?*

### 5-boʻlim · Section 5 — Model qanday oʻrganadi · How does a model learn to call tools?
32. **Savolimiz oddiy: model hech qachon koʻrmagan funksiyani qanday chaqiradi? Buning uchta yoʻli bor, va biz ularni sozlash qiyinligi ortib boradigan tartibda koʻrib chiqamiz.**
    *The question is simple: how does a model call a function it has never seen? There are three routes, in increasing order of how hard they are to set up.*
    ▸ three cards in a row: Promptda · Maxsus oʻqitilgan · Qidiruvchi bilan
33. **Birinchi yoʻl — promptda tasvirlash. Sxemalar tizim promptiga qoʻyiladi, va model ularga boshqa har qanday koʻrsatma kabi amal qiladi. Bunda hech qanday oʻqitish yoʻq. Bu sxemalar birinchi maʼruzadagi narx hisobining doimiy qismini tashkil qiladi, yaʼni bu qism har bir navbatda qaytadan yuboriladi.**
    *The first route is describing in the prompt. The schemas go into the system prompt, and the model follows them like any instruction. No training at all. These schemas are the fixed part of Lecture 1's cost count: it is sent again on every turn.*
34. **Ikkinchi yoʻl — qoʻshimcha oʻqitish (fine-tuning). Tulformer deb nomlangan ishda model oʻzi hosil qilgan chaqiruvlar ustida oʻqitiladi, bunda faqat modelning oʻz bashoratini yaxshilagan chaqiruvlargina saqlab qolinadi. Shu tariqa model qachon chaqirish kerakligini oʻrganadi. Ishlash paytida esa hech narsa tasvirlanmaydi.**
    *The second route is fine-tuning. In the work called Toolformer, the model is trained on calls it generated itself, and only the calls that improved its own prediction are kept. So the model learns when to call. At run time nothing is described.*
35. **Uchinchi yoʻl — qidirib topuvchi atrofida oʻqitish. Gorilla ishida kerakli hujjat chaqiruv paytida topilib, promptga qoʻyiladi. Biroq modelning oʻzi aynan shu qidirib topuvchi ishlab turgan holda oʻqitiladi.**
    *The third route is training around a retriever. In the Gorilla work, the relevant documentation is fetched at call time and put into the prompt. But the model itself is trained with that retriever already in place.*
36. **Keling, uchalasini yonma-yon qoʻyib koʻraylik. Birinchisi eng oson, lekin har bir navbatda token sarflaydi. Ikkinchisi tokenlarni tejaydi, biroq har bir yangi vosita uchun modelni qayta oʻqitishga toʻgʻri keladi. Uchinchisi yangi hujjatni darhol ishlata oladi, lekin buning uchun qidirib topuvchi kerak.**
    *Let's put the three side by side. The first is easiest, but spends tokens on every turn. The second saves tokens, but a new tool means retraining the model. The third picks up a new document at once, but needs a retriever.*
    ▸ a three-row table: set-up cost · tokens per turn · adding a tool
37. **Bizning kursimizda odatda birinchi yoʻldan foydalanamiz: sxemani oʻzimiz yozamiz va uni xohlagan paytimizda oʻzgartiramiz.**
    *In our course it is usually the first route: we write the schema ourselves and change it whenever we like.*
38. **Keling, toʻxtab oʻylab koʻraylik: yangi vosita qoʻshish uchun qaysi yoʻl eng arzon, qaysi biri esa eng qimmat?**
    *Let's stop and think: which route is cheapest for adding a new tool, and which is the most expensive?*
    ▸ pause card
39. **Uchinchi yoʻlning sababi qiziq: nima uchun modelni qidirib topuvchi bilan birga oʻqitish kerak? Endi buni batafsil koʻrib chiqamiz.**
    *The reason for the third route is interesting: why train together with the retriever? We look at it in detail.*

### 6-boʻlim · Section 6 — Gorilla · Why train around the retriever?
40. **Muammo shundaki, agar modelni biror dasturiy interfeys ustida oʻqitsak, u bu interfeysni oʻqitilgan kunidagi holatida yodlab oladi. Dasturiy interfeyslar esa oʻzgarib turadi: versiya yangilanadi, argumentning nomi oʻzgaradi. Natijada yodlangan chaqiruv jimgina buziladi.**
    *Here is the problem: if we train a model on an API, it memorises it as it stood on training day. APIs change. A version is bumped, an argument is renamed. And the memorised call silently breaks.*
    ▸ the test set's name APIBench shown once; an API signature with an argument renamed: the old call turns red, no error shown
41. **Buni oʻlchash uchun Gorilla mualliflari alohida sinov toʻplamini tuzdilar. Unda juda koʻp chaqiruv bor, va ularning har biri aynan toʻgʻri yozilishi kerak.**
    *To measure this, the authors of Gorilla built a separate test set (APIBench). It holds a great many calls, and each must be written exactly right.*
42. **Yechim shunday: oʻqitish paytida ham topilgan hujjatni promptga qoʻyamiz. Shunda model hujjatni eslab qolishni emas, uni oʻqishni oʻrganadi. Agar sinov paytida hujjat oʻzgarsa, modelning xulq-atvori ham u bilan birga oʻzgaradi.**
    *The answer: during training we also put the retrieved documentation into the prompt. The model learns to read the document, not to recall it. If the document changes at test time, the model's behaviour changes with it.*
43. **Bu bizga birinchi maʼruzaning xulosasini eslatadi: agent eslashi emas, oʻqishi kerak. Vositalarsiz model raqamlarni toʻgʻri yozgan edi, lekin yuz sakson uchinchi moddaga havola qildi, chunki u xotirasidan yozgan edi. Hujjatni oʻqigan agent esa toʻgʻri moddani, yaʼni toʻrt yuz oʻn beshinchi moddani keltirdi.**
    *This recalls the conclusion of the first lecture: an agent has to read, not remember. Without tools the model wrote the right numbers but cited Article one hundred eighty-three, because it wrote from memory. The agent that read cited the right article, four hundred fifteen.*
    ▸ `traces/q2_under18_notools.json`: [Art. 183] boxed; beside it `traces/q2_under18.json`: [Art. 415]
44. **Baholash usuli ham qiziq. Model yozgan chaqiruv sintaksis daraxtiga aylantiriladi va etalon daraxtning unga mos keladigan qism daraxti bilan solishtiriladi. Mavjud boʻlmagan, lekin ishonarli koʻrinadigan dasturiy interfeys «deyarli toʻgʻri» deb hisoblanmaydi, u shunchaki xato.**
    *The scoring is interesting too. The call the model writes is turned into a syntax tree and compared with the matching sub-tree of the reference. An API that does not exist but looks plausible does not count as "nearly right"; it is wrong.*
45. **Mualliflar shuni koʻrsatdilarki, ular qoʻshimcha oʻqitgan model dasturiy interfeyslarga chaqiruv yozishda yetakchi yopiq modeldan ustun keladi.**
    *The authors showed that their fine-tuned model beats a leading closed model at writing calls to APIs.*
46. **Keling, toʻxtab oʻylab koʻraylik: agar Mehnat kodeksi kelgusi yili oʻzgarsa, bu uch yoʻlning qaysi birida agentimiz eng tez moslashadi?**
    *Let's stop and think: if the Labor Code changes next year, on which of the three routes does our agent adapt fastest?*
    ▸ pause card
47. **Endi vositalarning oʻzidan foydalanishga oʻtamiz: bir nechta chaqiruvni birin-ketin yuboramizmi yoki hammasini birdaniga?**
    *Now to using the tools themselves: do we send several calls one after another or all at once?*

### 7-boʻlim · Section 7 — Parallel yoki ketma-ket · Parallel or sequential?
48. **Eslatib oʻtamiz, birinchi maʼruzadagi Riekt sikli ketma-ket ishlar edi: bir navbatda bitta chaqiruv, keyin uning natijasi, keyin esa yana bir navbat. Baʼzan bu behuda sarf boʻladi.**
    *Let's recall that the ReAct loop of the first lecture was sequential: one call per turn, then the result, then another turn. Sometimes that is wasteful.*
49. **Buni bilish uchun oʻzimizga bitta tekshiruv savolini beramiz: birorta natijani koʻrmasdan turib, barcha argumentlarni yozib qoʻya olarmidik? Agar ha boʻlsa, chaqiruvlar bir-biriga bogʻliq emas va ular bitta navbatga sigʻadi.**
    *The test question is: could we write down every argument before seeing any result? If yes, the calls do not depend on each other and fit in one turn.*
    ▸ the Part 0 diagram: sequential row (model → call → model → call) above, parallel fan (one model, three calls, one model) below
50. **Keling, mana bu yerda yozib olingan yurishimizga qaraylik. Oʻn sakkiz yoshgacha boʻlganlar haqidagi savolda ikkinchi va uchinchi qadamlar ikkita moddani olishdan iborat edi. Ikkala modda raqami, yaʼni yuz sakson ikkinchi va toʻrt yuz oʻn beshinchi, birinchi qidiruv natijasidayoq koʻrinib turgan edi. Demak, ularni bitta navbatda soʻrash mumkin edi.**
    *Here let's look at our recorded run. In the under-eighteen question, steps two and three were two article fetches. Both article numbers, one hundred eighty-two and four hundred fifteen, were already visible in the first search result. They could have been asked for in one turn.*
    ▸ `traces/q2_under18.json`: the step-1 list with 182 and 415 lit; steps 2 and 3 slide together into one turn with two calls
51. **Uchta chaqiruv ketma-ket yuborilsa, model prefiksni uch marta qayta oʻqiydi, birgalikda yuborilsa esa faqat bir marta. Birinchi maʼruzadagi hisobni eslaylik: har bir navbat oldingi butun matnni qaytadan oʻqiydi.**
    *Three calls in sequence make the model re-read the prefix three times; sent together, only once. Let's recall the count from the first lecture: every turn re-reads all the earlier text.*
52. **Lekin parallel chaqiruvlar bir-birining natijasiga moslasha olmaydi. Agar qaysi modda kerakligi oldingi qidiruv natijasiga bogʻliq boʻlsa, uni oldindan yozib boʻlmaydi. Odatda shakl mana bunday boʻladi: avval bir nechta chaqiruv birdaniga yuboriladi, keyin esa bitta ketma-ket qadam keladi.**
    *But parallel calls cannot react to each other. If which article we need depends on the result of an earlier search, we cannot write it in advance. The usual shape is this: first several calls at once, then one sequential step.*
53. **Demak, ketma-ket ishlash — bu birinchi maʼruzadagi sikl. Parallel ishlash esa bogʻliqlik yoʻqolgan joylar uchun.**
    *So sequential is the loop of the first lecture. Parallel is for where the dependence disappears.*
    ▸ [recording needed: R2 — the under-18 question with one search, then the two fetches in one turn, results returned with their call identifiers]
54. **Bir daqiqaga toʻxtaymiz. Eng kam ish haqi haqidagi yetti qadamli yurishimizdan bir juft qadamni tanlaymiz. Ularni parallel yuborish mumkinmidi? Ikkinchi qidiruv birinchisining natijasiga bogʻliqmi?**
    *Let's pause for a minute. From our seven-step minimum-wage run we pick a pair of steps. Could they be sent in parallel? Does the second search depend on the result of the first?*
    ▸ `traces/q3_min_wage.json` as seven tiles; pause card
55. **Natija qanday qaytishini esa keyingi boʻlimda koʻramiz.**
    *How the result comes back, we see in the next section.*

### 8-boʻlim · Section 8 — Natijani qaytarish · Injecting the result back
56. **Natija izga yana bitta xabar boʻlib qoʻshiladi, va u oʻzi javob berayotgan chaqiruvning identifikatori bilan belgilanadi. Bir vaqtda bir nechta chaqiruv bajarilayotganda model qaysi javob qaysi soʻrovga tegishli ekanini aynan shu orqali biladi.**
    *The result enters the trace as one more message, tagged with the identifier of the call it answers. When several calls are in flight, that is how the model knows which reply belongs to which request.*
    ▸ two calls with tags; two replies carrying the same tags
57. **Biz jumla emas, qiymat qaytaramiz. Modda raqami va matni kabi tuzilgan obyektni tekshirish, indekslash va unga havola qilish mumkin. «Topdim, chegara qirq soat ekan» kabi jumlani esa faqat qaytadan tahlil qilish mumkin, xolos.**
    *We return a value, not a sentence. A structured object like the article number and text can be checked, indexed and cited. A sentence like "I found that the limit is forty hours" can only be parsed again.*
    ▸ `{"article_id": "182", "text": "…"}` vs "I found that the limit is 40 hours"
58. **Birinchi maʼruzadagi qoida bu yerda ham amal qiladi: natija kontekstni toʻldiradi, va har bir keyingi navbat uni yana oʻqiydi. Shuning uchun search vositasi butun moddani emas, faqat modda raqami va unga mos keladigan jumlani qaytarishi kerak.**
    *The rule from the first lecture applies here too: the result fills the context, and every later turn reads it again. That is why search should return the article number and the matching sentence, not the whole article.*
59. **Xato ham natijadir. Buni birinchi maʼruzada koʻrgan edik: bir ming bir yuz sakson ikkinchi modda mavjud emas, agentimiz «bunday modda yoʻq» degan kuzatuvni oladi va ishini davom ettiradi. Agar istisno yuzaga kelsa, yurish shu yerda tugaydi. Shuning uchun har bir vositada muvaffaqiyatsizlik holati uchun javob boʻlishi kerak.**
    *An error is a result too. We saw it in the first lecture: there is no article one thousand one hundred eighty-two; our agent gets the observation "there is no such article" and carries on. If an exception is raised, the run ends. That is why every tool needs a failure reply.*
    ▸ `fetch_article[1182]` → Observation: there is no article 1182
60. **Xatoni ham tuzilgan koʻrinishda qaytarish foydali: xato maydoni bilan kelgan javobni model xato deb taniydi va shunga qarab qaror qabul qiladi.**
    *It helps to make the error structured too: a reply that comes with an error field is recognised by the model as an error, and it decides accordingly.*
    ▸ `{"error": "no results"}`
61. **Keling, toʻxtab oʻylab koʻraylik: search vositasi hech narsa topmasa, qanday qiymat qaytaramiz, va model undan nimani tushunishi kerak?**
    *Let's stop and think: when search finds nothing, what value do we return, and what should the model understand from it?*
    ▸ pause card
62. **Va nihoyat, sxemaning narxi haqida gaplashaylik.**
    *And finally, let's talk about what the schema costs.*

### 9-boʻlim · Section 9 — Sxema kesh boshida · The schema is part of the cache prefix
63. **Vosita sxemalari har bir navbatdagi promptning eng boshida turadi. Birinchi maʼruzadagi hisobda ular doimiy qismning ichiga kiradi: bizda bu qism bir ming ikki yuz token boʻlib, u har bir navbatda qaytadan toʻlanadi.**
    *The tool schemas sit at the very front of every turn's prompt. In the count from the first lecture they are inside the fixed part: for us that part is twelve hundred tokens, and it is paid again on every turn.*
    ▸ the prompt bar of Lecture 1: the fixed block, then one block per step; the schema inside the fixed block
64. **Demak, sxemadagi har bir ortiqcha satr uchun butun yurish davomida koʻp marta toʻlaymiz. Shuning uchun tavsiflarni qisqa va aniq yozamiz.**
    *So every extra line in the schema is paid many times over the whole run. That is why we write descriptions short and exact.*
65. **Bundan ham yomoni shuki, sxemalar keshlanadigan prefiksning boshlanishi hisoblanadi. Agar vositalar tartibini almashtirsak yoki Jeysonni boshqacha boʻsh joylar bilan qayta hosil qilsak, kesh oʻsha joydan boshlab yaroqsiz boʻlib qoladi. Shunda butun yurish keshsiz narxga qaytadi. Birinchi maʼruzada keshli yurish besh yarim marta arzon edi, biz mana shu yutuqni yoʻqotamiz.**
    *Worse, the schemas are the start of the cached prefix. If we reorder the tools or regenerate the JSON with different whitespace, the cache is invalid from that point on. The whole run goes back to the uncached price. In the first lecture the cached run was five and a half times cheaper; we lose that.*
    ▸ the grey "keshda" bar turns white from the first changed byte
66. **Kurs loyihasining birinchi bosqichida sxemalarni birinchi baholash yurishidan oldin qotirib qoʻyamiz. Agar ularni yurish oʻrtasida oʻzgartirsak, yurishning ikki yarmini bir-biri bilan taqqoslab boʻlmaydi, ustiga-ustak bu sezilarli darajada qimmatga tushadi.**
    *In the first sprint of the course project we freeze the schemas before the first evaluation run. If we change them in the middle of a run, the two halves of the run cannot be compared, and it costs noticeably more.*
67. **Bir daqiqaga toʻxtaymiz. Agar sxemalarga yangi vosita qoʻshsak, uni roʻyxatning boshiga qoʻyamizmi yoki oxiriga? Nima uchun?**
    *Let's pause for a minute. If we add a new tool to the schemas, do we put it at the start of the list or at the end? Why?*
    ▸ pause card
68. **Mana shu bilan nolinchi qismni tugatamiz. Sxema matndagi soʻrovni nom va turi belgilangan argumentlarga aylantiradi, ruxsat etilgan qiymatlar roʻyxati esa taxminni yoʻqotadi. Model chaqirishni uch yoʻl bilan oʻrganadi, bogʻliqlik yoʻq joyda parallel chaqiruvlar navbatlarni tejaydi, natija esa qiymat koʻrinishida qaytadi.**
    *With this we finish part zero. A schema turns a request in text into a name and typed arguments, a list of allowed values removes guessing, a model learns to call in three ways, parallel calls save turns where there is no dependence, and the result comes back as a value.*
69. **Lekin hamma narsa hali ham modelning bizga toʻgʻri yozib berishiga bogʻliq. Birinchi qismda aynan shu bogʻliqlikni olib tashlaymiz.**
    *But everything still depends on the model writing correctly for us. In part one we remove exactly that dependence.*

## Part 1 — Tuzilgan javoblar
▸ part card "1-qism · Tuzilgan javoblar"

### 10-boʻlim · Section 10 — «Jeyson qaytar» nega yetmaydi · Why isn't "reply in JSON" enough?
70. **Sxema modelga nima yozish kerakligini aytadi. Xoʻsh, model buni qanchalik aniq bajaradi? «Javobni Jeyson shaklida ber» deb soʻrash koʻp hollarda ishlaydi. Lekin aynan shu «koʻp hollarda» degani muammoning oʻzi.**
    *The schema tells the model what to write. How exactly does the model do it? Asking "reply in JSON" works most of the time. But "most of the time" is exactly the problem.*
71. **Chunki yurish bitta chaqiruvdan emas, bir nechta chaqiruvdan iborat. Agar har bir chiqish maʼlum bir ehtimollik bilan toʻgʻri shaklda boʻlsa, butun yurish shu ehtimolliklarning koʻpaytmasiga teng ehtimollik bilan toʻgʻri chiqadi. Bu aynan birinchi maʼruzadagi ishonchlilik hisobidagi koʻpaytirish qoidasi.**
    *Because a run is not one call but several. If each output is well-formed with some probability, the whole run comes out right with the product of those probabilities. This is exactly the multiplication rule of the reliability count in the first lecture.*
72. **Eslaylik: birinchi maʼruzada har bir qadam yuzdan toʻqson besh holatda toʻgʻri boʻlganda, oʻn qadamdan keyin butun traektoriya nol butun mingdan besh yuz toʻqson toʻqqiz ehtimollik bilan toʻgʻri edi. Format uchun ham xuddi shunday: hatto yuqori ehtimollik ham koʻpaytirilganda tez kichrayib boradi.**
    *Let's recall: in the first lecture, with each step right ninety-five times in a hundred, after ten steps the whole trajectory was right with probability zero point five nine nine. It is the same for format: even a high probability shrinks fast when multiplied.*
    ▸ the curve p^k from Lecture 1 (0.95, k = 10 marked) relabelled "format correct per output"
73. **Har bir muvaffaqiyatsizlikning oʻz narxi bor. Qayta urinishda butun prefiks keshsiz narxda yana yuboriladi, va bu navbat hech qanday yangi axborot keltirmaydi.**
    *Every failure has a price. A retry sends the whole prefix again at the uncached price, and that turn brings no new information.*
74. **Eng alamlisi shuki, yurish hech qanday notoʻgʻri ish qilmagan, u faqat formatlashda qoqilib yiqildi.**
    *The bitterest part is that the run did nothing wrong; it just fell over on formatting.*
75. **Keling, toʻxtab oʻylab koʻraylik: agar format xatolari toʻplanib borsa, birinchi maʼruzadagi uchta richagdan qaysi biri birinchi navbatda yordam beradi: kamroq qadam, yaxshiroq qadam yoki qayta urinish?**
    *Let's stop and think: if format errors pile up, which of the three levers from the first lecture helps first: fewer steps, better steps, or a retry?*
    ▸ pause card
76. **Xoʻp, endi bu xatodan qanday qutulishni koʻraylik.**
    *Now let's see how to get rid of this error.*

### 11-boʻlim · Section 11 — Uch daraja · Three levels of enforcement
77. **Birinchi daraja — soʻrash. Sxemani promptga yozamiz va yaxshi natijaga umid qilamiz. Bunda hech qanday muhandislik ishi yoʻq, biroq xato jimgina yuz beradi, va biz xatolar ulushini oʻlchamaymiz.**
    *The first level is asking. We write the schema into the prompt and hope. No engineering, but the failure is silent and we do not measure its rate.*
    ▸ three steps of a staircase, the first lit: "Soʻrash"
78. **Ikkinchi daraja — tekshirish va qayta urinish. Chiqishni sxemaga solishtirib tekshiramiz. Agar u tekshiruvdan oʻtmasa, tekshiruv xatosini agentga kuzatuv sifatida qaytaramiz, va agent oʻzini oʻzi tuzatadi. Bu usul xatodan tiklanishga imkon beradi, lekin har safar toʻliq bitta qoʻshimcha navbat uchun toʻlaymiz.**
    *The second level is validate and retry. We check the output against the schema. If it fails, we hand the validation error back to the agent as an observation and it corrects itself. This recovers, but each time we pay a full extra turn.*
79. **Sinf agentimiz hozir aynan shu darajada turibdi: oʻqib boʻlmaydigan satr uchun u «harakatni oʻqiy olmadim» degan kuzatuvni oladi.**
    *Our class agent is at exactly this level now: an unreadable line gets the observation "I could not read an action".*
    ▸ `could not read an action` from `agent.py`, lit on the staircase's second step
80. **Uchinchi daraja — cheklash. Bunda notoʻgʻri tokenni tanlash imkoniyatining oʻzini olib tashlaymiz. Tiklanishni talab qiladigan xato boʻlmagani uchun qayta urinish ham kerak boʻlmaydi.**
    *The third level is constraining. We remove the very possibility of picking a wrong token. There is no failure to recover from, so there is no retry either.*
    ▸ [recording needed: R3 — the class agent with the action constrained to a schema-checked object; an unreadable turn can no longer occur]
81. **Bu darajalar bir-biri bilan raqobatlashmaydi, balki birga ishlaydi: shaklni cheklaymiz, mazmunni esa tekshiramiz. Yuz sakson ikkinchi modda mavjudligini hech qanday dekoder bilmaydi, buni faqat bizning kodimiz tekshira oladi.**
    *These levels do not compete; they work together: we constrain the shape, and validate the meaning. No decoder knows whether Article one hundred eighty-two exists; only our code can check that.*
82. **Keling, toʻxtab oʻylab koʻraylik: format xatosi va mavjud boʻlmagan modda raqami, bularning qaysi birini cheklash tuzatadi, qaysi biri esa tekshirishni talab qiladi?**
    *Let's stop and think: of a format error and a nonexistent article number, which does constraining fix, and which needs validation?*
    ▸ pause card
83. **Xoʻp, endi cheklash qanday ishlashini koʻraylik.**
    *Now let's see how constraining works.*

### 12-boʻlim · Section 12 — Cheklangan dekodlash · Constrained decoding
84. **Avval bir narsani eslab olaylik. Model har bir tokenni tanlashdan oldin lugʻatidagi har bir token uchun bittadan ball hisoblaydi, tanlash esa shu ballar asosida amalga oshiriladi.**
    *First a reminder. Before choosing each token, the model computes one score for every token in its vocabulary, and the choice is made from those scores.*
85. **Cheklangan dekodlash aynan shu ballarga aralashadi. Tanlashdan oldin yaroqli chiqishni davom ettira olmaydigan har bir tokenning balli minus cheksizlikka tenglashtiriladi. Shundan keyin bu token hech qachon tanlanmaydi.**
    *Constrained decoding steps in on those scores. Before choosing, the score of every token that cannot continue a valid output is set to minus infinity. After that it can never be chosen.*
    ▸ a row of token bars; the illegal ones drop to −∞ and vanish
86. **Bu yerda uchta tushuncha bor. Birinchisi niqob: u lugʻatdagi har bir token uchun «u hali ham ruxsat etilganmi» degan savolga javob beradigan vektor. Niqob har bir qadamda qaytadan hisoblanadi, chunki nimaga ruxsat berilishi hozirgacha nima yozilganiga bogʻliq.**
    *There are three things here. The mask is the vector that says, for each token in the vocabulary, "is it still allowed". It is recomputed at every step, because what is allowed depends on what has already been written.*
87. **Ikkinchisi — yoʻnaltiruvchi, yaʼni niqob olinadigan manba. U regulyar ifoda yoki grammatika boʻlishi mumkin. Nolinchi qismdagi Jeyson sxemasi avtomatik ravishda shunday yoʻnaltiruvchiga aylantiriladi.**
    *The second is the guide: the source the mask is taken from. It can be a regular expression or a grammar. The JSON Schema from part zero is turned into such a guide automatically.*
88. **Endi bitta tokenni qadamma-qadam kuzatib boramiz. Model modda identifikatorini «oʻn sakkiz»gacha yozib boʻldi va keyingi tokenni tanlamoqda. Qoida shunday: raqamlar qatori ichida yo yana bitta raqam, yo yopuvchi qoʻshtirnoq kelishi mumkin.**
    *Now let's follow one token step by step. The model has written the article identifier up to "eighteen" and is choosing the next token. The rule: inside a digit string, either another digit or the closing quote.*
    ▸ `{"article_id": "18` and the guide's rule; the five candidates in a table (scores are the slide's illustration; not shown as numbers until a script exists)
89. **Nomzodlar beshta: «ikki» raqami, yopuvchi qoʻshtirnoq, «the» soʻzi, yopuvchi jingalak qavs va «Article» soʻzi. Niqobdan keyin birinchi ikkitasi qoladi, qolgan uchtasi esa minus cheksizlikka aylanadi.**
    *There are five candidates: the digit "two", the closing quote, the word "the", the closing curly brace and the word "Article". After the mask the first two remain, and the other three become minus infinity.*
    ▸ the table's third column: the last three rows turn −∞; [recording needed: R5 — a short screen recording of this one step]
90. **Endi tanlash faqat omon qolganlar orasida boʻladi. Eng muhim nuqta shuki, model identifikator oʻrtasida oddiy matn yozishi «kam ehtimolli» boʻlib qolmaydi, balki u buni umuman qila olmaydigan boʻlib qoladi.**
    *Choosing now happens among the survivors only. The important point: the model does not become "unlikely" to write prose in the middle of an identifier, it becomes unable to.*
91. **Modelning oʻzi oʻzgarmaydi. Bu tanlash paytidagi aralashuv boʻlib, u model allaqachon hosil qilgan taqsimot ustida bajariladi.**
    *The model itself does not change. This is an intervention at sampling time, on the distribution the model already produced.*
92. **Bir daqiqaga toʻxtaymiz. Agar modda raqami maydonini ruxsat etilgan qiymatlar roʻyxatiga aylantirsak, «oʻn sakkiz»dan keyin qaysi raqamlar qoladi?**
    *Let's pause for a minute. If we turn the article number field into a list of allowed values, which digits would remain after "eighteen"?*
    ▸ pause card
93. **Lekin lugʻat katta. Har bir qadamda har bir tokenni tekshirish qimmatga tushmaydimi?**
    *But the vocabulary is large. Isn't checking every token at every step expensive?*

### 13-boʻlim · Section 13 — Avtomat va indeks · Automata and an index
94. **Villard va Luf bu savolga ikki ming yigirma uchinchi yilda javob berdilar. Ular yoʻnaltiriladigan generatsiyani chekli avtomat boʻylab yurish sifatida koʻrdilar. Hozirgacha yozilgan matn bitta holat boʻlib, lugʻatdagi har bir token yo shu holatdan chiqadigan ruxsat etilgan oʻtish boʻladi, yo boʻlmaydi.**
    *Willard and Louf answered this question in twenty twenty-three. They saw guided generation as a walk along a finite-state machine. The text written so far is a state, and each token in the vocabulary is either a legal edge out of that state or it is not.*
95. **Chekli avtomat — bu holatlar toʻplami va ularni bogʻlaydigan oʻtishlar. Agar qaysi holatda turganimizni bilsak, keyingi qadamlar aniq belgilangan boʻladi.**
    *A finite-state machine is a set of states and the edges that link them. If we know which state we are in, the next steps are fixed.*
96. **Keling, chizmaga qaraylik: bu modda identifikatori uchun avtomat. Birinchi holatda hali hech narsa yozilmagan. Qoʻshtirnoq bizni ikkinchi holatga, raqam esa uchinchi holatga olib oʻtadi. Uchinchi holatda raqam yana shu holatning oʻziga qaytaradi, yopuvchi qoʻshtirnoq esa oxirgi, qabul qiluvchi holatga olib boradi. Yaʼni kamida bitta raqam yoziladi, keyin esa qoʻshtirnoqni yopamiz.**
    *Let's look at the diagram: the machine for an article identifier. The first state: nothing written yet. A quote takes us to the second state, a digit to the third. In the third state a digit returns to the same state, and the closing quote leads to the last, accepting state. That is, at least one digit, then we close.*
    ▸ `q0 —"→ q1 —digit→ q2 —"→ q3`, a loop on q2 labelled digit; q3 double-ringed
97. **Uchinchi holatda ruxsat etilgan toʻplam — raqamlar va qoʻshtirnoq. Avtomat shu holatga har safar qaytganida bu toʻplam aynan bir xil boʻladi.**
    *In the third state the allowed set is the digits and the quote. Every time the machine returns to that state, the set is exactly the same.*
98. **Eng sodda yoʻl shunday: har bir qadamda lugʻatdagi har bir tokenning qoidaga mos kelishini tekshiramiz. Lugʻat esa juda katta.**
    *The naive way: at every step we test every token in the vocabulary against the rule. And the vocabulary is very large.*
99. **Ularning gʻoyasi shunday: ruxsat etilgan toʻplam faqat holatga bogʻliq boʻlgani uchun, uni har bir holat uchun oldindan bir marta hisoblab, indeks sifatida saqlab qoʻyamiz. Generatsiya paytida esa niqobni indeksdan oddiygina olamiz.**
    *Their idea: because the allowed set depends only on the state, we compute it once per state in advance and store it as an index. At generation time the mask is a plain lookup.*
100. **Kitobning oxiridagi koʻrsatkichni, yaʼni indeksni tasavvur qilamiz. Biror soʻzni topish uchun butun kitobni varaqlab chiqmaymiz, sahifani koʻrsatkichdan olamiz. Bu yerda ham xuddi shunday: har bir qadamda butun lugʻatni varaqlab chiqmaymiz.**
    *Think of the index at the back of a book. To find a word we do not leaf through the whole book; we take the page from the index. This is the same: at each step we do not leaf through the whole vocabulary.*
    ▸ a book index beside a state → set table
101. **Natijada qoʻshimcha vaqt lugʻat hajmi bilan birga oʻsmaydi, va yoʻnaltiriladigan generatsiya deyarli oddiy generatsiya tezligida ishlaydi. Bu gʻoya autlaynz kutubxonasida amalga oshirilgan.**
    *As a result the extra time stops growing with the vocabulary, and guided generation runs at nearly the speed of ordinary generation. This idea is implemented in the outlines library.*
102. **Keling, toʻxtab oʻylab koʻraylik: ikkinchi holatda ruxsat etilgan toʻplam qanday? Uchinchi holatda-chi? Ular nima uchun farq qiladi?**
    *Let's stop and think: what is the allowed set in the second state? And in the third? Why do they differ?*
    ▸ pause card
103. **Lekin Jeyson har doim ham bunchalik sodda boʻlavermaydi.**
    *But JSON is not always this simple.*

### 14-boʻlim · Section 14 — Grammatika · Grammars, because JSON is not regular
104. **Jeyson ichma-ich joylashishi mumkin: jingalak qavslar ichida yana jingalak qavslar, ularning ichida esa kvadrat qavslar.**
    *JSON can nest: curly braces inside curly braces, and square brackets inside those.*
    ▸ `{"a": {"b": [1, 2]}}` with matching brackets joined by arcs
105. **Chekli avtomat sanay olmaydi. Har bir ochilgan qavsni oʻz jufti bilan moslashtirish uchun xotira kerak. Holatlar soni qatʼiy belgilangan avtomatda esa bunday xotira yoʻq.**
    *A finite-state machine cannot count. Matching every opened bracket to its partner needs memory. A machine with a fixed number of states has no such memory.*
106. **Shuning uchun bu yerda yoʻnaltiruvchi vazifasini kontekstsiz grammatika bajaradi, uni bosib oʻtadigan mashina esa stekli avtomat deb ataladi. Bu xuddi oʻsha avtomatning oʻzi, faqat unga stek qoʻshilgan: stek qaysi qavslar hali ochiq turganini eslab boradi.**
    *So the guide is a context-free grammar, and the machine that walks it is a pushdown automaton. It is the same machine plus a stack: the stack remembers which brackets are still open.*
    ▸ the automaton with a stack of open brackets beside it, growing and shrinking as the string is read
107. **Indeks gʻoyasi toʻlaligicha saqlanib qoladi. Endi holat juftlikdan iborat: avtomatning holati va stekning eng yuqori elementi. Ruxsat etilgan toʻplam yana shu juftlik boʻyicha indeksdan olinadigan qiymat boʻladi.**
    *The index idea survives intact. The state is now a pair: the machine's state and the top of the stack. The allowed set is again a value looked up from that pair.*
108. **Amalda buni grammatika bilan yoʻnaltiriladigan tanlash deb ataymiz. Bir nechta ochiq kutubxona, masalan autlaynz, grammatikani qabul qilib, niqobni qaytaradi.**
    *In practice we call this grammar-guided sampling. Several open libraries, for example outlines, take a grammar and give back a mask.*
    ▸ library names on screen: `llama.cpp` (GBNF), `outlines`
109. **Keling, toʻxtab oʻylab koʻraylik: nima uchun chekli avtomat ixtiyoriy chuqurlikdagi qavslarni tekshira olmaydi?**
    *Let's stop and think: why can a finite-state machine not check brackets of any depth?*
    ▸ pause card
110. **Endi eng muhim savolga oʻtamiz: cheklash nimani tuzatmaydi?**
    *Now the most important question: what does constraining not fix?*

### 15-boʻlim · Section 15 — Cheklash nimani tuzatmaydi · What constraining does not buy you
111. **Cheklangan dekodlash shaklni kafolatlaydi, lekin haqiqatni hech qachon kafolatlamaydi.**
    *Constrained decoding guarantees the shape, never the truth.*
112. **Bir misol: modda raqami toʻqqiz yuz toʻqson toʻqqiz, iqtibos esa qandaydir bir jumla. Bu mutlaqo benuqson Jeyson, u sxemaga toʻliq mos keladi, va shu bilan birga mavjud boʻlmagan moddaga havola qiladi. Mehnat kodeksida esa bor-yoʻgʻi besh yuz sakson bir modda bor.**
    *An example: article number nine hundred ninety-nine, and a quote, some sentence. That is flawless JSON, it matches the schema exactly, and it cites an article that does not exist. The Labor Code has only five hundred eighty-one articles.*
    ▸ `{"article_id": "999", "quote": "…"}` with a green ✓ "valid JSON" and a red ✗ "no such article"
113. **Yana nimani turga, yaʼni sxemaga koʻchira olamiz? Modda raqami maydonini mavjud identifikatorlardan iborat ruxsat etilgan qiymatlar roʻyxatiga aylantiramiz. Endi mavjud boʻlmagan havolani tanlashning iloji qolmaydi. Nolinchi qismdagi roʻyxat qoidasi eng katta foydani aynan shu yerda beradi.**
    *What can we still push into the type? We turn the article number field into a list of allowed values made of the identifiers that exist. Now a nonexistent citation can no longer be chosen. This is where the list rule from part zero pays most.*
114. **Biroq hech qanday dekoder yeta olmaydigan bir narsa bor: keltirilgan jumla haqiqatan ham oʻsha moddada bormi, va u daʼvoni qoʻllab-quvvatlaydimi? Bu endi dekodlash emas, bu tekshirish.**
    *But there is something no decoder can reach: does the quoted sentence really appear in that article, and does it support the claim. That is not decoding, it is verification.*
115. **Birinchi maʼruzadagi manzarani eslaylik. Vositalarsiz model raqamlarni toʻgʻri yozgan, lekin yuz sakson uchinchi moddaga havola qilgan edi. Bu modda mavjud. Demak, roʻyxat bu havolani oʻtkazib yuboradi, chunki u shakl jihatidan ham, mavjudlik jihatidan ham toʻgʻri. U faqat daʼvoni qoʻllab-quvvatlamaydi.**
    *Let's recall the picture from the first lecture. The model without tools wrote the right numbers but cited Article one hundred eighty-three. That article exists. So the list lets this citation through, since it is right in shape and in existence. It just does not support the claim.*
    ▸ `traces/q2_under18_notools.json`: [Art. 183] boxed; Art. 183's text beside the claim: it lists who gets shorter hours, and states no hours
116. **Bu muammo kursda yana ikki marta qaytadi: loyihaning uchinchi bosqichida tekshiruvchi yordamchi agent koʻrinishida, va sakkizinchi maʼruzada manbaga tayanganlik oʻlchovi koʻrinishida.**
    *This problem returns twice more in the course: as the verifier subagent in the third sprint of the project, and as the groundedness measure in lecture eight.*
117. **Bir daqiqaga toʻxtaymiz. Uchta havola bor: birinchisida modda mavjud emas; ikkinchisida modda bor, lekin jumla unda yoʻq; uchinchisida modda ham, jumla ham bor, lekin ular daʼvoni qoʻllab-quvvatlamaydi. Roʻyxat ulardan qaysi birini ushlaydi, qaysilari esa tekshirishni talab qiladi?**
    *Let's pause for a minute. Three citations: the article does not exist; the article exists but the sentence is not in it; the article and the sentence both exist but do not support the claim. Which does the list catch, and which need verification?*
    ▸ pause card
118. **Bularning hammasini kurs loyihasida birlashtiramiz.**
    *We put these together in the course project.*

### 16-boʻlim · Section 16 — Tuzilgan manbalar · Structured citations are Sprint 1
119. **Kurs loyihasida birinchi topshiriladigan ish — bu shunday agentki, uning har bir daʼvosiga mashina tekshira oladigan havola biriktirilgan boʻladi. Bu promptdagi koʻrsatma emas, balki sxema.**
    *The first deliverable of the course project is an agent whose every claim carries a machine-checkable citation. That is a schema, not an instruction in the prompt.*
120. **Havola obyektini cheklaymiz: daʼvo — matn, iqtibos — matn, modda raqami esa korpusdagi barcha identifikatorlar roʻyxatidan bittasi.**
    *We constrain the citation object: the claim is text, the quote is text, the article number is one of the list of all identifiers in the corpus.*
    ▸ `{"claim": string, "quote": string, "article_id": enum [ … ]}`
121. **Shunda «u mavjud narsaga havola qildimi?» degan savol oʻlchov boʻlishdan toʻxtab, kafolatga aylanadi. Baholash byudjetimiz esa asosiy savolga oʻtadi: iqtibos daʼvoni qoʻllab-quvvatlaydimi?**
    *Then "did it cite something that exists?" stops being a measurement and becomes a guarantee. And our evaluation budget moves to the main question: does the quote support the claim?*
    ▸ [recording needed: R4 — the class agent's final answer as a structured citation object, `article_id` an enum over the 581 article numbers]
122. **Ikki ming yigirma toʻrtinchi yilda Magesh va uning hamkasblari shuni aniqladilarki, qidirishdan allaqachon foydalanadigan tijoriy huquqiy vositalar ham jiddiy darajada gallyutsinatsiya qiladi. Shakl — bu muammoning arzon yarmi. Qoʻllab-quvvatlash esa uning qimmat yarmi.**
    *In twenty twenty-four, Magesh and colleagues found that even commercial legal tools that already use retrieval hallucinate to a serious degree. Shape is the cheap half of this problem. Support is the expensive half.*
123. **Bir daqiqaga toʻxtaymiz. Oʻn sakkiz yoshgacha boʻlganlar haqidagi savolimiz uchun javob obyektini yozamiz: daʼvo, iqtibos va modda raqami. Qaysi maydonni cheklaymiz, qaysi birini esa tekshiramiz?**
    *Let's pause for a minute. For our under-eighteen question we write the answer object: claim, quote, article number. Which field do we constrain, and which do we verify?*
    ▸ pause card

## Closing
124. **Mana shu bilan ikkinchi maʼruzamizni tugatamiz. Vosita sxemasi matndagi soʻrovni nom va turi belgilangan argumentlarga aylantiradi, ruxsat etilgan qiymatlar roʻyxati esa taxminni yoʻqotadi. Model chaqirishni promptdan, qoʻshimcha oʻqitishdan yoki qidirib topuvchi bilan birga oʻqitishdan oʻrganadi. Agar chaqiruvlar bir-biriga bogʻliq boʻlmasa, ularni parallel yuboramiz.**
    *With this we finish our second lecture. A tool schema turns a request in text into a name and typed arguments, and a list of allowed values removes guessing. A model learns to call from the prompt, from fine-tuning, or from training with a retriever. If calls do not depend on each other, we send them in parallel.*
125. **Cheklangan dekodlash notoʻgʻri tokenni tanlab boʻlmaydigan qiladi, avtomat indeksi esa buni arzonga tushiradi. Lekin u haqiqatni emas, shaklni kafolatlaydi: shaklni cheklaymiz, mazmunni esa tekshiramiz.**
    *Constrained decoding makes a wrong token impossible to choose, and an automaton index makes that cheap. But it guarantees the shape, not the truth: we constrain the shape and verify the meaning.*
126. **Keyingi maʼruzada iz endi sigʻmay qoladi: kontekst oynasi toʻlganda agent nimani eslab qoladi, qisqartirish va xulosalash qanday ishlaydi, soʻng esa oynadan tashqaridagi xotira haqida gaplashamiz. Koʻrishguncha!**
    *In the next lecture the trace stops fitting: what the agent remembers when the context window is full, truncation and summarising, and then memory outside the window. See you!*
    ▸ closing card "3-maʼruza · Agent xotirasi"

