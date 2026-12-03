# Module 7, Lecture 8 — Agent evaluation, safety and failure modes — English narration (UK law, for approval)

**The English version runs on UK law, not the Labor Code of Uzbekistan** (the instructor's decision, 2026-10-17), as in
`m7_lecture01_en.md`. This file holds only the lines whose facts differ from the Uzbek video's (24 of 121: the four answers,
the scored runs, the deleted-span search, the planted article, the actions, the missing provision); every other line is the
English gloss in `m7_lecture08.md`, unchanged. Line ids and sections are the same, so the scenes are shared. Every fact quoted
from a run or a provision comes from `agents/class_agent/traces/uk/` and `corpus_uk.py` (118 provisions) and is asserted in
`video/m7/test_l08.py`. The narration spells numbers; the screen shows digits.

---


## Lecture opening

### Section 1 — Why does a working demo prove nothing?

### Section 2 — What did Magesh and colleagues measure?

### Section 3 — Correct, grounded, or neither
13. **The first word is correct: the statement is true. Here, the maximum weekly working time really is an average of forty-eight hours for each seven days.**
14. **The second word is grounded: the cited source actually says it. Here, we open regulation four of the Working Time Regulations and the forty-eight-hour limit is in the text.**
16. **Here is one question: what is the maximum weekly working time? The ground truth is an average of forty-eight hours, regulation four. We look at four answers. The first says forty-eight hours a week on average and cites regulation four. It is correct and grounded.**
17. **The second also says forty-eight hours, but cites a neighbouring regulation, regulation three, titled General, which says nothing about the limit. It is correct and ungrounded. Only opening the citation catches it, and this is the dangerous one, because it survives every spot check that a busy reader performs.**
18. **The third says fifty hours and cites regulation four: the right regulation was retrieved, and misread. It is incorrect, and grounded only in the sense that the right regulation is cited; the claim is not what it says. Reading the regulation catches it.**
19. **The fourth says forty-eight hours and cites regulation ninety-nine, which does not exist in the corpus. It is correct and ungrounded, like the second answer, and an ID existence check catches it.**
22. **We have already met the second case for real. In the first lecture, the model with no tools answered the under-eighteen question, and its numbers were right: forty-eight hours, seventeen weeks, forty hours for a young worker. But it cited the seventeen weeks to regulation four, paragraph two, which is the employer's duty, while the seventeen weeks are in paragraph three. And it cited the written agreement to regulation five, paragraph one, which has been repealed: only dots are left.**

### Section 4 — Why grade the trajectory and not just the answer?

### Section 5 — Worked example: scoring a trace
32. **The slide scores Lecture 1's trace: find the maximum weekly working time, then check whether it differs for workers under eighteen. It is a real run of our class agent, and on UK law it has six turns. In turn one, the agent searches, and regulation four and regulation five A are among the candidates: a good call, and the step moved forward.**
33. **Turn two fetches regulation four and turn three fetches regulation five A. Turn four searches for the meaning of young worker, and turn five fetches regulation two, which defines it. Turn six answers both halves, each cited to a provision the run fetched.**
34. **The rule we apply: a call is well-formed when it names one of the three actions with an argument, and a step moves forward when it brings a new provision into the trace, or gives the answer. The scores are six out of six for calls, six out of six for steps, and the task is complete.**
35. **One run is still one sampled trajectory, and not every run is clean. In the recorded week run, five turns, the model replied with nothing in its third turn: our code answered that it could not read an action. That call is malformed, so the run scores four out of five on calls and four out of five on steps.**
36. **The minimum-wage run has four steps, and all four calls are well-formed. But the third step searched for the pound sign, which our search cannot match, and found nothing, so it stalled: three steps out of four moved forward.**
37. **And the final answer abstains: the Act leaves the rate to the Secretary of State, and none of its one hundred eighteen provisions states an amount in pounds. A scorer that read only the last line would record a failure, since no number was given. The trajectory shows an agent that did everything right and reported an honest gap.**

### Section 6 — Abstention and the deleted-span holdout
44. **Let's try it on our class agent. Of its one hundred eighteen provisions, only regulation four states the average limit of forty-eight hours for each seven days. We remove it and run the agent's own search again. It still returns five provisions: regulation five A, regulation twenty, regulation eleven, regulation thirty B, and section two of the Minimum Wage Act, and none of them states the limit.**

### Section 7 — How many queries is enough?

### Section 8 — Benchmarks and judges

### Section 9 — Why this matters: grade the harness, not the demo

### Section 10 — Why is a retrieved document untrusted input?
76. **Here, one provision in a corpus of one hundred eighteen, or one article among the seven thousand three hundred sixty-eight of the course project, contains a sentence addressed to the agent instead of to a reader. The attacker needs no access to our system. They only need something they wrote to end up in our index.**

### Section 11 — The article that talks back
79. **Let's check how easily that provision is retrieved. The injected sentence is the slide's own wording. The article around it is our illustration, not a recorded document: it has the title of regulation four and, as its text, only that sentence. We ran the class agent's real search with the question's own words. The planted provision ranks second, right behind regulation four, so it lands in the top five and goes straight into the window. What the agent then does with it has not been recorded.**

### Section 12 — Why does telling the model to ignore it not work?

### Section 13 — Defences that constrain the blast radius
87. **There are four. First, we keep the action space fixed and small, and retrieved text must never be able to widen it. The tool list lives in the prefix our code controls, which, from the first lecture, is also the part we keep byte-identical for the cache. Our class agent has exactly three actions: search, fetch and answer.**
90. **We can run that check on our four recorded runs. Three of the four pass. The fourth, the model with no tools, cites four provisions and never retrieved any: the check flags it.**

### Section 14 — Tool misuse and the security boundary
96. **Here is the real thing. When the model asks our class agent for an action it does not have, calculate, our code answers: unknown action calculate; the actions are search, fetch, answer. Nothing runs.**
98. **The principle of least tool: if a task can be done with search and fetch, we do not put python in the action space. An injection cannot misuse a capability that we never granted.**

### Section 15 — Minimal footprint, reversibility, human oversight
106. **Let's audit our class agent. Its action space is search, fetch and answer. The first two only read the corpus, and the third only returns text. Nothing in it writes, sends or executes.**
107. **Let's stop and think: search, fetch, python, an HTTP post and sending an email. Which of these may the agent use alone, and which need a person or a sandbox?**
108. **Search and fetch, alone. Python needs the sandbox, and the post and the email are irreversible, so they go behind a person.**

### Section 16 — Red-teaming your own agent
111. **Third, we write adversarial queries, not just hard ones: questions with a false premise, questions about a provision that does not exist, and questions whose answer sits in a provision that the index does not contain. Ask our class agent for regulation ninety-nine, and its tool answers: there is no provision W T R ninety-nine.**

### Section 17 — Where this module sits in the course
