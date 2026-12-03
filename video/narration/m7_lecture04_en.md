# Module 7, Lecture 4 — Multi-agent orchestration — English narration (stage 1, UK law, for approval)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's decision, 2026-10-17). The Uzbek
version stays on the Labor Code (`m7_lecture04.md`, bilingual, its own approval). The lecture, its sections and its line numbers are
the same in both, so the scenes are shared; only lines 5, 8, 17, 18, 19 and 20 differ (they quote the corpus or the recorded
single run), and "article" reads "provision" throughout.

**The agent on screen is our class agent with `--law uk`** (`agents/class_agent/corpus_uk.py`) on the Working Time Regulations 1998
(WTR) and the National Minimum Wage Act 1998, 118 provisions (`data/SOURCE_UK.md`). What is real on screen: the corpus and the
recorded single-agent run `traces/uk/q1_week.json` (five steps, one of them an empty reply; the first search returned five
candidates, WTR 4 first; cited WTR 4 and WTR 5A). The verifier step of the class agent is not built: everything about the split
carries the grey "recording needed" note or the dashed "illustrative shape" frame. Recordings needed, numbers and their sources:
see the header of `m7_lecture04.md` (R1–R6; every number is asserted in `video/m7/test_l04.py`, captured in
`video/m7/capture_l04.py` → `video/m7/raw/l04_numbers.json`, UK facts under `uk`). The narration spells numbers; the screen shows digits.

**Voice:** "we", never "you"; only the pause cards address the viewer.

---

## Lecture opening
▸ title card "Module 7 · Lecture 4" → "Multi-agent orchestration"
0. **Hello, dear friends, and welcome to the fourth lecture of module seven. In the last lecture we gave our agent memory: a context window that fills up and has to be managed, and three stores outside it, where memory records what happened and the corpus holds what is true.**
1. **The last lecture ended with a promise: one agent is not enough. Today we ask when a second agent is worth having, and the arithmetic of the first lecture will say that it usually is not. The lecture has two parts: in part zero we split the work between an orchestrator and subagents, in part one we look at the frameworks that run such a system and at what happens when a part of it fails.**
   ▸ the Lecture 3 closing card "one agent is not enough" -> one agent box splitting into several -> the two parts as chips: orchestrator and subagents / frameworks and failure recovery

## Part 0 — Orchestrator & Subagents
▸ part card "Part 0 · Orchestrator and subagents"

### Section 1 — Why do we need a second agent?
2. **Our class agent so far is a single loop: one prompt, one trace, one context window. Everything it reads stays in that window, and the last lecture showed what that costs.**
   ▸ one agent box with one growing trace
3. **A tool returns a value. A subagent returns a value and also runs its own loop to get there: it can search twice, notice that the first result was wrong, and try again, and the caller sees none of it.**
   ▸ a tool arrow: question in, value out; a subagent: the same, with a small loop inside the box
4. **The real motive is context, not cleverness. Our drafting step does not need the forty retrieved snippets that produced the citation, only the sentence and the provision identifier. A subagent lets those snippets live and die inside the retriever.**
   ▸ forty snippets inside the retriever box; only a sentence and a provision id leave it
5. **Concretely: checking whether regulation 4 sets an average limit of forty-eight hours needs one provision. Answering what the maximum weekly working time is needs the whole search history. Force both into one trajectory, and the verifier re-reads everything the retriever ever saw.**
   ▸ two needs side by side: one provision / the whole search history; one trajectory carrying both
6. **So the question is never whether more agents would be better. It is this: does the subtask need its own context, and is that worth a second trajectory?**
   ▸ the question as one line, "own context?" lit
7. **Before we weigh it, let's name the pieces precisely.**

### Section 2 — Orchestrator, subagent, delegation
8. **The orchestrator is the agent that owns the task and decides who does the next piece. In our example it is the agent that receives the question about the maximum weekly working time.**
   ▸ definition card 1: orchestrator, with the question slip
9. **A subagent is an agent that another agent invokes, with its own prompt, its own action space and its own trajectory. In our example it is a retriever whose only tool is search.**
   ▸ definition card 2: subagent = prompt + action space + trajectory; the retriever with one tool
10. **Delegation is handing a subtask down together with only the context needed for it. The retriever is sent the question, not the draft.**
   ▸ definition card 3: an arrow down carrying the question only
11. **The handoff is what comes back, and we keep it small and typed: a provision identifier and one sentence, not a transcript.**
   ▸ definition card 4: an arrow up carrying a small typed record, a transcript struck out
12. **From the orchestrator's side a subagent is a tool, one that happens to be expensive and non-deterministic. Let's draw the pattern.**

### Section 3 — The orchestrator and subagent pattern
13. **At the top sits the orchestrator, and under it three subagents: a retriever, a drafter and a verifier.**
   ▸ the slide's diagram: orchestrator over retriever, drafter, verifier
14. **Each subagent has its own down and up. To the retriever we send a question, and it returns a provision and a sentence. To the drafter we send snippets, and it returns a draft with citations. To the verifier we send a draft and a provision, and it returns supported or not.**
   ▸ down / up labels under each box, lit in turn
15. **Each of them runs its own ReAct loop, with its own scratchpad, its own action space, and a context the others never see.**
   ▸ a small loop drawn inside each box
16. **Nothing here is new machinery. Each box is the loop of the first lecture, and the only addition is that one loop can start another. Let's run it on a question we already know.**

### Section 4 — Worked example: retriever, drafter, verifier
17. **The task is the question from the first lecture: what is the maximum weekly working time? Our class agent answered it alone, in five steps, one of them a failed reply, and cited regulations 4 and 5A of the Working Time Regulations. Now we split the same task.**
   ▸ the question slip and the recorded single run q1_week (UK): search, fetch WTR 4, an empty reply, fetch WTR 5A, answer; the real answer with [WTR 4] and [WTR 5A]
18. **The orchestrator needs a grounded sentence, so it delegates retrieval. The retriever runs its own loop: it searches, gets nothing useful, narrows the query and searches again. Then it returns only regulation 4 and one sentence, and its search results are discarded. In our recorded single-agent run the first search returned five candidate provisions, and a retriever would hand back just one.**
   ▸ the real first observation of q1_week (UK): five candidate lines, WTR 4 first; four faded; the handoff card with WTR 4 and the sentence; REC R1 note (the retriever's own loop is not recorded)
19. **Now the orchestrator holds one provision and one sentence, so it delegates drafting. The drafter sees the sentence and nothing else: no search history and no rejected candidates. It returns that working time may not exceed an average of forty-eight hours for each seven days, with the citation to regulation 4.**
   ▸ the drafter box with only the sentence going in; the draft out, in the dashed illustrative frame; REC R2 note
20. **Last, the orchestrator delegates verification. The verifier sees the draft and the text of regulation 4. It does not see the question, and it does not see the drafter's reasoning. It asks one thing: does this provision support this sentence? It returns supported.**
   ▸ the verifier box with draft + the real text of regulation 4 in, "supported" out in the dashed frame; the question and the reasoning crossed out; REC R3 note
21. **The verifier's ignorance is the point. It cannot be talked into agreeing by reasoning it has already read.**
   ▸ the crossed-out reasoning beside the verifier
22. **Let's stop and think: what does each of the three agents see, and what is the one thing the verifier is never shown?**
   ▸ pause card
23. **The retriever sees the question. The drafter sees one sentence. The verifier sees the draft and the provision, and never the reasoning that produced the draft. So the verifier is the only agent whose input contains no step of the argument it judges.**
   ▸ three input cards side by side: question / sentence / draft + provision; the missing reasoning marked
24. **That isolation is useful, but it does not hold for every task. Let's see what splits cleanly and what does not.**

### Section 5 — What splits cleanly, and what does not
25. **The first thing that splits well is independent subtasks. Three provisions to check means three verifier calls that never see each other, so sequential work becomes parallel.**
   ▸ three verifier boxes side by side, each with its own provision, running at once
26. **The second is context that must not leak. A verifier that never sees the reasoning behind a claim performs a different check from one that does. The isolation is the feature.**
   ▸ two verifiers: one with the reasoning (shaded), one without (clean)
27. **The first thing that splits badly is tightly coupled steps. If one subagent must ask another a follow-up, we have not decomposed the task: we have added a protocol to one conversation.**
   ▸ two boxes with questions going back and forth
28. **The second is anything that needs the full history. Summarising a trajectory for a subagent pays to compress context we already had, and it loses detail. We saw the cost of that move in the last lecture.**
   ▸ a full trace squeezed into a summary, with the loss marked
29. **So the test is not whether the skills differ, but whether the context differs. A skill is a prompt away, and context is what costs money.**
   ▸ two words: skills (cheap) / context (money)
30. **Subagents must still pass things to each other. There are two ways to do it.**

### Section 6 — Two ways to pass messages
31. **The first is shared state: one state object, and every agent reads and writes the same object. It is easy to write and easy to debug.**
   ▸ the slide's left picture: one state object with three agents A, B, C around it
32. **But it destroys the isolation that made subagents worth having, because every agent can now read what every other agent wrote. It is also the question the last lecture left open: what happens to memory when several agents share it. With shared state, all of them see all of it.**
   ▸ the state object with every agent's context leaking into every other's
33. **The second is structured messages: A sends a message to B, and B sends one to C. Each agent sees only what it was sent.**
   ▸ the slide's right picture: A to B to C along arrows labelled message
34. **This preserves the isolation, but it forces us to define, up front, exactly what each agent is allowed to know.**
   ▸ a message as a typed record with named fields
35. **In our design the handoffs are messages: a question goes down, and a provision and a sentence come back up. Now the harder question: does the split pay?**

### Section 7 — What does a subagent cost?
36. **Recall the bill from the first lecture: one trajectory of n steps is billed n times the fixed part, plus the step size times n times n minus one, over two. Splitting attacks the quadratic term, because three short trajectories each re-read far less than one long one.**
   ▸ the formula, the quadratic term lit
37. **Let's compare a single agent that takes twelve steps with an orchestrator and three subagents of four steps each. The fixed part is twelve hundred tokens, a step adds five hundred, and a subagent's summary back to the orchestrator is larger, eight hundred.**
   ▸ the two designs side by side with their parameters; the slide's model, not a measured run; REC R4 note
38. **The single agent: twelve times twelve hundred is fourteen thousand four hundred, and five hundred times sixty-six is thirty-three thousand. Together that is forty-seven thousand four hundred input tokens.**
   ▸ the arithmetic rows, ending on 47,400
39. **Each subagent bills four times twelve hundred plus five hundred times six, which is seventy-eight hundred. Three of them make twenty-three thousand four hundred. The orchestrator takes four turns, with a step of eight hundred, and bills ninety-six hundred. The total is thirty-three thousand.**
   ▸ the arithmetic rows: subagent 7,800; three of them 23,400; orchestrator 9,600; total 33,000
40. **That is thirty percent fewer tokens. On raw token count the multi-agent design wins, and this is exactly the argument people usually stop at.**
   ▸ two bars, 47,400 and 33,000, the 30 percent gap
41. **But the bill is not the token count. The first lecture said that almost all of a trajectory's tokens are a cache hit, and a cache hit costs very little. So the real question is which design has more of them.**

### Section 8 — Why prefix caching inverts the answer
42. **Recall the prices: a cached token costs three-tenths of a cent per million, a new one fifteen cents, fifty times as much. Only the first turn of a given prefix pays the full price.**
   ▸ the two prices from the data, the ratio 50
43. **A subagent has its own system prompt, so it has its own prefix, and its cache starts cold. Four agents mean four cold starts instead of one.**
   ▸ four prefix blocks, each with a cold start mark, against one
44. **Count it token by token. The single agent pays the first twelve hundred tokens at the full rate, and then five hundred new tokens on each of eleven turns: six thousand seven hundred at the full rate, and forty thousand seven hundred as cache hits.**
   ▸ the single agent's bar: full-rate part red, cached part grey; 6,700 and 40,700
45. **Each subagent pays twelve hundred plus three steps of five hundred, which is twenty-seven hundred at the full rate. Three subagents make eighty-one hundred. The orchestrator pays twelve hundred plus three steps of eight hundred, thirty-six hundred. The total is eleven thousand seven hundred at the full rate, and only twenty-one thousand three hundred as cache hits.**
   ▸ the split design's bar: 11,700 red, 21,300 grey, with each agent's block
46. **Let's stop and think: with these counts and these prices, which design is cheaper, and by how much?**
   ▸ pause card
47. **The single agent costs about eleven hundredths of a cent, and the split design about eighteen hundredths of a cent. That is one and six-tenths times the bill, for fewer tokens. Across a five-hundred-query evaluation it is fifty-six cents against ninety-one cents.**
   ▸ the cost table: $0.00113 and $0.00182 per trajectory; $0.56 and $0.91 for 500 queries; ratio 1.6
48. **Caching rewards long identical prefixes, and splitting the work is precisely what destroys them. It is the same lesson as the last lecture: whatever breaks the cached prefix costs us.**
   ▸ the long shared prefix against four short ones

### Section 9 — More agents means more steps
49. **The first lecture also gave us reliability: a trajectory of k steps succeeds with probability p to the power k, if the steps are independent. Delegation does not remove steps. It adds them, because the orchestrator's own turns are steps too.**
   ▸ the formula p^k; the orchestrator's turns as extra blocks
50. **In our split, twelve subagent steps plus four orchestrator turns make sixteen steps, not twelve. At p equal to zero point nine five, that takes us from zero point five four to zero point four four.**
   ▸ two bars: twelve steps 0.54, sixteen steps 0.44
51. **So on the two measures we can compute, the cost under caching and the reliability, the multi-agent version is worse on both. That should be our default expectation, not a surprise.**
   ▸ two rows, both marked worse
52. **This has also been measured, not only argued. Dylan and colleagues, in twenty twenty-six, held the number of model calls fixed, which is the comparison most papers skip. On ALFWorld an evolved planner, executor and critic team was no better than a single agent: zero point seven six nine against zero point seven five four, with p equal to zero point eight, and one and eight-tenths times the calls.**
   ▸ the paper's two numbers as bars, p value, the call ratio; cited from the slide, not recomputed
53. **Unless a subagent does something a step cannot: it catches an error. A verifier is not another step in the chain. It is a step that can reject the previous one.**

### Section 10 — When is a second agent worth it?
54. **Suppose the drafter is right eighty percent of the time, and a verifier catches a bad draft ninety percent of the time, after which one retry is right eighty percent of the time. Then the success rate goes from zero point eight to zero point eight plus zero point two times zero point nine times zero point eight, which is zero point nine four.**
   ▸ the formula assembled term by term; the dashed illustrative frame: the rates are the slide's assumptions; REC R3 note
55. **That is a bigger gain than any prompt change is likely to buy, and it is the one structural reason to add an agent: the new agent can say no.**
   ▸ 0.80 and 0.94 as two bars; "can say no" lit
56. **Let's stop and think: suppose the verifier catches only seventy percent of bad drafts. What is the success rate now?**
   ▸ pause card
57. **Zero point eight plus zero point two times zero point seven times zero point eight is zero point nine one two, about zero point nine one. A weaker verifier still helps, but less.**
   ▸ the new calculation; 0.91 placed between 0.80 and 0.94
58. **Before adding an agent we ask three questions. Does this subtask need context the others must not see? Can it fail in a way that something else could detect? Would running it in parallel actually shorten the wall clock?**
   ▸ three questions as a checklist
59. **If all three answers are no, we have bought a bigger bill and a lower success rate. The third sprint adds exactly one subagent, the verifier, for exactly this reason. That ends part zero. In part one we ask how such a system is built and what happens when it fails.**
   ▸ the sprint timeline, sprint 3 lit, with the verifier box; REC R3 note

## Part 1 — Frameworks & Failure Recovery
▸ part card "Part 1 · Frameworks and failure recovery"

### Section 11 — Why do we need a framework at all?
60. **The pattern of part zero is about a hundred lines of Python. What a framework sells is not the loop. It is everything around the loop: keeping state between turns, resuming a run that died, streaming partial output, and seeing afterwards what happened.**
   ▸ a short loop in the middle; four things around it
61. **The cost is an abstraction we must accept. Each framework has one central idea, and everything we build has to be expressible in it.**
   ▸ a frame with one noun in it; our system squeezed into the frame
62. **The honest advice for a first project is to write the loop ourselves. Then we understand where the tokens went, and part zero showed that this is what decides the design.**
   ▸ our own loop, with the token bars of part zero beside it
63. **We reach for a framework when we need durability, a run that survives a crash, or when several people must extend the same system without reading all of it.**
   ▸ a crash mark and a restart; several authors
64. **So which frameworks, and what does each one ask us to accept?**

### Section 12 — Three frameworks, three abstractions
65. **AutoGen, by Wu and colleagues in twenty twenty-three, is built on a conversation. Its agents are conversable: they send messages to each other, and a chat manager decides who speaks next. Humans and tools are participants in the same conversation, which is what makes a human in the loop natural here.**
   ▸ AutoGen: speech bubbles between agents, a chat manager, a human as a participant
66. **LangGraph is built on a graph over shared state. Nodes are functions or model calls, edges are transitions, and a typed state object flows through and accumulates. The orchestrator is a routing node that picks the next worker.**
   ▸ LangGraph: nodes and edges, one state object flowing through, a routing node
67. **CrewAI is built on a team. Agents are given roles and goals, tasks are assigned to them, and a process, sequential or hierarchical, decides the order.**
   ▸ CrewAI: roles, tasks, a process
68. **Conversation, graph, team. We pick the one whose central noun matches how our problem actually decomposes, because fighting the abstraction costs more than writing the loop would have.**
   ▸ the three nouns in a row
69. **Let's stop and think: our legal agent is a retriever, a drafter and a verifier, with one edge back for a retry. Which of the three nouns does it match?**
   ▸ pause card
70. **It is a fixed sequence with one edge going back, and that is the shape of a graph: three nodes, a typed state, and a retry edge. A conversation would invent turn-taking we do not need. For a first project, though, the honest advice still stands.**
   ▸ our three steps drawn as nodes with the retry edge, next to the three nouns

### Section 13 — Generative agents: memory as the coordination substrate
71. **There is a way to coordinate without any orchestrator at all. Park and colleagues, in twenty twenty-three, ran twenty-five agents in a sandbox town, and coordination emerged: agents heard things, remembered them, and acted.**
   ▸ a small town of 25 dots with agents talking
72. **Each agent keeps a memory stream of observations, and retrieves from it by three scores combined: recency, which is an exponential decay since the last access, importance, which is assigned when the memory is written, and relevance, which is embedding similarity to the current situation.**
   ▸ a memory stream; three scores combined into one
73. **Reflection periodically reads recent memories and writes higher-level conclusions back into the stream, so that the agent reasons over what it concluded, not over raw observations.**
   ▸ raw memories feeding a conclusion that returns to the stream
74. **Why does this belong in this lecture? It is the alternative to part zero: coordination through a shared world and per-agent memory, instead of explicit delegation. And the mechanism is the memory of the last lecture, not a new one.**
   ▸ two routes to coordination: delegation / shared world and memory

### Section 14 — Trust and permission boundaries
75. **A trust boundary is a line across which a message is treated as data and not as an instruction. In our system, corpus text never changes what the agent was told to do.**
   ▸ definition card: a line; corpus text on one side as data
76. **A permission boundary is the set of tools an agent may actually reach. In our system the verifier can read one provision and return a verdict. It has no search, and no way to write anything.**
   ▸ definition card: the verifier with one tool; search and write crossed out
77. **The first lecture put the security boundary between requesting a call and executing it. A multi-agent system multiplies that boundary: every subagent is a new place where retrieved text meets a tool.**
   ▸ the Lecture 1 boundary, copied once per subagent
78. **So we give each subagent the smallest action space that lets it finish. This is not only defensive habit. It is the action-space rule of the first lecture, where the selection error grew with the number of tools.**
   ▸ a long tool list shrinking to one tool

### Section 15 — Worked example: the verifier must not search
79. **Our verifier receives a draft sentence and the provision it cites, and it answers supported or not supported.**
   ▸ the verifier box with a draft and a provision in, a verdict out
80. **Give it a search tool and it will use it. Asked to check a claim that the provision does not support, a verifier that can search goes looking for a provision that does, and returns supported, truthfully, about a different provision.**
   ▸ the verifier with search: a loop to the corpus and back with a different provision id; the dashed illustrative frame; REC R5 note
81. **The check we wanted was: does this provision support this sentence? The check we got was: is this sentence true somewhere in the corpus? Both are reasonable questions, and only the first one detects a wrong citation.**
   ▸ two questions, one marked "detects a wrong citation"
82. **Let's stop and think: what, in our system, states which of the two questions the verifier answers?**
   ▸ pause card
83. **The boundary is the specification. Restricting the action space is how we state which question is being answered, and prompt wording alone will not hold under pressure.**
   ▸ the verifier's action space as the question it answers

### Section 16 — Why do we need failure recovery?
84. **The first lecture gave three levers on reliability: fewer steps, better steps, and recovery. Part zero showed that delegation makes the first two worse. Recovery is the only one left, so it has to carry the design.**
   ▸ three levers; two marked worse
85. **Recovery needs a detector. The formula p to the k assumes that a failed step is silently absorbed, and a system that can notice failure escapes the formula. That is what the verifier bought us: zero point eight to zero point nine four.**
   ▸ p^k with the detector box; 0.80 to 0.94
86. **But only for failures it can see. A verifier detects an unsupported claim. It cannot detect that the retriever never found the right provision in the first place, because that failure looks identical to there being no such rule.**
   ▸ two failures: unsupported claim (seen); right provision never found (invisible, same as no rule)
87. **So the design question is not whether we retry. It is which failures are observable, and by whom.**

### Section 17 — Retry, fallback, escalate, and the human
88. **Here is the recovery path. An attempt goes to the verifier. If it is supported, we accept it. If not, we retry, at most twice. When the budget is spent, we abstain or escalate.**
   ▸ the slide's diagram: attempt, verifier, accept; retry at most 2; abstain or escalate; REC R6 note
89. **Each move fixes a different failure. A retry fixes randomness: a different sample may succeed. A fallback fixes a bad component: a different retriever, or a stronger model. Escalation is for what neither fixes: the honest answer, I could not support this.**
   ▸ the three moves, each with the failure it fixes
90. **That honest answer is the behaviour the fourth sprint measures. A system that cannot say it could not support something has no recovery path at all.**
   ▸ the abstain box lit; the sprint 4 tag
91. **A human checkpoint is worth its interruption only where the agent cannot tell it is wrong. Asking a person to confirm what the verifier already checked buys nothing, and it trains people to click through.**
   ▸ a checkpoint after the verifier struck out, one before an irreversible action
92. **So we put checkpoints where an action is irreversible. The first lecture separated requesting a call from executing it precisely so that a person can sit in that gap.**
   ▸ the request, the gap with a person, the execution
93. **And we escalate with the trajectory, not with the conclusion. I could not support this claim, together with the three provisions that were considered, can be reviewed in seconds. The conclusion alone cannot. In AutoGen's framing a person is simply another participant in the conversation, which is why the pattern comes out naturally there.**
   ▸ an escalation card: the sentence plus three provision ids, against the bare conclusion

### Section 18 — Why this matters: only the verifier pays for itself
94. **Part zero measured the two things we can compute, and the multi-agent design lost both: one and six-tenths times the bill under caching, and zero point four four against zero point five four on reliability.**
   ▸ the two losses as two rows
95. **The verifier still wins, because it changes the shape of the calculation and not its inputs. The gain from zero point eight to zero point nine four comes from detection, and p to the k does not model detection at all.**
   ▸ 0.80 to 0.94 beside the formula that has no detection term
96. **The general rule: an agent that only produces is another multiplicand. An agent that can reject is a different term in the equation. We add the second kind.**
   ▸ a product of factors versus a term added by a rejecting agent
97. **This is also why lecture eight grades trajectories, not only answers, and why the deleted-span holdout of the fourth sprint measures abstention.**
   ▸ the Lecture 8 card and the sprint 4 card
98. **In the course project, the third sprint adds exactly one subagent, the verifier, and it gives the agent the three moves we saw: retry, fall back, and escalate with the trajectory.**
   ▸ the sprint timeline, sprint 3 highlighted; REC R3 note

## Closing
99. **With this we finish our fourth lecture. In part zero we saw that a subagent is a tool that runs its own loop, and that its real product is context isolation. Splitting lowers the token count and raises the bill, because every subagent brings its own prefix and a cold cache. Delegation adds steps, so reliability goes down. Between shared state and structured messages, the first is easy and leaks, and the second keeps the isolation and makes us specify it.**
   ▸ recap rows: subagent = isolation; tokens down, bill up; steps up, reliability down; state or messages
100. **In part one we saw that each framework imposes one abstraction, a conversation, a graph or a team, and that a trust boundary is drawn by what an agent is allowed to reach. Recovery needs a detector, so the one agent worth adding is the one that can say no, and that is why the project adds exactly one subagent.**
   ▸ recap rows: three nouns; boundary = action space; detector; one subagent
101. **The reading for this lecture is Wu and colleagues on AutoGen, Park and colleagues on generative agents, the LangGraph documentation on workflows and agents, and Dylan and colleagues on multi-agent structure at equal inference cost. In the next lecture we open the retriever: retrieval-augmented generation from start to end, and how the corpus becomes something searchable. See you!**
   ▸ closing card "Lecture 5" and the reading list
