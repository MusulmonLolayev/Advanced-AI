# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Working mode: plan and check here, implement in a Sonnet subagent

The instructor's rule, to save tokens. The main session plans and checks, and a subagent on Sonnet 5 does the
implementing (`Agent` tool, `model: "sonnet"`). **Every subagent runs on Sonnet, for every kind of task, the Uzbek
drafting included** (instructor, 2026-11-13): never Opus or another model for a subagent.
- **Main session:** reads only what it needs to decide, then writes the plan. The plan names the files, the changes,
  the rules from this file that apply (terminology, the unit test for every number, the Uzbek approval rule) and the
  check that proves the work is done: which tests, which build, which numbers.
- **Subagent:** gets that plan as a self-contained prompt, since it does not see this conversation. It makes the
  edits, runs the builds and tests, and reports back with the files it changed and the command output.
- **Main session again:** checks the result. It reviews the diff (`git diff`), reruns the key test or build, and
  spot-reads anything the subagent was unsure of. It sends fixes back to the same subagent (`SendMessage`) rather than
  making large edits itself. Small one-line fixes, questions and quick lookups stay in the main session.
- Independent pieces of work go to parallel subagents in one message. Nothing is committed or pushed until the main
  session has checked it.

## Repository overview

This is the authored course material for an "Advanced AI" course, split into one top-level directory per module's track:

- **`ml/`** — Module 1 (Classical Machine Learning). Two parallel tracks share topics but are otherwise independent:
  - **Lecture slides** (`ml/main.tex`, `ml/lectures/*.tex`, `ml/theme/*.tex`) — a single Beamer deck.
  - **Assignments** (`ml/assignments/assignmentN_<topic>/`) — self-contained Python labs, each with its own NumPy implementation package, Jupyter notebook, LaTeX lab handout, and self-check script; `ml/assignments/main.tex` compiles all `labN.tex` handouts into one booklet.
- **`statistics/`** — Module 0 (Statistics for Advanced AI). Same Beamer-deck layout as `ml/` (`statistics/main.tex`, `statistics/lectures/*.tex`, `statistics/theme/*.tex`, `statistics/scripts/`), but with its own copy of the theme/macros files rather than sharing `ml/theme/` — the two module tracks are meant to stay independently editable, same as assignments not sharing a package. No assignments track exists for this module yet.
- **`agents/`** — Module 7 (AI Agents, Tool Use & Retrieval). Same Beamer-deck layout as `ml/` and `statistics/`, with its own theme/macros copy. `course-map.md` carries its capstone-project spec, model/cost baseline and per-lecture reading list.
  `agents/class_agent/` is the agent built live in class (one step per lecture, real Labor Code corpus — the English version uses two UK laws instead, `--law uk` — recorded runs that replay offline, `test_class_agent.py` asserting every quoted fact); each lecture's in-class plan is `agents/class_agent/sessions/lectureNN.md`.
- **`overview/`** — a single standalone course-overview deck (not tied to one module): `overview/main.tex` `\input`s one file, `overview/content/course_overview.tex`, summarizing the course goal, the 8-module structure, and per-module topic breakdowns. Its own theme/macros copy, same as the other two directories. By design it avoids authoring-status language ("in progress", "fully authored", etc.) — it describes the planned syllabus, not what's currently drafted; `course-map.md` is where authoring status is tracked (per-module notes on which lectures are drafted vs. outline-only).

- **`video/`** — the lecture videos' CONTENT: the approved narration (`video/narration/`), the label books, the scene kits and
  scene files, the captured numbers with their unit tests (`video/statistics/`, `video/m7/`). The studio itself (worker, MCP tools,
  render sandbox, voice engines, end-to-end suite) moved to the Lectern repository's `worker/` on 2026-11-18 (history kept); that
  repository's `CLAUDE.md` and `worker/CLAUDE.md` carry its rules. Until the lectures are imported into Lectern's store the worker
  builds them from this checkout (`LECTERN_COURSE_REPO` in the worker's unit names it), so a change to a kit or to `narration/`
  is picked up on the worker's next job with no restart. Do not add product code to `video/`: it belongs in Lectern.
  **Lectern (the studio) is its own repo: `~/projects/lectern`; product code is edited there, never here.**

`course-map.md` (repo root) is the authoritative source for the full course structure (8 modules, 0-7), scope, what's intentionally excluded, and per-module authoring status — read it before adding or reordering material. Module 0 (`statistics/lectures/`) is complete — all 10 lectures, each split into two part files. Module 1 (`ml/lectures/`) has Lectures 1-10 of 14. Module 7 (`agents/lectures/`) is complete — all 8 lectures, each split into two part files (Lecture 1 is a single part). Modules 2-6 exist only as the outline in `course-map.md`. Assignments currently only cover Module 1 Lectures 1-7.

Two project-scoped Claude Code skills capture the established authoring workflow in detail — read them (or let them trigger) instead of re-deriving the process:
- **`pandas-vector-graphics`** (`.claude/skills/pandas-vector-graphics/`) — how lecture figures are built: pandas/numpy for the numbers, rendered to vector PDF+SVG (never raster). Most existing scripts render via TikZ/pgfplots compiled with `pdflatex`; `generate_tsne_graphics.py` (lecture 10) instead renders directly with matplotlib (`fig.savefig(...)`) — matplotlib is the preferred path for new chart-type figures (scatter/line/bar plots, comparisons) since it avoids hand-built TikZ coordinate strings; TikZ remains better suited to schematic diagrams with custom geometry. Don't retrofit the other existing TikZ scripts without being asked.
- **`latex-slide-fit`** (`.claude/skills/latex-slide-fit/`) — the compile → detect → rasterize → inspect → fix loop for catching Beamer overflow (content silently running under the footer), which a clean `pdflatex` exit code does not rule out. Applies the same way regardless of whether a figure was rendered via TikZ or matplotlib — check the embedded PDF's aspect ratio against its `\includegraphics` column width either way.

## Building the slides

Each module's deck is its own `main.tex`, which `\input`s every lecture `.tex` file in that module's `lectures/` directory in order (all lectures in a deck build together, not one-at-a-time). To build:

```bash
cd ml            # or: cd statistics, or: cd overview
pdflatex main.tex   # or latexmk -pdf main.tex
```

Follow the `latex-slide-fit` skill's two-pass-compile + warning-grep + rasterize-and-read loop after editing any frame — a successful compile does not mean the slide is readable. This applies the same way in `statistics/` as in `ml/`.

Each module has its own theme/macros copy — `ml/theme/rl-theme.tex`+`ml/theme/rl-macros.tex` and `statistics/theme/rl-theme.tex`+`statistics/theme/rl-macros.tex` — reuse macros from the matching module's theme file instead of hardcoding TikZ/math styling in a lecture file, to keep notation consistent within that module's lectures. The two copies are intentionally independent (not `\input` from a shared location); a branding/macro change made in one does not propagate to the other unless applied by hand.

## Generating lecture figures

Each lecture's figures are generated by a matching script in the module's `scripts/` directory (e.g. `ml/scripts/generate_forest_variants_graphics.py` for `ml` lecture 7), which builds the underlying numbers with pandas/numpy, renders them (TikZ/pgfplots compiled with `pdflatex`, or matplotlib directly — see the `pandas-vector-graphics` skill), and writes into that module's `figures/<topic>/` (gitignored build artifacts; only each topic directory's `.gitignore` is committed). Run a script directly:

```bash
python3 ml/scripts/generate_<topic>_graphics.py            # or statistics/scripts/...
```

and regenerate the matching figures whenever a lecture's numbers/examples change. See the `pandas-vector-graphics` skill before writing a new `generate_*_graphics.py` script. Some newer scripts (e.g. `generate_tsne_graphics.py`) additionally depend on `scikit-learn`/`pandas` beyond the core `requirements.txt`/`environment-data.yml` deps — install as needed when running them. The `adv_ai` conda env (not the assignments' `ai_courses` env) already has numpy/pandas/matplotlib/scikit-learn — run matplotlib-path scripts with `conda run -n adv_ai python3 <script>.py` rather than the bare system `python3`, which lacks these packages.

## Assignments

Each `ml/assignments/assignmentN_<topic>/` directory is fully independent — there is no shared package between assignments; `advanced_ai/` is copied and re-specialized per assignment rather than imported from a common location. A typical assignment contains:

- `advanced_ai/` — the NumPy implementation package for that topic (e.g. `forest/isolation_forest.py`, `trees/decision_tree.py`), plus `config.py` (paths, random seed, hyperparameter grids), `data_utils.py`, `metrics.py`.
- `advanced_ai/self_checks.py` — hand-written `assert`-based checks (no pytest). Run with:
  ```bash
  python3 -m advanced_ai.self_checks
  ```
  from inside the assignment directory. Each check function is named `check_*` and wired into `run_all_checks()` at the bottom of the file — add new checks there when adding new functionality.
- `<topic>.ipynb` — the student-facing notebook that exercises the package.
- `lab<N>.tex` — the LaTeX assignment handout, also pulled into `ml/assignments/main.tex` (the combined assignment booklet).
- `prepare_datasets.py` / `scripts/prepare_all_data.py` — dataset staging into `datasets/` (gitignored; regenerated locally, not committed).
- `collectSubmission.sh` — runs `python3 makepdf.py <notebook>.ipynb`, which shells out to `jupyter nbconvert --to pdf`, to produce the graded PDF submission.

Setup uses conda: `environment-data.yml` (per assignment) defines env `ai_courses` (Python 3.11, numpy, matplotlib, jupyter, nbconvert). `scripts/prepare_all_data.sh` (where present) creates the env if missing and runs data prep inside it via `conda run -n ai_courses`. `requirements.txt` lists the same deps for a plain venv/pip setup.

When adding a new assignment, follow the newest existing one (`assignment7_forest_variants`) as the template rather than an older one — the self-check and data-prep conventions have evolved (e.g. assignment5 has no `scripts/` data-prep tooling or `forest/`-style subpackages; assignment7 does).

## Every calculation has a unit test

Any number that reaches a slide, a figure or a video is computed by a script **and** asserted by a unit test
(instructor's rule): a `test_*` function that recomputes it from the raw inputs and checks the value the material
shows. A hand-typed number with no test behind it is a defect, even if it happens to be right — the Berkeley slide
said 7 % where the counts give 6 %.

## Notation and pacing conventions

- Keep math notation consistent between a lecture and its corresponding assignment package (variable names in `advanced_ai/*.py` should match the symbols used in the matching `lecture0N_*.tex`).
- Lecture pacing pattern: short derivation → numerical example → graphic.
- Index observations as plain subscripts, x_1, x_2, …, x_n, also after sorting — never the order-statistic
  brackets x_{(1)}, x_{(2)} (instructor's rule; one notation for indices across slides and videos).
- `course-map.md` calls out cross-module forward/back references explicitly (e.g. Module 1 L14 forward-references Module 5's RLHF math) — check it when a lecture assumes prerequisite material from another module, since modules are authored out of strict numeric order.

## Uzbek translation rules

Uzbek text in this repo (video narration, on-screen labels, any Uzbek slide text) is spoken or read in the instructor's
own voice, so it must sound like them, not like a translation. Apply these whenever translating or writing Uzbek:

- **Terminology (instructor's choice, not negotiable):**
  - data → **berilganlar** (from Latin *datum*, "given"); dataset → **berilganlar toʻplami**. Never "maʼlumot(lar)" for
    data — **maʼlumot means *information*** and is used only in that sense (e.g. "ob-havo maʼlumoti").
  - descriptive → **tavsiflovchi** (e.g. "tavsiflovchi statistika"), not "tavsifiy".
  - population / sample → **bosh toʻplam / tanlanma**; spread → **tarqoqlik**; mean → **oʻrtacha qiymat**.
  - mode → **mod** (kept as the international term, not "moda").
  - label (a training example's target, as in labelled data) → **belgilanganlar**; data stays **berilganlar**.
  - Lecture 2 terms (approved): conditional probability → **shartli ehtimollik**; tree diagram → **daraxt
    diagrammasi**; without replacement → **qaytarmasdan**; contingency table → **kontingentlik jadvali**; joint /
    marginal → **birgalikdagi / marginal ehtimollik**; numerator / denominator → **surat / maxraj**; law of total
    probability → **toʻla ehtimollik formulasi**; prior / likelihood / posterior → **aprior ehtimollik /
    haqiqatga oʻxshashlik / aposterior ehtimollik**; evidence → **dalil**; prosecutor's fallacy → **prokuror
    xatosi**; false alarm → **yolgʻon signal**; base rate → **asosiy ulush**; accuracy → **aniqlik**; a university
    department → **fakultet** ("boʻlim" is taken by video sections); Bayesian inference → **Bayes xulosasi**.
  - Lecture 3 terms (approved): random variable → **tasodifiy miqdor**; probability mass function → **ehtimollik
    taqsimoti**; expectation → **matematik kutilma** (short: kutilma); variance → **dispersiya**; standard deviation →
    **standart chetlanish**; shifting and scaling → **siljitish va masshtablash**; standardizing →
    **standartlashtirish**; raffle → **lotereya**; bet → **tikish**; Bernulli, binomial, kategorial / multinomial,
    **Puasson**, **Dirixle** taqsimoti; rate λ → **oʻrtacha tezlik**; time window → **oraliq**; softmax →
    **softmaks**; reinforcement learning → **kuchaytirib oʻrganish**; topic model → **mavzular modeli**; feature →
    **belgi**.
  - Lecture 4 terms (approved): continuous random variable → **uzluksiz tasodifiy miqdor**; density / pdf →
    **zichlik / ehtimollik zichligi funksiyasi**; CDF → **taqsimot funksiyasi**; uniform → **tekis taqsimot**;
    exponential → **eksponensial taqsimot**; memoryless property → **xotirasizlik xossasi**; inverse CDF → **teskari
    taqsimot funksiyasi**; normal / Gaussian → **normal taqsimot / Gauss taqsimoti**; z-score → **z-qiymat** (spoken
    «zed-qiymat»); mean vector → **oʻrtachalar vektori**; covariance (matrix) → **kovariatsiya (matritsasi)**;
    correlation → **korrelyatsiya**; PCA → **bosh komponentalar tahlili**; GMM → **Gauss aralashmasi modeli**; batch
    normalization → **paketli normallashtirish**; diffusion model → **diffuziya modeli**. Euler's e is read «e».
  - Lecture 5: unbiased (estimate) → **tarafkash boʻlmagan (baho)** (instructor's correction; not «siljimagan»,
    the calque of Russian «несмещённая»); biased → **tarafkash**; bias (statistical) → **tarafkashlik**
    (bias–variance → tarafkashlik va dispersiya). **siljish / siljitish** is kept for a real shift: shifting a
    distribution, distribution shift → **taqsimot siljishi**, a neuron's bias term (the b in wx + b) → **siljish**.
    Also approved: sampling distribution of the mean → tanlanma oʻrtachasining taqsimoti; standard error → standart
    xato; central limit theorem → markaziy limit teoremasi; law of large numbers → katta sonlar qonuni; heavy tail →
    ogʻir dum; mini-batch → mini-paket; gradient descent → gradient tushishi; log-likelihood → logarifmik haqiqatga
    oʻxshashlik; maximum likelihood estimation → maksimal haqiqatga oʻxshashlik usuli; estimate → baho;
    cross-entropy → kross-entropiya; mean squared error → oʻrtacha kvadratik xato.
  - Law (Module 7, instructor 2026-11-11): an article of a law → **modda** («182-modda»), never «maqola» (an article
    in a journal); a law → **qonun**; the Labor Code → **Mehnat kodeksi**, as the corpus writes it.
  - Module 7 (instructor 2026-11-11): fine-tuning → **qoʻshimcha oʻqitish (fine-tuning)**, the English term in brackets
    after the Uzbek one; action space → **harakatlar fazosi**; pipeline stays **pipeline**.
  - Module 7 Lecture 3 (instructor 2026-11-12): summarising → **xulosalash / xulosa qilish**; truncation → **kesib
    tashlash** («qisqartirish» also possible); a sprint (a stage of the course project) → **bosqich** («1-bosqich»);
    product and model names keep their English spelling in the narration too (**MemGPT**, not a respelling); spoken
    letters in a formula («en», «key» for top k) are fine.
  - Module 7, the voice (instructor 2026-11-13): **English spelling must be kept.** «agent» stays written «agent» in
    the narration, never respelled for the cloned voice («eyjent»; the instructor compared both by ear and chose
    «agent»). A clip that says it badly is voiced again (sentence by sentence, other seeds), never respelled.
  - The cloned voice gets one sentence per request (instructor 2026-11-13): every line is voiced sentence by
    sentence and the pieces joined; two small sentences may be joined into one request. Long requests garble words
    (Lecture 4 Uzbek: «agent» heard right 47 % of the time in lines over 55 words, 75–82 % in shorter ones).
  - Lectern's interface (instructor 2026-11-17): the Trash → **savat**; a take (one recording of a line) → **urinish**; a
    narration line → **qator**; a picture → **rasm**; a scene → **lavha**; Advanced (settings, options) → **Kengaytirilgan**;
    a workspace → **ish joyi** (chosen over «ish maydoni»: shorter to write). On 2026-11-26 the instructor approved the
    whole Uzbek interface as drafted (`docs/uz_approval.md` in the Lectern repo: the register — buttons in «-sh», polite
    «siz» — the glossary and every row); interface strings added later are drafts until approved.
  - Depth drafts (approved as written, 2026-10-13): sex (men/women) → **jins** (Lecture 2); click rate →
    **reklamani bosganlar ulushi** (Lecture 4).
  - Lecture 6 terms (approved as written): prior / posterior distribution → **aprior / aposterior taqsimot**; credible
    interval → **aposterior oraliq**, kept apart from confidence interval → **ishonch oraligʻi**; frequentist /
    Bayesian → **chastotali yondashuv / Bayes yondashuvi**; point estimate → **nuqtaviy baho**; MAP estimate →
    **maksimal aposterior baho**; posterior mean → **aposterior oʻrtacha**; conjugate prior → **qoʻshma aprior
    taqsimot**; predictive distribution → **bashorat taqsimoti**; precision (1/variance) → **dispersiyaning teskarisi**
    (not «aniqlik», which is accuracy).
  - Lecture 7 terms (approved as written): entropy → **entropiya**; bit / nat; binary entropy → **ikkilik entropiya**;
    surprise → **ajablanish** (not «kutilmaganlik», too close to «kutilma»); question tree → **savollar daraxti**; log
    base 2 → **ikki asosli logarifm**; KL divergence → **KL divergensiya / Kulbak–Leybler divergensiyasi** (not
    «masofa»: it is not a distance); mutual information → **oʻzaro axborot**; conditional entropy → **shartli
    entropiya**; information gain → **axborot ortishi**; forecaster → **sinoptik**; decision tree → **qaror daraxti**;
    feature selection → **belgilarni tanlash**; knowledge distillation → **bilim distillyatsiyasi**; VAE →
    **variatsion avtokodlovchi**; RLHF → **inson fikri bilan kuchaytirib oʻrganish**; perplexity → **perpleksiya**.
- **Latin letters are spoken by their English names**, written in Uzbek spelling in the narration so the voice reads
  them right: x → eks, f → ef, n → en, s → es, i → ay, y → uay, A → ey, B → bi, C → si, Q → kyu, IQR → ay kyu ar
  (capitalized at a sentence start: "Eks ikki — …"). Greek letters keep their names (sigma, mu, omega). The screen
  shows the symbol itself.
  **In the cloned voice, say the term instead of the letter** (instructor, 2026-10-14): the Navoiy voice blurs letter
  names («kyu», «ay kyu ar», sometimes «eks»; four respellings failed both recognisers), so the narration says
  «birinchi kvartil», «kvartillararo oraliq», «ikkinchi kuzatuv» while the screen keeps Q₁, IQR, x₂. A line that
  introduces the notation itself may still name the letter once. Each changed line is approved before voicing.
- **English counterparts name the quantity, not the thing**: "farzandlar soni" → "number of children", never
  "children".
  Add new term decisions here as the instructor makes them.
- **Video screen labels** live in one structured file for all lectures, `video/narration/labels.yaml`: each label
  has a key and its interchangeable forms (e.g. mean → "oʻrtacha qiymat", "oʻrtacha"), so a word can vary the way a
  person varies it. A term approved there is reused, not re-translated. A label is words only: numbers come from the data and are set
  beside the label, or as math where Uzbek and English order them differently.
- **Never translate word-for-word from English.** Write the sentence the way it would be said aloud in Uzbek: short
  active clauses, first-person-plural verbs, verb last. Example: "Toshkent qoʻshuv Samarqand, boʻlinsin ikki" (calque)
  → "Toshkent qoʻshuv Samarqand, va boʻlamiz ikkiga". Prefer "maʼnosi yoʻq" over "maʼnoga ega emas".
- **Academic register, spoken.** Spoken does not mean colloquial: full sentences that name what they mean, no
  conversational ellipsis (instructor, 2026-11-11). "Ours has three" → "Bizda bu toʻplam uchta harakatdan iborat",
  never "Bizniki uchta". Prefer the fuller, connected sentence to the compressed one: in a blind ranking of 15 lines
  (2026-11-11) the instructor chose the fuller version 13 times, e.g. "U … eʼlon boʻlib, … tuzilishini oʻz ichiga
  oladi" over "Bu …ning taʼrifi: …", "Keyin argumentlarga oʻtamiz" over "Keyin argumentlar". Connectives (yaʼni,
  biroq, demak) and clause-linking forms (-ib, boʻlib, oʻz ichiga oladi) are welcome; they are not padding.
- **"We", not "you".** *Keling, …-aylik*, *tasavvur qilamiz*, *hisoblaymiz*, *misolimizda*. Videos open with
  "Assalomu alaykum, aziz doʻstlar"; transitions use "Xoʻp, endi", "Mana bu yerda", "Demak", "yaʼni"; a part ends with
  "Mana shu bilan … tugatamiz". Only the pause card ("Videoni toʻxtating") addresses the viewer directly. These come
  from the instructor's transcribed lectures.
- **Orthography:** oʻ/gʻ use U+02BB (ʻ), the tutuq belgisi uses U+02BC (ʼ). No Cyrillic or Turkish letters
  (scan: `grep -nP '[\x{0400}-\x{04FF}\x{0131}]'`).
- **Numbers are spelled out for the ear** ("ellik bir ming olti yuz oʻn uch dollar", "nol butun oʻndan besh") and
  must come from a captured script output, never retyped.
- **An approved line is not a reference translation.** The instructor approves under time pressure without
  translating every line themselves (2026-11-11), so approved text is not ground truth for judging a translation or
  a model; it can still hold a weaker word (action space was approved as «harakatlar toʻplami»; the academic term is
  **harakatlar fazosi**). Fix such words when they are found, and flag them for approval.
- **The instructor approves every Uzbek line before the final video.** Show the draft (Uzbek with the English
  alongside), apply their corrections, and record any new term or phrasing rule in this section. A draft build is
  allowed before approval, so the instructor can see the content and animation (instructor, 2026-10-25): it is voiced
  and carries the draft tag (QORALAMA); only a video whose every line and label is approved is clean. Since 2026-11-19
  (instructor) the tag is NOT burned into the video file: Lectern shows it as text over the player, and a draft is
  burned with it only when someone downloads it, so a draft joins as fast as a final and no scene is re-encoded for it.
