# Video track — state as of 2026-10-14 (paused)

Paused by the instructor to make a short agent-development course (Module 7) first. Uzbek narration in the
instructor's cloned Navoiy voice; English track on hold.

## Lectures (Module 0, Statistics)

| Lecture | Narration | Video (`out/lectureNN_uz_navoiy/`) | Voice QA |
|---|---|---|---|
| 1 | Draft 4 approved, built in | 33:31, 19:07 buzz muted (`patch_audio.py`) | re-voiced twice; 5 clips fail (letter names), 39 to listen |
| 2 | Draft 2 (depth) approved as written | 17:06, built before depth and before QA | checked only, 22 flagged, not re-voiced |
| 3 | Draft 2 approved as written | 20:28, no depth lines yet | re-voiced twice; 3 fail, 26 to listen |
| 4 | Draft 2 approved as written | 18:34, no depth lines yet | re-voiced twice; all 109 pass, 18 to listen |
| 5 | Draft 2 approved as written | 16:13, built before depth and before QA | checked only, 24 flagged, not re-voiced |
| 6 | Draft 2 approved as written | not built | — |
| 7 | Draft 1 approved as written | not built | — |
| 8–10 | Draft 1, **not approved** | not built | — |

"Approved as written" = the instructor said "Build the videos" for Lectures 2–7 (2026-10-13); their proposed terms are
recorded in the root `CLAUDE.md`. Every `listen_list.md` beside a video lists clips to hear first, with times.

## Half-built work — branch `wip/lecture-depth-builds` (local, not merged)

Six builders were stopped mid-way: Lectures 2–5 had their lettered depth lines partly wired into scenes; Lectures 6
(sections 0–5) and 7 (sections 0–10) had scene files written. Nothing there is rendered at full quality or checked.
Their label drafts are in `video/wip_labels/lNN/*.yaml` on that branch (merge with `labels.write` before a build).
Dev renders: `out/l0{2,3,4,5}depth_uz/`, `out/l0{6,7}dev_uz/`. Resume each lecture by checking which lettered keys
the scenes already say (the narration parser lists them) and finishing the rest.

## Open voice problems (why work stopped)

1. **«z» after «yu» sounds like «zh»** (yuz → yuzsh). Measured: the hiss centre drops to 3–4 kHz («sh» band) where
   «biz» stays ~6 kHz. Same across flow checkpoints, prompts and respellings; it varies by take (seed). An in-place
   spectral reshape of the hiss (2–4.5 kHz down, 5–9.5 kHz up) "partly solved" it by ear — not yet in a tool.
2. **Latin letter names** («kyu», «ay kyu ar», sometimes «eks») come out blurred; four respellings failed both
   recognisers, the spoken terms («birinchi kvartil», «kvartillararo oraliq») passed. Needs the instructor's
   decision: keep letters on screen but say the term?
3. **"Other problems"** the instructor heard and has not yet listed — ask before resuming.

Samples (on disk, gitignored): `out/voice_tests/` — `zfix/` (before→after z repair), `yuz/` (respellings),
`kyu_spellings/`, `z_flow*`/`kyu_flow*` (checkpoints × prompts, script `grid_z.py`). Review files with only the
new lines per lecture: `out/review/l0N_add.txt`.

## Tools and studio

The studio, its tools (voice_check, revoice, patch_audio, builds) and the old studio UI moved to Lectern: `~/projects/lectern`
(`CLAUDE.md`, `worker/CLAUDE.md`). Product code is edited there, never here.

## Audit of every lecture (2026-11-12)

Every lecture with a video (Module 0 L1-L10, Module 7 L1-L8, the agent course) was audited against its data, recorded runs, corpus and cited
papers, and the mistakes were fixed in the slides, figure scripts, English narration and tests (the instructor: "fix if you find any mistakes
anywhere"). The earlier Module 0 slide discrepancies (L8 sum of squares, L9 covariance, residual day, eigenvector arrows, Anscombe IV, the stray "m"
in `statistics/main.tex`) are fixed. Uzbek and Korean lines whose content changed are redrafted separately and need approval again; built videos
that carry a fixed mistake need a rebuild: Module 0 L1 (s5b, 438 not 400), L3 (11.6a, 11.7, the AlphaZero label), L4 (6.3), L5 (4.4, 1.7a, the
`no_average_here` label); Module 7 L1 (line 24, ReAct; `m7_better_both`), L3 (22, 45, 48-49 cache tax 1.8x, 117); the agent course (8.2, 8.9,
`ac_s8_required_messages`, scenes S08 in en and ko). Still to check against a source: Magesh et al. 17-33 %, the backgammon claim (Module 0 L3).

## Module 7 labels merged into `labels.yaml` (2026-11-13)

The eight per-lecture draft files `narration/drafts/m7_l01..08/labels.yaml` (below, "label drafts", "`narration/drafts/m7_l03/labels.yaml`") are gone:
every Module 7 label is in `narration/labels.yaml` (2,117 keys), named by one rule: `m7lN_<name>` for a lecture's own words, a plain meaning name
(`query`, `retriever`, `index`) for a word several lectures show, `m7_<name>` for the Module 7 vocabulary that already had it; a Module 0 key with the
same words wins. `labels.py` counts a key a scene picks in a loop (`for k in ("m7l5_retrieve", ...)`) as a use. No text on screen changed except the
listed conflicts (`no_training`: one key with two forms; Lecture 6's model A / B read «A model» / «B model», like Lecture 2's). The `LABEL_DRAFTS`
mechanism stays for a lecture drafted in parallel.

## Module 7 (AI agents), Lecture 3: Memory (stage 2, Uzbek draft 2026-11-12; stage 1 2026-11-11)

Video built like Lecture 2 (`m7_lecture03*.py`, one video, Part 0 = sections 1-9 in-context memory, Part 1 = sections 10-17 external and
episodic memory, 120 lines). **Stage 2: the Uzbek is drafted (120 lines, 17 section titles, 221 labels incl. the 3 `m7l2_*`; Opus + `uzbek-narration` skill + reviewer pass, 2026-11-12), all UNAPPROVED; cues are bilingual (`{"uz", "en"}`).** Stage 1 was the English narration, scenes, numbers and labels. `narration/m7_lecture03.md` has the English
text in the italic gloss line of every item; its bold (Uzbek) line was `TODO-UZ` in stage 1 (an empty `****` line is the studio's "not drafted" mark but
`lecture_kit.parse` needs a character between the asterisks in a bilingual file, so `TODO-UZ` keeps it valid; section headings are
`### N-boʻlim · Section N — TODO-UZ · <English>`). Stage 2 replaced them; the instructor approves every line before the final video (draft builds carry QORALAMA).
- **Numbers:** `m7/capture_l03.py` -> `m7/raw/l03_numbers.json`, asserted by `m7/test_l03.py` (slide inputs, Lecture 1's numbers, the class agent's corpus and
  `traces/q1_week.json`, the narration's spoken numbers). `uv run python -m unittest discover -s m7 -p 'test_l03.py'`.
- **Labels:** `narration/drafts/m7_l03/labels.yaml` (`m7l3_*`, English and Uzbek draft; the three `m7l2_*` keys it repeats have Lecture 2's words). The count
  is above the 80-120 guideline (see the report that came with this stage); trim before the Uzbek pass.
- **Not importable together:** `m7_lecture03_kit.py` copies a few small drawings (tick, cross, chip, slip, hypo, recap, fill) from `m7_lecture02_kit.py`
  instead of importing it, because that kit's module-level `label("m7l2_part_0")` needs Lecture 2's draft labels and a lecture renders with its own draft
  folder only. Once Lecture 2's labels are merged into `labels.yaml` the copies can become imports.
- **Recordings needed** (the class agent's memory step is not built; beats carry the grey note `recording needed · R<n>` or the dashed "illustrative shape"):
  R1 prompt size per turn of a real run; R2 a checkpoint summary the agent wrote (only the Article 182 row is real); R3 the Monday episodic write and the Thursday
  recall; R4 the session log with one entry per question. Details in the narration header.
- **Slide discrepancy** (slide not edited): "The Cache Tax of Every Rewrite" (fixed 2026-11-12: 1,200 cached + 1,100 new, $0.000169, 1.8x) used to count the rewrite turn as 1,800 tokens all uncached (270 millionths of a dollar);
  that leaves out the turn's own 500 tokens and prices the untouched 1,200-token prefix as uncached. The narration follows the slide; the header note and
  `test_the_other_reading_of_the_rewrite_turn` give the other reading (about 169 millionths, 1.8 times a normal turn).
- Checks run: tests (L1-L3 pass), `LABEL_DRAFTS=narration/drafts/m7_l03 .venv/bin/python check_lang.py m7_lecture03 en` (can be built), `python labels.py --check`
  (0 problems), all 19 scenes rendered at `-ql` in English into a scratch dir (draft tag on every frame; the safe-area check after every animation passes).
  Not built: the Uzbek video (needs the Uzbek lines), the full joined build, voice QA.

## Module 7, two laws in Lectures 2-3 (2026-11-12)

The English videos of Lectures 2 and 3 now run on UK law, as Lecture 1 does (instructor's rule, 2026-10-17): the kits use `UK = LANG != "uz"`
and a `FACT` table; the English video speaks `narration/m7_lecture02_en.md` / `m7_lecture03_en.md` (same line ids, only the law lines differ) and
shows the UK recorded runs (`traces/uk/`). The Uzbek video and its gloss are unchanged. UK numbers: `uk` blocks in `m7/raw/l02_numbers.json`,
`l03_numbers.json`, asserted by `UKLaw` (test_l02) and `UKRun`/`UKNarration` (test_l03). 17 Lecture 2 labels carry `$placeholders` in English
only (`UK_ONLY` in test_l02), so the Uzbek label text stays as drafted.

## Module 7, Lectures 4-8 (stage 1, 2026-11-12)

Each built like Lecture 3 (one video, two parts as the slides, a section card per section, a hands-on pause where a slide asks or the slide's own
formula gives one), on two laws from the start: `narration/m7_lectureNN.md` (bilingual, every Uzbek line `TODO-UZ`, English gloss on the Labor Code)
for the Uzbek video, `narration/m7_lectureNN_en.md` (UK law) for the English one. **Stage 1 only: English narration, scenes, tested numbers, English
labels; nothing approved; the Uzbek pass and a label trim come next.** Numbers: `m7/capture_lNN.py` -> `m7/raw/lNN_numbers.json` (`uz`/`uk`
blocks), asserted by `m7/test_lNN.py`. Checks run for each: tests OK, `check_lang.py m7_lectureNN en` (can be built), `labels.py --check` (0 problems),
every scene rendered at `-ql` in English with the safe-area check passing, contact sheets read and fixed. Not built: Uzbek videos, joined builds, voice QA.

| Lecture | Lines / scenes | Tests | Labels | Recordings needed |
|---|---|---|---|---|
| 4 Multi-agent orchestration | 102 / 20 | 40 | 265 + 2 | R1 retriever loop, R2 drafter on one sentence, R3 verifier verdicts, R4 per-agent billing, R5 verifier with/without search, R6 reject-retry-abstain |
| 5 RAG end to end | 126 / 21 | 47 | 190 + 6 | R1 chunked index + recall@k, R2 semantic cut, R3 cross-encoder scores, R4 two real rankings, R5 HyDE, R6 cross-reference hop |
| 6 Dense retrieval | 109 / 20 | 55 | 192 + 2 | R1 BM25 in the agent on its corpus, R2 recall table BM25/embeddings/hybrid, R3 first stage in the agent |
| 7 Vector databases | 114 / 20 | 61 | 186 + 2 | R1 exact scan of the agent's embeddings, R2 index recall on real embeddings, R3 filtered query, R4 Sprint 2 recall@k |
| 8 Evaluation and safety | 121 / 19 | 34 | 274 + 6 | R1 agent with the supporting provision deleted, R2 harness rates with intervals, R3 agent reading a planted article |

Slide discrepancies found in stage 1, all **fixed in the slides on 2026-11-12** (slides, video and tests now agree; labels trimmed to <= 150 a lecture):
- **L4:** none; the 33,000-token split is pinned as the only reading that also gives 11,700 / 21,300.
- **L5:** "searched, three candidates, abstained" matches no recorded run; Art. 183 does list categories and points to 415; "415-416: 36 h / 24 h"
  (416 is daily); the cuts figure draws 3 clauses where the corpus has 2 paragraphs; "7,368 chunks" are articles; FiD 51.4 % vs RAG-Sequence 47.5 %
  unverified (RAG-Sequence NQ may be 44.5 %).
- **L6:** BM25's first occurrence at k1 = 1.2 is 0.4545 (slide 0.46); 1.4 million / 2.8 GB / 185x need an unstated 1.4 tokens a word; "an hour on a
  laptop CPU" and "cents" are unmeasured. The Uzbek video runs BM25 on five real Labor Code articles (182 = 6.73, 183 = 3.29) with the q1_week query,
  the English on five UK provisions (WTR 4 = 4.50, WTR 5A = 4.16); the slide's stand-in sample is pinned in a test only.
- **L7:** IVF nprobe = 1 is 0.64 % / 24.8 % in the rerun (slide 0.8 % / 30 %); "a thirty-second of the memory" ignores the exact vectors the re-rank
  needs; the 10 ms budget line (about 33,000 vectors) vs the 10^5 rule of thumb; "the filter discussion" is in Part 1; "100x larger costs 100x more"
  vs measured 136x / 10x.
- **L8:** "Scoring Lecture 1's Trace" is not the recorded run; "Four Answers" row 4 is labelled incorrect though its claim is true; "Why Do We Need
  Abstention?" credits Lecture 1's trace with the minimum-wage run's ending. The planted article around the slide's injected sentence is our
  illustration (dashed frame, said in the narration); the step-accuracy rule is ours, stated as such.

## Module 7, Lectures 4-8 (stage 2, Uzbek draft, 2026-11-13)

Every Uzbek line, section title, part title and label of Lectures 4-8 is drafted: 572 lines, 90 section titles, 683 labels; no line is approved
and Uzbek builds carry QORALAMA. Method per lecture: an Opus drafter (uzbek-narration skill) on one shared glossary
(scratchpad `m7_l48_uz/glossary.json`, 433 entries), a Sonnet reviewer, the drafter accepting or rejecting each flag, then a Sonnet pass writing the md,
the labels and the Uzbek cues and rendering every scene at `-ql` in Uzbek. **The 25 glossary terms still awaiting the instructor's decision are
written in their proposed form** (recall «toʻliqlik» in 66 places, stage «pogʻona» 37, sparse/dense 28, …); each lecture's `final.json`
lists every line and label that uses one, so a decision is swapped in mechanically. 120 new terms and 64 unsure items are listed there too.
Checks: `check_lang.py` "can be built" for Lectures 1-8 in uz and en, `labels.py --check` 0 problems, 344 Module 7 tests OK.
Also fixed on the way:
- **Facts:** Lecture 5's gloss and slide called the Labor Code's chapter 25 "the labour of minors" (it is the chapter on people who need strong social
  and legal protection, minors among them) and said students "work half" (they may work at most half). Lecture 7's slide and label gave
  "compression is the binding constraint" (memory is; compression shrinks what it must hold).
- **Screen:** articles in the Uzbek video read «415-modda» (recorded citations such as `[Art. 182]` stay verbatim); word and number order by language
  («8-maʼruza», «3-bosqich», «2-oʻrin»); RLBLUE text on black is #7B77E6 in Lectures 5-7; the shared label `top` («surat», a numerator) was wrong in
  Lecture 5's funnel (now `top_rank`); English strings left in Uzbek frames in Lecture 7 are labels; overlaps fixed in L4 s01/s11/s17 and agent boxes, L6 s02/s07/s14,
  L7 s01/s12/s16, L8 s03/s13/s16. English frames unchanged except the two overlap fixes (L4 agent boxes, L6 s07) and the lighter blue.
- **Open:** `m7l7_honest_sentence` holds a typed "1.0" (a label holds no number); Lecture 8's S03 answer slips and S16 tool reply come from the data in
  English; the instructor's «shuki» (joined) is kept against the official separate «ki».
