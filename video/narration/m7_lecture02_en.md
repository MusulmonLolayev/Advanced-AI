# Module 7, Lecture 2 — Calling tools — English narration (draft 1, UK law, for approval)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's decision, 2026-10-17; the
same as Lecture 1, `m7_lecture01_en.md`). The Uzbek version stays on the Labor Code (`m7_lecture02.md`, its own
approval). The lecture, its sections and its line numbers are the same in both, so the scenes are shared.

**The agent on screen is our class agent with `--law uk`** (`agents/class_agent/corpus_uk.py`): the Working Time
Regulations 1998 (WTR) and the National Minimum Wage Act 1998 (NMWA), 118 provisions. Every run shown is a recording in
`agents/class_agent/traces/uk/`; the numbers are in `video/m7/raw/l02_numbers.json` (key `uk`, `m7/capture_l02.py`) and
asserted in `video/m7/test_l02.py` (class `UKLaw`). The narration spells numbers; the screen shows digits.

**What changed from the Uzbek lecture's English gloss** (lines not listed keep the gloss's English):
- 3, 5, 6, 17, 18, 21: the UK provision id (`fetch[WTR 4]`), the UK first search ("maximum weekly working time"), the
  provision wording, and the document list (the two laws, `"WTR"` and `"NMWA"`).
- 25, 30: the document spellings of the two laws; the corpus has one hundred eighteen provisions.
- 43, 46, 50, 52, 54: the UK under-eighteen runs (with and without tools), the two fetches of steps two and three
  (WTR 4, WTR 5A) that were both in the first search result, and the four-step minimum-wage run (the Labor Code's has
  seven).
- 57–59: the example sentence (forty-eight hours) and the real failure reply for a provision that does not exist
  (`fetch[WTR 99]`).
- 81, 88, 89, 92, 96: the one-token illustration and the automaton read a *regulation number* only, to keep the picture
  small (the model has written "eleven": WTR 11 is a real provision); the prose candidate is "Regulation".
- 112–115, 117, 120, 123: the nonexistent regulation ninety-nine, the 118 identifiers of the list, and the no-tools
  citation that exists but does not support the claim: regulation five, paragraph one, repealed (only dots), cited for
  the written opt-out (`traces/uk/q2_under18_notools.json`).

**Voice:** "we", never "you"; only the pause cards address the viewer.

---

## Lecture opening
▸ title card "Module 7 · Lecture 2" → "Calling tools"
0. **Hello, dear friends, and welcome to the second lecture of module seven. In the last lecture we saw what an agent is and how its loop works.**
1. **The first lecture ended on a boundary: the model only writes a request, and our code decides whether to carry it out. Today we look for the exact answer to how that request is written. The lecture has two parts: in part zero we see how a model calls a tool, in part one the structured outputs, that is, the way to make a wrong call impossible.**
   ▸ the Lecture 1 boundary picture: model box → slip → code box → tool

## Part 0 — Function calling
▸ part card "Part 0 · Function calling"

### Section 1 — Why does the model need a schema at all?
2. **First let's recall the first lecture. An agent works inside a loop: the model writes a thought, picks an action, our code carries it out and hands the result back as an observation. The model executes nothing itself; it only writes a request.**
3. **But a request is plain text, and text has to be read. In our class agent the model wrote "action: fetch, regulation four", and our code found it with a regular expression. That works, but only if the model writes the line exactly like that.**
   ▸ agent.py's ACTION line: `^Action:\s*(\w+)\[(.*)\]\s*$`; beside it `fetch[WTR 4]`
4. **In the first lecture we saw two ways this rule breaks. If the model writes a line we cannot read, our code answers "I could not read an action". If it writes an unknown action, it says "unknown action". The error was handled, but a step was lost.**
   ▸ `could not read an action` · `unknown action …` (from `agent.act`, asserted in `test_class_agent.py`)
5. **Now let's picture the case without a schema. The model writes "I should look up the working-time provision." Our code is stuck: which function is that? With what argument? It has to guess.**
   ▸ a prose slip with two red question marks: "which function?" "which argument?"
6. **With a schema the model writes a name and typed arguments: search, query "maximum weekly working time". Our code dispatches on the name. No text is parsed.**
   ▸ the slip becomes `search(query="maximum weekly working time", code="WTR")`; the code box reads the name and routes it
7. **In the run on screen the model writes such a call itself, and we need no regular expression. Which function, which argument: each arrives in its own field.**
   ▸ [recording needed: R1 — the class agent on the first question (`traces/uk/q1_week.json`'s question) with native tool calling; the model's turn shows as a tool call with name and typed arguments, no `Action:` text]
8. **One more important thing: the schema is the model's only documentation. The model reads it not from our program's code but from the prompt, at the moment it runs. If the description is bad, that is a bug, and no compiler will catch it.**
9. **Let's pause for a minute. We pick one of our three actions from the first lecture and describe it in one sentence. The model knows nothing but that sentence. Does it tell the model when to call the tool?**
   ▸ pause card
10. **So a schema turns a request in prose into a name and typed arguments. Now let's see what a schema is made of.**

### Section 2 — Tool schema, JSON Schema, OpenAPI
11. **The first concept is the tool schema. It is a machine-readable declaration of one tool: its name, what it is for, and the shape of its arguments. For our search tool: a query, which is text, and an optional document filter.**
12. **The language that describes the shape of the arguments is JSON Schema. It has a few key words: type, required fields, the list of allowed values, and description. A tool schema is a JSON Schema with a name in front of it, nothing more.**
    ▸ four keys light up one by one: `type` · `required` · `enum` · `description`
13. **The third is OpenAPI. It describes not one tool but a whole service: every endpoint, its parameters and its responses. If our corpus sits behind a service over HTTP, one OpenAPI document generates all the tool schemas mechanically.**
    ▸ one OpenAPI document on the left; three tool schemas fall out of it on the right
14. **In short: when we write everything ourselves, we use JSON Schema. When somebody else has already written the service, there is OpenAPI.**
15. **Let's stop and think: which of these keys tells the model "a call without this argument makes no sense"?**
    ▸ pause card
16. **Now let's see these keys in one real tool, search.**

### Section 3 — The search tool, declared
17. **Let's write out exactly how the model receives the search tool from the first lecture. Its name is search. Its description: full-text search over the legislation corpus, returns provision numbers and matching sentences.**
    ▸ the JSON block builds line by line: `"name": "search"`, then `"description": …`
18. **Then the arguments. The first is the query: type text, description: words expected in the provision text. The second is the document: also text, but only one of the allowed values. Its description: restrict to one document; leave it out to search all.**
    ▸ `"query": {"type": "string", …}` then `"code": {"type": "string", "enum": [… ], …}`
19. **The list of required fields has only the query. So the query is required, and the document is optional.**
    ▸ `"required": ["query"]` lit
20. **What has now become impossible? A call with no query. A number in place of the query. A document that is not on the list. For now only our code checks and rejects these. In the next part the model cannot even write them.**
    ▸ three red ✗ rows: no `query` · `query: 5` · `code` outside the list
21. **One remark: our class agent searched its two laws together, so it has no document argument. The course project will have several documents, so it needs this argument there.**
22. **Let's stop and think ahead: if we add a chapter number to search, what does its schema look like? What type, what description, required or optional?**
    ▸ pause card
23. **The document argument in the schema shows us one more thing: why a list of allowed values beats an ordinary sentence. We see that in the next section.**

### Section 4 — Why an enum beats a sentence
24. **The rule is this: whatever we can move out of prose and into the type, we do not make the model guess.**
25. **What happens if we make the document argument plain text? The model writes one document several ways: "Working Time Regulations", "Working Time Regs", "WTR". Our lookup recognises only one and misses two.**
    ▸ four spellings; one green, three red
26. **With a list of allowed values, only the exact identifiers are legal. In the next part we will see that if we constrain decoding, the model itself cannot even pick any other spelling.**
27. **In the first lecture the rule was: prefer an argument to a new tool. Today's rule is its companion: prefer a list to free text. More generally, we put every closed set we already know into the schema.**
28. **The list has another side: it is also documentation. The model reads from the schema which values exist; it does not have to guess them.**
29. **A typical mistake is to leave the list out of the schema and write "use only one of the following" in the prompt. That is still a request. A list in the schema is a rule.**
    ▸ left: prompt sentence "please use only…" (a request); right: `"enum": […]` (a rule)
30. **Let's pause for a minute. Which of our tools would gain from an argument that is a list? A hint: our two laws have one hundred eighteen provisions.**
    ▸ pause card
31. **We have written the schema. Now the question: how does the model understand a schema, where does it learn to call tools?**

### Section 5 — How does a model learn to call tools?
32. **The question is simple: how does a model call a function it has never seen? There are three routes, in increasing order of how hard they are to set up.**
   ▸ three cards in a row: In the prompt · Fine-tuned · With a retriever
33. **The first route is describing in the prompt. The schemas go into the system prompt, and the model follows them like any instruction. No training at all. These schemas are the fixed part of Lecture 1's cost count: it is sent again on every turn.**
34. **The second route is fine-tuning. In the work called Toolformer, the model is trained on calls it generated itself, and only the calls that improved its own prediction are kept. So the model learns when to call. At run time nothing is described.**
35. **The third route is training around a retriever. In the Gorilla work, the relevant documentation is fetched at call time and put into the prompt. But the model itself is trained with that retriever already in place.**
36. **Let's put the three side by side. The first is easiest, but spends tokens on every turn. The second saves tokens, but a new tool means retraining the model. The third picks up a new document at once, but needs a retriever.**
    ▸ a three-row table: set-up cost · tokens per turn · adding a tool
37. **In our course it is usually the first route: we write the schema ourselves and change it whenever we like.**
38. **Let's stop and think: which route is cheapest for adding a new tool, and which is the most expensive?**
    ▸ pause card
39. **The reason for the third route is interesting: why train together with the retriever? We look at it in detail.**

### Section 6 — Why train around the retriever?
40. **Here is the problem: if we train a model on an API, it memorises it as it stood on training day. APIs change. A version is bumped, an argument is renamed. And the memorised call silently breaks.**
    ▸ the test set's name APIBench shown once; an API signature with an argument renamed: the old call turns red, no error shown
41. **To measure this, the authors of Gorilla built a separate test set (APIBench). It holds a great many calls, and each must be written exactly right.**
42. **The answer: during training we also put the retrieved documentation into the prompt. The model learns to read the document, not to recall it. If the document changes at test time, the model's behaviour changes with it.**
43. **This recalls the conclusion of the first lecture: an agent has to read, not remember. Without tools the model wrote the right numbers, but it cited regulation five, because it wrote from memory. The agent that read cited regulation five A, the young workers' limit.**
   ▸ `traces/uk/q2_under18_notools.json`: [WTR 5(1)] boxed; beside it `traces/uk/q2_under18.json`: [WTR 5A(1)]
44. **The scoring is interesting too. The call the model writes is turned into a syntax tree and compared with the matching sub-tree of the reference. An API that does not exist but looks plausible does not count as "nearly right"; it is wrong.**
45. **The authors showed that their fine-tuned model beats a leading closed model at writing calls to APIs.**
46. **Let's stop and think: if these laws change next year, on which of the three routes does our agent adapt fastest?**
    ▸ pause card
47. **Now to using the tools themselves: do we send several calls one after another or all at once?**

### Section 7 — Parallel or sequential?
48. **Let's recall that the ReAct loop of the first lecture was sequential: one call per turn, then the result, then another turn. Sometimes that is wasteful.**
49. **The test question is: could we write down every argument before seeing any result? If yes, the calls do not depend on each other and fit in one turn.**
    ▸ the Part 0 diagram: sequential row (model → call → model → call) above, parallel fan (one model, three calls, one model) below
50. **Here let's look at our recorded run. In the under-eighteen question, steps two and three were two fetches. Both provisions, regulation four and regulation five A, were already visible in the first search result. They could have been asked for in one turn.**
   ▸ `traces/uk/q2_under18.json`: the step-1 list with WTR 4 and WTR 5A lit; steps 2 and 3 slide together into one turn with two calls
51. **Three calls in sequence make the model re-read the prefix three times; sent together, only once. Let's recall the count from the first lecture: every turn re-reads all the earlier text.**
52. **But parallel calls cannot react to each other. If which provision we need depends on the result of an earlier search, we cannot write it in advance. The usual shape is this: first several calls at once, then one sequential step.**
53. **So sequential is the loop of the first lecture. Parallel is for where the dependence disappears.**
   ▸ [recording needed: R2 — the under-18 question with one search, then the two fetches in one turn, results returned with their call identifiers]
54. **Let's pause for a minute. From our four-step minimum-wage run we pick a pair of steps. Could they be sent in parallel? Does the second search depend on the result of the first?**
   ▸ `traces/uk/q3_min_wage.json` as four tiles; pause card
55. **How the result comes back, we see in the next section.**

### Section 8 — Injecting the result back
56. **The result enters the trace as one more message, tagged with the identifier of the call it answers. When several calls are in flight, that is how the model knows which reply belongs to which request.**
    ▸ two calls with tags; two replies carrying the same tags
57. **We return a value, not a sentence. A structured object like the provision number and text can be checked, indexed and cited. A sentence like "I found that the limit is forty-eight hours" can only be parsed again.**
   ▸ `{"article_id": "WTR 4", "text": "…"}` vs "I found that the limit is forty-eight hours"
58. **The rule from the first lecture applies here too: the result fills the context, and every later turn reads it again. That is why search should return the provision number and the matching sentence, not the whole provision.**
59. **An error is a result too. We saw it in the first lecture: there is no regulation ninety-nine; our agent gets the observation "there is no provision WTR 99" and carries on. If an exception is raised, the run ends. That is why every tool needs a failure reply.**
   ▸ `fetch[WTR 99]` → Observation: there is no provision WTR 99
60. **It helps to make the error structured too: a reply that comes with an error field is recognised by the model as an error, and it decides accordingly.**
    ▸ `{"error": "no results"}`
61. **Let's stop and think: when search finds nothing, what value do we return, and what should the model understand from it?**
    ▸ pause card
62. **And finally, let's talk about what the schema costs.**

### Section 9 — The schema is part of the cache prefix
63. **The tool schemas sit at the very front of every turn's prompt. In the count from the first lecture they are inside the fixed part: for us that part is twelve hundred tokens, and it is paid again on every turn.**
    ▸ the prompt bar of Lecture 1: the fixed block, then one block per step; the schema inside the fixed block
64. **So every extra line in the schema is paid many times over the whole run. That is why we write descriptions short and exact.**
65. **Worse, the schemas are the start of the cached prefix. If we reorder the tools or regenerate the JSON with different whitespace, the cache is invalid from that point on. The whole run goes back to the uncached price. In the first lecture the cached run was five and a half times cheaper; we lose that.**
   ▸ the grey "cached" bar turns white from the first changed byte
66. **In the first sprint of the course project we freeze the schemas before the first evaluation run. If we change them in the middle of a run, the two halves of the run cannot be compared, and it costs noticeably more.**
67. **Let's pause for a minute. If we add a new tool to the schemas, do we put it at the start of the list or at the end? Why?**
    ▸ pause card
68. **With this we finish part zero. A schema turns a request in text into a name and typed arguments, a list of allowed values removes guessing, a model learns to call in three ways, parallel calls save turns where there is no dependence, and the result comes back as a value.**
69. **But everything still depends on the model writing correctly for us. In part one we remove exactly that dependence.**

## Part 1 — Structured outputs
▸ part card "Part 1 · Structured outputs"

### Section 10 — Why isn't "reply in JSON" enough?
70. **The schema tells the model what to write. How exactly does the model do it? Asking "reply in JSON" works most of the time. But "most of the time" is exactly the problem.**
71. **Because a run is not one call but several. If each output is well-formed with some probability, the whole run comes out right with the product of those probabilities. This is exactly the multiplication rule of the reliability count in the first lecture.**
72. **Let's recall: in the first lecture, with each step right ninety-five times in a hundred, after ten steps the whole trajectory was right with probability zero point five nine nine. It is the same for format: even a high probability shrinks fast when multiplied.**
    ▸ the curve p^k from Lecture 1 (0.95, k = 10 marked) relabelled "format correct per output"
73. **Every failure has a price. A retry sends the whole prefix again at the uncached price, and that turn brings no new information.**
74. **The bitterest part is that the run did nothing wrong; it just fell over on formatting.**
75. **Let's stop and think: if format errors pile up, which of the three levers from the first lecture helps first: fewer steps, better steps, or a retry?**
    ▸ pause card
76. **Now let's see how to get rid of this error.**

### Section 11 — Three levels of enforcement
77. **The first level is asking. We write the schema into the prompt and hope. No engineering, but the failure is silent and we do not measure its rate.**
   ▸ three steps of a staircase, the first lit: "Asking"
78. **The second level is validate and retry. We check the output against the schema. If it fails, we hand the validation error back to the agent as an observation and it corrects itself. This recovers, but each time we pay a full extra turn.**
79. **Our class agent is at exactly this level now: an unreadable line gets the observation "I could not read an action".**
    ▸ `could not read an action` from `agent.py`, lit on the staircase's second step
80. **The third level is constraining. We remove the very possibility of picking a wrong token. There is no failure to recover from, so there is no retry either.**
    ▸ [recording needed: R3 — the class agent with the action constrained to a schema-checked object; an unreadable turn can no longer occur]
81. **These levels do not compete; they work together: we constrain the shape, and validate the meaning. No decoder knows whether regulation four exists; only our code can check that.**
82. **Let's stop and think: of a format error and a nonexistent provision number, which does constraining fix, and which needs validation?**
    ▸ pause card
83. **Now let's see how constraining works.**

### Section 12 — Constrained decoding
84. **First a reminder. Before choosing each token, the model computes one score for every token in its vocabulary, and the choice is made from those scores.**
85. **Constrained decoding steps in on those scores. Before choosing, the score of every token that cannot continue a valid output is set to minus infinity. After that it can never be chosen.**
    ▸ a row of token bars; the illegal ones drop to −∞ and vanish
86. **There are three things here. The mask is the vector that says, for each token in the vocabulary, "is it still allowed". It is recomputed at every step, because what is allowed depends on what has already been written.**
87. **The second is the guide: the source the mask is taken from. It can be a regular expression or a grammar. The JSON Schema from part zero is turned into such a guide automatically.**
88. **Now let's follow one token step by step. To keep the picture small, the field holds only the regulation number. The model has written "eleven" and is choosing the next token. The rule: inside a digit string, either another digit or the closing quote.**
   ▸ `{"regulation": "11` and the guide's rule; the five candidates in a table (scores are the slide's illustration; not shown as numbers until a script exists)
89. **There are five candidates: the digit "two", the closing quote, the word "the", the closing curly brace and the word "Regulation". After the mask the first two remain, and the other three become minus infinity.**
    ▸ the table's third column: the last three rows turn −∞; [recording needed: R5 — a short screen recording of this one step]
90. **Choosing now happens among the survivors only. The important point: the model does not become "unlikely" to write prose in the middle of an identifier, it becomes unable to.**
91. **The model itself does not change. This is an intervention at sampling time, on the distribution the model already produced.**
92. **Let's pause for a minute. If we turn the regulation number field into a list of allowed values, which digits would remain after "eleven"?**
    ▸ pause card
93. **But the vocabulary is large. Isn't checking every token at every step expensive?**

### Section 13 — Automata and an index
94. **Willard and Louf answered this question in twenty twenty-three. They saw guided generation as a walk along a finite-state machine. The text written so far is a state, and each token in the vocabulary is either a legal edge out of that state or it is not.**
95. **A finite-state machine is a set of states and the edges that link them. If we know which state we are in, the next steps are fixed.**
96. **Let's look at the diagram: the machine for a regulation number. The first state: nothing written yet. A quote takes us to the second state, a digit to the third. In the third state a digit returns to the same state, and the closing quote leads to the last, accepting state. That is, at least one digit, then we close.**
   ▸ `q0 —"→ q1 —digit→ q2 —"→ q3`, a loop on q2 labelled digit; q3 double-ringed
97. **In the third state the allowed set is the digits and the quote. Every time the machine returns to that state, the set is exactly the same.**
98. **The naive way: at every step we test every token in the vocabulary against the rule. And the vocabulary is very large.**
99. **Their idea: because the allowed set depends only on the state, we compute it once per state in advance and store it as an index. At generation time the mask is a plain lookup.**
100. **Think of the index at the back of a book. To find a word we do not leaf through the whole book; we take the page from the index. This is the same: at each step we do not leaf through the whole vocabulary.**
    ▸ a book index beside a state → set table
101. **As a result the extra time stops growing with the vocabulary, and guided generation runs at nearly the speed of ordinary generation. This idea is implemented in the outlines library.**
102. **Let's stop and think: what is the allowed set in the second state? And in the third? Why do they differ?**
    ▸ pause card
103. **But JSON is not always this simple.**

### Section 14 — Grammars, because JSON is not regular
104. **JSON can nest: curly braces inside curly braces, and square brackets inside those.**
    ▸ `{"a": {"b": [1, 2]}}` with matching brackets joined by arcs
105. **A finite-state machine cannot count. Matching every opened bracket to its partner needs memory. A machine with a fixed number of states has no such memory.**
106. **So the guide is a context-free grammar, and the machine that walks it is a pushdown automaton. It is the same machine plus a stack: the stack remembers which brackets are still open.**
    ▸ the automaton with a stack of open brackets beside it, growing and shrinking as the string is read
107. **The index idea survives intact. The state is now a pair: the machine's state and the top of the stack. The allowed set is again a value looked up from that pair.**
108. **In practice we call this grammar-guided sampling. Several open libraries, for example outlines, take a grammar and give back a mask.**
    ▸ library names on screen: `llama.cpp` (GBNF), `outlines`
109. **Let's stop and think: why can a finite-state machine not check brackets of any depth?**
    ▸ pause card
110. **Now the most important question: what does constraining not fix?**

### Section 15 — What constraining does not buy you
111. **Constrained decoding guarantees the shape, never the truth.**
112. **An example: regulation ninety-nine, and a quote, some sentence. That is flawless JSON, it matches the schema exactly, and it cites a provision that does not exist. Our two laws have only one hundred eighteen provisions.**
   ▸ `{"article_id": "WTR 99", "quote": "…"}` with a green ✓ "valid JSON" and a red ✗ "no such provision"
113. **What can we still push into the type? We turn the provision number field into a list of allowed values made of the identifiers that exist. Now a nonexistent citation can no longer be chosen. This is where the list rule from part zero pays most.**
114. **But there is something no decoder can reach: does the quoted sentence really appear in that provision, and does it support the claim. That is not decoding, it is verification.**
115. **Let's recall the picture from the first lecture. The model without tools wrote the right numbers, but it backed the written opt-out with regulation five, paragraph one. That provision exists. So the list lets this citation through, since it is right in shape and in existence. It just does not support the claim: that paragraph has been repealed, and only dots are left.**
   ▸ `traces/uk/q2_under18_notools.json`: [WTR 5(1)] boxed; the text of WTR 5 beside the claim: paragraph (1) is only dots
116. **This problem returns twice more in the course: as the verifier subagent in the third sprint of the project, and as the groundedness measure in lecture eight.**
117. **Let's pause for a minute. Three citations: the provision does not exist; the provision exists, but the sentence is not in it; the provision and the sentence both exist but do not support the claim. Which does the list catch, and which need verification?**
    ▸ pause card
118. **We put these together in the course project.**

### Section 16 — Structured citations are Sprint 1
119. **The first deliverable of the course project is an agent whose every claim carries a machine-checkable citation. That is a schema, not an instruction in the prompt.**
120. **We constrain the citation object: the claim is text, the quote is text, the provision number is one of the list of all identifiers in the corpus.**
    ▸ `{"claim": string, "quote": string, "article_id": enum [ … ]}`
121. **Then "did it cite something that exists?" stops being a measurement and becomes a guarantee. And our evaluation budget moves to the main question: does the quote support the claim?**
   ▸ [recording needed: R4 — the class agent's final answer as a structured citation object, `article_id` an enum over the 118 provisions]
122. **In twenty twenty-four, Magesh and colleagues found that even commercial legal tools that already use retrieval hallucinate to a serious degree. Shape is the cheap half of this problem. Support is the expensive half.**
123. **Let's pause for a minute. For our under-eighteen question we write the answer object: claim, quote, provision number. Which field do we constrain, and which do we verify?**
    ▸ pause card

## Closing
124. **With this we finish our second lecture. A tool schema turns a request in text into a name and typed arguments, and a list of allowed values removes guessing. A model learns to call from the prompt, from fine-tuning, or from training with a retriever. If calls do not depend on each other, we send them in parallel.**
125. **Constrained decoding makes a wrong token impossible to choose, and an automaton index makes that cheap. But it guarantees the shape, not the truth: we constrain the shape and verify the meaning.**
126. **In the next lecture the trace stops fitting: what the agent remembers when the context window is full, truncation and summarising, and then memory outside the window. See you!**
   ▸ closing card "Lecture 3 · Agent memory"
