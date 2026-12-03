# Module 7, Lecture 3 — Memory: in-context memory and external memory — English narration (draft 1, UK law, for approval)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's rule, 2026-10-17, as in
Lecture 1: `m7_lecture01_en.md`). The Uzbek version stays on the Labor Code (`m7_lecture03.md`, its own approval; the italic
English under each Uzbek line there is a gloss of the Uzbek). The lecture, its sections and its line numbers are the same in
both, so the scenes are shared; `m7_lecture03_kit.py` reads this file when the build language is not Uzbek.

**The agent on screen is our class agent with `--law uk`** (two UK laws on work: the Working Time Regulations 1998 and the
National Minimum Wage Act 1998, 118 provisions, `agents/class_agent/corpus_uk.py`, `data/SOURCE_UK.md`). The run shown is the
recording `agents/class_agent/traces/uk/q1_week.json`; the first lecture's two recordings are `traces/uk/q2_under18*.json`. Every
UK number and fact is captured in `video/m7/capture_l03.py` (`uk` block of `m7/raw/l03_numbers.json`) and asserted in
`video/m7/test_l03.py` (class `UKRun`, `UKNarration`).

**What changed from the Labor Code gloss** (every other line keeps the gloss's English, "article" -> "provision" only where
the line speaks of what the agent retrieves):
- 14, 18, 20, 31, 32, 60, 61, 63, 73, 90, 91, 92, 97, 102, 111, 112, 114: "article" -> "provision" (Lecture 1's word for the UK laws).
- 59: the UK run takes five steps, not three: search, fetch regulation four, a blank reply the loop corrected, fetch regulation five A, answer; the answer is the 48-hour average.
- 62, 77, 78: the checkpoint's kept row, and the pause's document, are regulation four and its 48 hours (not Article 182 and forty hours).
- 67: the class agent's corpus is the two UK laws, 118 provisions (not the Labor Code's 581 articles).
- 72: the slide's key-value example is `preferred_language = en`, `jurisdiction = GB` (the Labor Code build shows uz / UZ).
- 86, 89: the Monday entry cites regulations four and five A, the two provisions the UK run cited.
- 96: the first lecture's cost, in the UK recordings: the model without tools cited regulation five, paragraph one, which is repealed; the agent cited only provisions it had opened.
- Line 66 (the course project's 7,368 articles) is about the capstone's own corpus, not the class agent's: unchanged.

**Voice:** "we", never "you"; only the pause card says *Pause the video*.

---

## Lecture opening
▸ title card "Module 7 · Lecture 3" → "Agent memory"
0. **Hello, dear friends, and welcome to the third lecture of module seven. In the last lecture we saw how a model calls a tool: a schema turns a request in text into a name and typed arguments, and constrained decoding fixes the shape of the answer.**
1. **The last lecture ended with a promise: the trace stops fitting. Today we ask what the agent remembers when the context window fills up, and what it remembers when the window is gone. The lecture has two parts: in part zero we keep memory inside the context window, in part one we move it outside.**
   ▸ the Lecture 2 closing card "the trace stops fitting" -> a window box with a trace pressed against its edge -> the two parts as chips: inside the window / outside the window

## Part 0 — In-context memory
▸ part card "Part 0 · In-context memory"

### Section 1 — Why does a longer context not solve memory?
2. **First let's recall where the first lecture ended. The agent's trace is append-only: every thought, action and observation stays in the prompt, and the whole prompt is sent again on every turn. So the scratchpad grows until it presses against the edge of the context window.**
   ▸ a window box; trace blocks pile up turn by turn until they touch the right edge
3. **The obvious fix is a bigger window. It helps, and it settles nothing. There are three reasons, and the first one is cost.**
   ▸ a taller / wider window box; the word cost lit
4. **Recall the bill from the first lecture: for a trajectory of n turns it is n times the fixed part, plus the step size times n times n minus one, over two. Ten turns billed thirty-four thousand five hundred input tokens. Twenty turns billed one hundred nineteen thousand. Twice as long, and three and four-tenths times the bill.**
   ▸ the formula, then two bars (10 turns, 20 turns) with the tested token counts and the ratio
5. **So a bigger window raises the ceiling, but it does not touch the slope. The bill still grows with the square of the length.**
   ▸ the ceiling line moves up; the curve keeps its shape
6. **Recall the cache from the first lecture too: a prefix that repeats byte for byte is billed at the cached rate. Keep that in mind, because every rewrite we meet today breaks it.**
   ▸ the prompt bar with its grey cached prefix, tagged cache
7. **The second reason is that attention is not uniform. The same fact is used less reliably when it sits in the middle of a long prompt than at either end. Liu and colleagues showed this in twenty twenty-three. So a window we fill is not a window we use.**
   ▸ a prompt strip with one fact at the start / middle / end; the middle one fades
8. **The third reason is that finite is still finite. Whatever the size, a long session reaches it. And when the session ends, everything in the window is gone. That is the problem of part one.**
   ▸ the window box fills; then the session end wipes it
9. **So the window is the scarce thing. Let's open it up and look at what actually sits in it.**

### Section 2 — What actually sits in the window
10. **Think of the window as a desk of a fixed size: some instructions pinned to it, papers piling up, and some bare wood left. Let's name these three parts properly.**
   ▸ a desk-shaped window box: pinned note, a pile, an empty area
11. **The window holds three things. The first is the fixed prefix: the system prompt plus the tool schemas. It never changes during a run, so it can be cached byte for byte. In our count it is twelve hundred tokens.**
   ▸ a bar: the fixed prefix block in blue, tagged with the tested 1,200 tokens
12. **The second is the trace: every thought, action and observation so far. It is append-only, and each turn adds a certain number of tokens, which we call a.**
   ▸ green blocks added to the bar, one per turn
13. **The third is the free space: whatever is left. When it reaches zero, the run stops, whatever the agent was in the middle of.**
   ▸ the empty remainder of the bar; at zero a red stop mark
14. **Let's watch one window fill. It holds thirty-two thousand tokens, and in this example the tool returns five full provisions on every turn, about three thousand tokens. At turn one there is only the fixed prefix: three and three-quarters percent of the window. At turn five the window is forty-one and a quarter percent full. At turn eleven it is ninety-seven and a half percent full.**
   ▸ three bars (turn 1, 5, 11) as on the slide; fractions from the numbers file; 'full' marker
15. **Notice the shape. The blue block never moves, and the green one grows by the same step on every turn. All the pressure comes from the trace, none of it from the prefix.**
16. **So the number that decides everything is a, the size of one step. Let's see exactly how many turns a session survives.**
   ▸ the symbol a lit in the bar

### Section 3 — Where the session runs out
17. **Turn t sends the fixed prefix plus t minus one steps. The run survives while that stays at or below thirty-two thousand tokens.**
   ▸ the inequality S + (t-1)a <= 32,000, one term lit at a time
18. **First case: the observations are uncapped, and every tool result is five full provisions, about three thousand tokens. Thirty-two thousand minus twelve hundred leaves thirty thousand eight hundred. Divided by three thousand that is a little over ten, so ten whole steps after the first turn. Eleven turns in all.**
   ▸ the arithmetic, line by line, ending on 11 turns
19. **Turn eleven sends thirty-one thousand two hundred tokens, and it fits. Turn twelve would send thirty-four thousand two hundred, which does not.**
   ▸ a window bar: turn 11 inside, turn 12 overshooting the edge in red
20. **Second case: the observations are capped. The tool returns only the provision number and the matching sentence, five hundred tokens. Thirty thousand eight hundred over five hundred is sixty-one point six, so sixty-one whole steps after the first turn. Sixty-two turns in all.**
   ▸ the same arithmetic with a = 500, ending on 62 turns
21. **Capping the observation bought five and six-tenths times the trajectory length. In the first lecture we recommended the same lever to control the bill. It turns out to be the main lever on length too, and it costs nothing to pull.**
   ▸ two row bars, 11 and 62 turns, the ratio 5.6 between them
22. **Another way to see it: the window use is a straight line in t, but what we pay is the sum of all the sends, which is the area under that line. That is why the length is inversely proportional to the size of a step, halve the step and the length roughly doubles, and the bill is quadratic in the length.**
   ▸ the straight line and the shaded area under it
23. **Let's stop and think: if the observation is capped at a thousand tokens instead, how many turns survive?**
   ▸ pause card
24. **Thirty thousand eight hundred over a thousand is thirty point eight: thirty whole steps after the first turn, so thirty-one turns. Halving the cap from a thousand to five hundred roughly doubles the length.**
   ▸ the answer, 31, placed between 11 and 62

### Section 4 — Why does position in the context matter?
25. **Now the second reason. Liu and colleagues, in twenty twenty-three, took the one passage that answers a question and put it at every possible position in a long prompt. Then they measured whether the answer came out right.**
   ▸ a row of passage slots with one lit passage sliding along
26. **Accuracy is highest when that passage sits at the very start or the very end, and it sags in the middle. This is the lost in the middle effect.**
   ▸ the U-shaped curve drawn from the schematic formula
27. **A note of honesty: the curve on screen is a sketch of the shape those authors report. It is drawn from a simple formula, so nothing about it can be mistaken for their data.**
   ▸ caption: illustrative shape, not their measurement
28. **Here are two curves, one for ten passages and one for twenty. The longer prompt has a lower curve and a deeper dip. The whole curve drops as the prompt grows.**
   ▸ two curves; the ends and the dip marked
29. **So a model advertised with a longer window is not automatically better at using it. Where a fact sits changes whether it is used.**

### Section 5 — Why this matters: ordering is free
30. **Position is something we control. Reordering costs no tokens and no model call, which makes it the cheapest retrieval improvement we have.**
   ▸ a prompt strip; two blocks swap places
31. **The rule: put the retrieved provision next to the question it answers, which in practice means last. We do not bury it under six older observations.**
   ▸ the strip: old observations, then the provision, then the question
32. **Concretely, we move the provision from the front of those six observations to the end. We save no token and we spend no token: only its position changed.**
   ▸ the provision block slides from the front of the six old blocks to the end
33. **But not the prefix. Remember the first lecture: reordering anything near the front invalidates the cache from that byte onward. So the system prompt and the tool schemas stay where they are.**
   ▸ the prefix block locked; the cache-lost mark if it moves
34. **Do these two rules ever collide? They do not. The passage we most want read is the one we just retrieved, and it is already at the end.**
   ▸ the strip with both rules satisfied
35. **So ordering is free, and we use it. But sooner or later the window is nearly full, and then we have to make room.**

### Section 6 — Three ways to make room
36. **When the window is nearly full there are three ways to make room: truncation, summarisation and compression. Each one rewrites the history, and each one has a different cost.**
   ▸ three cards: truncation, summarisation, compression
37. **Truncation drops the oldest turns outright. It costs nothing, and it loses exactly what we dropped, including the fact we will need in two turns.**
   ▸ the oldest blocks fall away; a red mark on the one we need later
38. **Summarisation replaces old turns with a short précis written by the model. It keeps the gist. But it costs an extra model call, and the précis is itself model output, so it can be wrong in ways the original was not.**
   ▸ old blocks -> a model call -> one small block; a warning mark
39. **Compression shrinks the history without a model call. We drop duplicate observations, strip the tool boilerplate, and collapse repeated failed actions into one line: already tried. It is safe, but there is a floor to how much it can win.**
   ▸ duplicate blocks merge; a failed-action line collapses
40. **Which one first? We order them by risk, not by saving: compression first, because it invents nothing; then truncation, which is honest about what is gone; summarisation last.**
   ▸ the three cards re-ordered: compression, truncation, summarisation, with a risk arrow
41. **On our desk: truncation is throwing papers away. Summarisation is writing a note by hand and then throwing the papers away. Compression is only taking out the duplicates and the staples.**
   ▸ the desk picture: three actions on the pile
42. **Let's stop and think: a trace holds the same observation twice, a failed action we have already tried, and one finished sub-question. Which of the three ways fits each?**
   ▸ pause card
43. **The duplicate and the failed action go to compression. The finished sub-question goes to summarisation, if we need its gist later, or to truncation, if we do not.**
   ▸ each item routed to its card
44. **But all three ways rewrite the history, and that has a price we have not counted yet.**

### Section 7 — The cache tax of every rewrite
45. **Recall from the first lecture which tokens are cached: the ones that are identical to the previous turn's prompt, from its very first byte on. All three change the prompt from the edit point onward, and the cache is lost from there on. This is the cost the first lecture deferred.**
   ▸ the prompt bar: blocks before the edit stay grey-cached; from the edit on, the cache-lost mark
46. **Let's count it with our numbers: a fixed part of twelve hundred tokens, five hundred tokens per turn, and the cheap model's off-peak rates. A new token costs fifteen cents per million, a cached one three-tenths of a cent: fifty times less.**
   ▸ the two prices, per million tokens, as numbers beside the words new / cached
47. **Without a rewrite, turn eleven sends six thousand two hundred tokens. Five thousand seven hundred of them are the same as in the last turn, so they are cached; five hundred are new. The turn costs ninety-two millionths of a dollar.**
   ▸ the bar: 5,700 cached + 500 new = 6,200; the price
48. **Now the same turn after a rewrite. Four thousand five hundred tokens of history are compressed into a summary of six hundred. The fixed part sits before the edit point, so its twelve hundred tokens stay cached; the summary and the turn's own five hundred tokens are new, eleven hundred in all. The turn costs one hundred sixty-nine millionths of a dollar.**
   ▸ the bar: the fixed prefix in the cached colour, the summary and the new step in the new-token colour; the price
49. **So the rewrite turn costs about one and eight-tenths times a normal turn. And we kept thirteen percent of what the history said.**
   ▸ the two prices side by side with the ratio; 600 of 4,500 as 13 percent
50. **Both of those are prices worth paying eventually. Neither is worth paying early. That is the next section.**

### Section 8 — When to summarise: the checkpoint rule
51. **Here is the rule: rewrite history when the window binds, not when the bill does.**
   ▸ the rule as one line, window lit, bill struck out
52. **Why? While free space remains, appending is nearly free: the old tokens are a cache hit at three-tenths of a cent per million. Summarising them costs a model call, plus the full rate on everything after. Paying that to save money is backwards.**
   ▸ the two options priced: append (cached) / summarise (call + uncached)
53. **Where? At a natural boundary: a finished sub-task, an answered sub-question. Then the summary has something coherent to compress. Summarising in the middle of a thought produces a précis of half an argument.**
   ▸ the trace with a boundary marker after a finished sub-question; a half-argument crossed out
54. **It is like saving a game: we save at a safe place, not in the middle of a fight.**
   ▸ a save icon at the boundary marker
55. **And what never gets summarised: the system prompt and the tool schemas. They are not history, and they are the only part guaranteed cacheable.**
   ▸ the fixed prefix locked with a padlock mark
56. **Let's stop and think: free space is still large, but the bill is climbing. Do we summarise now?**
   ▸ pause card
57. **No. The window does not bind, appending is nearly free and the cache is working. We wait for the checkpoint: a boundary, with the window running low.**
   ▸ the window with plenty of free space; a tick on wait

### Section 9 — Worked example: summarising at a checkpoint
58. **Let's run the rule on our class agent's task. A user asks about the working-week limit, then keeps going: overtime, night work, rest days, and each answer needs its own retrieval.**
   ▸ four sub-question chips: working week, overtime, night work, rest days
59. **The first question we have already seen in a real run. The agent searched, fetched regulation four, and, after one blank reply that our code corrected, fetched regulation five A and answered: an average of forty-eight hours a week. Five steps, and the provision numbers are in the answer.**
   ▸ the recorded run traces/uk/q1_week.json: its five turns; the answer with [WTR 4]
60. **Suppose the session goes on. By turn ten the trace holds four answered sub-questions and four thousand five hundred tokens of observations, most of them provisions already cited and no longer needed in full.**
   ▸ the trace bar at turn 10: 4,500 tokens of history, four answered chips
61. **The checkpoint is reached: the fourth sub-question is answered, and free space is running low. We compress those four exchanges into six hundred tokens: the questions, the provision numbers cited, and a one-line holding of each.**
   ▸ the four exchanges shrink into one block of 600 tokens
62. **Here is what is kept: regulation four, an average of at most forty-eight hours a week, cited and answered. And here is what is dropped: the full text of regulation four, and the near-miss passages the search also returned.**
   ▸ the kept entry (from the corpus and the recorded run) beside a faded full provision; REC R2 note on the other three rows
63. **The agent can still cite what it has cited. It can no longer quote what it did not keep. That is exactly why the summary must record provision numbers, and not only conclusions.**
   ▸ the cited / quote contrast: tick on cite, cross on quote
64. **That finishes part zero: what sits in the window, how far it goes, how to make room, what it costs, and when to pay. Now we leave the window.**

## Part 1 — External and episodic memory
▸ part card "Part 1 · External and episodic memory"

### Section 10 — Why do we need memory outside the window?
65. **Part zero made the window go further, but it cannot make it survive. Two things still fall off the end.**
   ▸ the window box with two items falling off its right edge
66. **The first is: too big to hold. In the course project the corpus is seven thousand three hundred sixty-eight articles, roughly a million words. It was never going into the prompt, and that is why there is a search tool at all.**
   ▸ the corpus as a stack of articles beside a small window; the count and the word count
67. **Our class agent has a smaller corpus: two UK laws on work, the Working Time Regulations and the National Minimum Wage Act, with one hundred eighteen provisions. The size is different, the reason is the same.**
   ▸ the 118 provisions as a smaller stack, under the two law titles
68. **The second is: longer-lived than the run. When the session ends the window is discarded. Tomorrow's session starts knowing nothing, including what it already told this user yesterday.**
   ▸ two session windows, Monday and Thursday; Monday's wiped
69. **It helps to name the two sides the way we do for people: the window is working memory, the short-term desk, and what lies outside is long-term memory, the archive.**
   ▸ desk (window) and archive (outside) icons
70. **So memory splits in two: what the model can see this turn, and what it can fetch. Everything in this lecture is about moving items between those two.**
   ▸ two zones: see / fetch, with arrows between them

### Section 11 — Three stores outside the window
71. **Outside the window there are three kinds of store, and each is for something different.**
   ▸ three cards: key-value store, document store, episodic buffer
72. **First, the key-value store: small named facts, fetched by key and never searched. In our agent that would be preferred language equals en, and jurisdiction equals GB. It is cheap, exact and tiny.**
   ▸ the two key=value pairs from the slide, in a small table
73. **Second, the document store: the corpus itself, searched by content. Here it is the provisions behind the search tool. Lectures five to seven are entirely about making that fast and accurate.**
   ▸ the provision stack with a search box
74. **Third, the episodic buffer: past turns and past sessions, kept in order and searchable by time or by topic. Here the question would be: what did I already tell this user about working hours?**
   ▸ a timeline of session entries; the question as a query
75. **A quick way to tell the first two apart: if we know the exact name of the thing, it is the key-value store; if we only know what it is about, it is the document store.**
   ▸ name known -> key-value; topic known -> document store
76. **The document store holds things that are true. The episodic buffer holds things that happened. Confusing the two is how an agent ends up citing its own past sentence as law.**
   ▸ true / happened labels on the two stores; a red cross on 'cite memory as law'
77. **Let's stop and think: the user's preferred language, the text of regulation four, and what we answered on Monday. Which store does each belong in?**
   ▸ pause card
78. **The preferred language goes in the key-value store. Regulation four is in the document store. And Monday's answer is an event, so it goes in the episodic buffer.**
   ▸ each item dropped into its store

### Section 12 — MemGPT: the model pages its own memory
79. **Who moves items between the window and the outside? In MemGPT, by Packer and colleagues in twenty twenty-three, the answer is: the model itself.**
   ▸ the MemGPT diagram appears: main context | external context
80. **The analogy is virtual memory in an operating system. The main context is the RAM, and the external context is the disk.**
   ▸ RAM / disk labels beside the two boxes
81. **The main context holds what the model sees this turn: the system instructions, a working context, and a queue of messages together with a summary. The external context holds two searchable parts: recall, the full event log, and archival, the written notes.**
   ▸ the five boxes lit in turn
82. **The twist is who does the paging. It is not the operating system, it is the model, by emitting ordinary tool calls, the same kind of call we met in the last lecture.**
   ▸ a tool call arrow from the model box to the external context
83. **When the window is full, the model pages out: it decides what to evict and writes it outside. When it needs something back, it searches, and the result is paged in.**
   ▸ page out arrow (blue), page in arrow (green)
84. **A memory-pressure warning is inserted into the context when free space runs low. That is the signal, and the decision is the model's.**
   ▸ the warning message inside the main context
85. **Why is this attractive? The model is the only part that knows what the current task needs, so it is the best judge of what to keep in view. Why is it risky? A model that edits its own memory can edit it wrongly, and that is the question of the write policy, which we reach shortly.**
   ▸ two columns: judge of relevance / can write wrongly

### Section 13 — Worked example: the session after
86. **In the first lecture everything the agent knew lived in the trace and died with the run. Now we let some of it outlive the run. Let's follow one user over two days. On Monday the user asks about the working week. The agent answers with regulations four and five A, and it writes one episodic entry: asked about weekly hours, cited regulations four and five A, answered.**
   ▸ the Monday window; the entry written to the episodic buffer; question and provision ids from the recorded run; REC R3 note
87. **On Thursday there is a new session and an empty window. The user asks: and what about the night shift? The word and refers to a conversation the model has no memory of.**
   ▸ the Thursday window, empty; the question in a bubble with 'and' lit
88. **The agent searches the episodic buffer for this user, recovers Monday's entry, and can now resolve what and points at. Without it, the only honest reply is: the night shift compared with what?**
   ▸ search arrow into the buffer; Monday's entry comes back; the 'compared with what?' reply faded
89. **Now the trap. That entry says regulations four and five A were cited. It does not say what they say. It is a record of an event, not a source of law.**
   ▸ the entry with its fields; 'cited' lit, 'what it says' absent
90. **So before quoting a limit, the agent retrieves the provision again. The memory tells it where to look, and never what to claim.**
   ▸ memory -> where to look -> fetch[WTR 4] -> the real text
91. **Let's stop and think: Monday's entry says only which provisions were cited. Thursday's answer wants to state a number of hours. Where does that number come from?**
   ▸ pause card
92. **From the provision itself, fetched again, and not from the entry. The entry points, the corpus asserts.**
   ▸ the number 48 traced to the text of WTR 4 in the corpus

### Section 14 — Retrieved memory or trained-in memory?
93. **There is a second way to make a model know something: put it in the weights. Fine-tuning is memory too, with a very different cost profile.**
   ▸ two cards: retrieved / trained in
94. **Retrieved memory is updated the instant we write to the store, and every claim can be traced to the passage it came from. It costs a lookup and the context tokens that the passage occupies.**
   ▸ the retrieved card: write -> instantly readable; claim -> passage
95. **Trained-in memory needs no retrieval at inference time, and the knowledge is always there. But updating it means another training run, and afterwards there is nothing to point at.**
   ▸ the trained card: another training run; no pointer
96. **We have already met the cost of this. In the first lecture the model without tools wrote the right numbers, but one citation, regulation five, paragraph one, points to a paragraph that has been repealed: it came from the model's own weights. Every citation of the agent that read the provisions is one it had opened.**
   ▸ the recorded runs: without tools cites [WTR 5] (repealed); with tools cites WTR 2, WTR 4, WTR 5A, each one fetched
97. **For this module the choice is settled by the brief: the capstone must cite a provision identifier. And we cannot cite a weight.**
   ▸ the citation slot [WTR ?] with a weight icon crossed out
98. **So fine-tuning is how we teach the agent to behave, and retrieval is how it knows anything it is willing to assert.**
   ▸ behave -> fine-tuning; assert -> retrieval

### Section 15 — Why this matters: memory is retrieval wearing a hat
99. **Once memory lives outside the window, the question what do I remember becomes the question what does my search return. It is the same question the retrieval lectures answer.**
   ▸ memory query -> store -> results
100. **The episodic buffer is a document store whose documents are our own past turns. It is chunked, embedded and indexed like any other corpus, as we will do in lectures five to seven.**
   ▸ past turns as documents in a store, same pipeline as the corpus
101. **This means that a forgetting bug and a retrieval bug are the same bug, and the same metric catches both: did the right item come back in the top k?**
   ▸ top-k list with the right item present / absent
102. **It also means that the lost in the middle result from part zero applies to recalled memories exactly as it does to retrieved provisions. Fetching the right memory and then burying it mid-prompt wastes the fetch.**
   ▸ the U curve again, with a recalled memory in the dip
103. **So the read side of memory is retrieval, and we have a metric for it. The write side is harder.**

### Section 16 — The hard part is the write policy
104. **Reading is a retrieval problem with a metric. Writing is a judgement call with no obvious metric, and a bad write is permanent in a way a bad read is not.**
   ▸ read / write two columns; metric present / absent
105. **Why is a bad write permanent? A bad read spoils one answer. A bad write is read again by every later session.**
   ▸ one bad read vs a bad write fanning out to later sessions
106. **The first rule: default to forgetting. We write only what is stable, expensive to recompute, and stated rather than guessed.**
   ▸ three filters: stable, expensive, stated
107. **The second rule: never store an inference as a fact. User works in manufacturing, inferred from one question, becomes a false premise for every future session, and nothing will ever contradict it, because nothing re-checks it.**
   ▸ the inferred entry in red; a chain to later sessions
108. **The third rule: give every entry a provenance. Which session, which turn, and whether it came from the user, from a tool, or from the model.**
   ▸ an entry with its provenance fields: session, turn, source
109. **In lecture eight we grade claims by whether they trace to a source. A memory with no provenance can never pass.**
   ▸ an entry without provenance, failing the trace check
110. **Let's stop and think: a user asked about night work twice. Do we write user works in manufacturing? And what must an entry we do write contain?**
   ▸ pause card
111. **No inference. We may write what was asked and which provisions were cited, and every entry carries its session, its turn and its source.**
   ▸ the allowed entry with provenance; the inferred one struck out

### Section 17 — In the capstone: Sprint 3
112. **In the course project this lecture and the next make up the third sprint: multi-turn memory, and a verifier subagent that checks each claim against the provision it cites.**
   ▸ the sprint timeline, sprint 3 highlighted
113. **In the first sprint the agent answered one question at a time. With memory it can answer the next question too.**
   ▸ sprint 1: single questions; sprint 3: a chain of questions
114. **Concretely: we keep a session log, we summarise at checkpoints by the rule of part zero, and we store one episodic entry per answered question: the question, the provision identifiers cited, and a verdict.**
   ▸ an entry with three fields; the question and the cited provision ids from the recorded run q1_week; verdict left open; REC R4 note
115. **What it buys us in the evaluation: follow-up questions become answerable, and the verifier gets a record of what was claimed, to check against.**
   ▸ follow-up resolved; the verifier box reading the entry
116. **What to watch: a memory that asserts law, rather than pointing at it, will quietly raise the hallucination rate, and the harness in the fourth sprint will find it. That is the intended lesson, not an accident.**
   ▸ an asserting memory raising a rate bar; the harness box

## Closing
117. **With this we finish our third lecture. In part zero we saw that a longer window buys room, not memory: the cost still grows with the square, attention still sags in the middle, and the session still ends. In the window we have three moves, truncate, summarise and compress, and all three lose the cache from the edit point on, so we pay that price when the window binds, and not when the bill does.**
   ▸ recap rows: window 32,000; 11 vs 62 turns; three ways; checkpoint rule
118. **In part one we saw the three stores outside the window: a key-value store for small facts, a document store for the corpus, and an episodic buffer for what happened. MemGPT makes the model its own memory manager, paging between the two tiers with ordinary tool calls. And memory records events while the corpus holds claims: we keep them apart, or the agent will cite itself.**
   ▸ recap rows: three stores; MemGPT; events vs claims
119. **The reading for this lecture is Packer and colleagues on MemGPT, and Liu and colleagues on lost in the middle. In the next lecture one agent is not enough: task decomposition, the orchestrator and subagent pattern, and what happens to memory when several agents share it. See you!**
   ▸ closing card "Lecture 4" and the reading list
