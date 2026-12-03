# Video track — Advanced AI

Narrated Manim videos built from the same material as the slide decks.

## The studio is in the Lectern repository
The studio (the MCP server and tools, the worker and its job claimer, the render sandbox, the voice engines, the scene checker, the end-to-end
suite) was moved to the Lectern repository's `worker/` on 2026-11-18, with its history; read that repository's `CLAUDE.md` and `worker/CLAUDE.md`
before any studio work. This folder holds the instructor's lecture content and what only the course needs:
narration, the label books, the scene kits and scenes, the captured numbers and their tests, the agent course.
**Advanced AI is one workspace like any other** (the instructor's own): today's per-lecture kits (`m7_lecture04_kit.py`, ...) become that
workspace's helper library when the lectures are imported into Lectern's store.
The worker builds these lectures from this checkout while they are files: its unit sets `LECTERN_COURSE_REPO` (and `STUDIO_NARRATION`,
`STUDIO_ROOT` for the out folder). The kits import the worker's modules (`common`, `lecture_kit`, `labels`, ...) from Lectern's `worker/`,
which is put on the path BEFORE this folder; there is no second copy here.

Environment for this folder's own scripts (`statistics/capture_lNN.py`, `m7/capture_lNN.py`, their tests): `uv` project (Python 3.12) is now in
Lectern's `worker/`; run them with that venv (`<lectern>/worker/.venv/bin/python -m unittest discover -s statistics -p 'test_l02.py'`).
Figures are generated separately by the `adv_ai` conda env: the two never mix.
The tool scripts named below (`labels.py`, `check_lang.py`, `voice_check.py`, `revoice.py`, `listen_list.py`, `patch_audio.py`, `render.sh`, `join_parts.sh`)
live in Lectern's `worker/`; where a command says `uv run python X.py`, run it from `~/projects/lectern/worker` with
`LECTERN_COURSE_REPO` set to this repository (as the worker's unit does).

## Layout
- **One video per lecture**, built like the slides: a lecture opening (one greeting), then Part 0, Part 1 … each with a
  part card, and inside each part one section per concept with a short section card. Sections say "keyingi/avvalgi
  boʻlim", never "video"; only the lecture's end points to the next lecture. Narration drafts live in
  `narration/lectureNN.md` and must be approved before building.
- Scenes: one `Scene` class per beat, `SCENES = [...]` giving order; `render.sh` concatenates them into the one lecture video.
- `statistics/raw/` — real stdout captured from the figure scripts. Every number on screen must trace to a file here.
- `statistics/capture_lNN.py` computes a lecture's numbers (`compute()` is pure) and writes `raw/lNN_numbers.json`;
  `statistics/test_lNN.py` unit-tests every one of them against the slides and the narration (`unittest`, no
  pytest): `uv run python -m unittest discover -s statistics -p 'test_l02.py'`. Run by discovery, not by dotted
  path — the folder name `statistics` shadows the standard library module (`test_l01.py` covers the Lecture 1 numbers
  set beside labels; its example inputs — bottle settings, spam share, class of 30 — live in `capture_l01.py`).
  The test caught a narration claim the
  numbers did not support ("the three hardest departments"), so run it after every narration edit.
- `statistics/screens/figures/` — figures rasterised from the committed PDFs, cached so a video re-renders later.
- Lecture N: `lectureNN.py` collects the scenes of `lectureNN_s00.py` … (one file per section; it re-tags their
  `__module__`, since manim only renders classes whose module name starts with the absolute-path name it gives the
  file it was handed). `lecture_kit.py` holds what every lecture shares — the narration parser, `LectureScene`
  (say/cue/section_card/hands_on/clear_all), card/frac/die_face/bars_row — and `lectureNN_kit.py` binds it to that
  lecture's approved `narration/lectureNN.md`, numbers and part layout with `bind()`, so the voice reads the approved
  words verbatim: never copy narration into Python. `lecture02_kit.py` adds the 100-student grid, the tree and the
  contingency table used across Lecture 2's sections.
- **Every on-screen word lives in `narration/labels.yaml`**, one file for all lectures (and the shared cards: pause,
  "Keyingi", "N-maʼruza"). Each label has a key and its interchangeable forms per language, the default first; a scene
  shows `label("mean")` or `label("mean", 1)` and never holds label text itself. Reuse an existing key, or add a form
  to it, before coining a new one. After any label change run `uv run python labels.py`: it checks every `label()`
  call against the file (key, form, unused keys, ʻ/ʼ spelling) and rewrites the file in lecture order with a "where
  shown" comment per key. Narration stays in `narration/lectureNN.md`.
- **A label is a term or a name, never a caption** (instructor, 2026-10-25): at most about four words — a diagram
  node, an axis or column title, a chip, a card. Never a sentence of the narration put on screen: the voice already
  says it, and every label is one more item the instructor approves per language (Lecture 2's first draft had 300,
  most of them captions used once). The screen shows the content itself — code, schemas, the articles, numbers,
  diagrams — and labels only name parts of it. Reuse an approved key from an earlier lecture instead of copying it
  again under a new key. Aim for roughly 80–120 labels per lecture.
- **A label is words only, never a value** (instructor's rule). The number comes from the captured data and is set
  beside the words: `tagged(value, words)` when both languages put the words on the same side ("40 talaba",
  "yaroqsiz: 11 / 1000"), as one line split into two objects so they share a baseline. Where the languages order
  them differently ("100 kishidan 1", "9,900 ning 5% i"), show the number as math the languages share
  (`P(kasal) = 1/100`, `5% × 9,900`) with the label beside or under it — never assemble grammar in code. Fixed
  names keep their number ("0-qism", "2-maʼruza", "1-bosqich"). `labels.py` rejects a `{placeholder}` in a label.
- **Building sections in parallel:** each builder keeps its new labels in its own file in a scratch directory and
  renders with `LABEL_DRAFTS=<dir>`; `common.py` merges those files over `labels.yaml` and stops on a key defined two
  ways. Merge them into `labels.yaml` (`labels.write`) before the full build; no parking file survives it (Module 7's
  eight were merged on 2026-11-13). **Key scheme:** `m7lN_<name>` for a word only Lecture N shows (title, parts, pause
  questions, `ref_*`, verbatim `_scr_` text); a plain meaning name (`query`, `retriever`, `index`) for a word several
  lectures show; `m7_<name>` for Module 7's older shared vocabulary; a key of another module with the same words and
  meaning is reused, never copied; two meanings of one English word get two keys named by sense (`top` the numerator,
  `top_rank` the first k). `label()` takes its key as a plain string — a key `labels.py` finds as a string constant in
  a file that calls `label(k)` / `lab(k)` also counts as used (`for k in ("m7l5_retrieve", ...)`), but a loop over data
  keys is clearer as a dict of labels built once (`CUP_NAME` in `lecture03_kit.py`). Seed the full build's voice cache by copying `out/<dev>/media/voiceovers/*` into
  `out/<lecture>/media/voiceovers/` (file names are relative), so no line is voiced twice.
- A section file renders on its own while it is being written:
  `LANG_CODE=uz uv run --frozen manim -ql --media_dir out/l02dev_uz/media lecture02_s04.py S04Table`.

## Lessons (do not re-learn these)
- **Text-only scenes are not a video.** Every scene draws the real data: the 600 salaries as a dot histogram, then as
  sorted bars that level to the mean; the mean as a rectangle whose area is the payroll; the 50 drinkers as a sorted
  row whose middle shifts by half a person. Words on screen are labels, not the content.
- **One video, every language.** Narration lives in `narration/lectureNN.md` and screen words in
  `narration/labels.yaml`, both picked by `LANG_CODE`;
  `common.at()` / `CourseScene.until()` time visuals to sentence starts by character share, since neither voice
  reports word timings.
- **The agent course** (`agents_course*.py`, `narration/agents_course{,_ko}.md`, `labels_agents_course.yaml`) is English
  and Korean, edge-tts (Andrew; InJoon at +20 % with clip edges trimmed, since it reads ~40 % slower and pads 1.2 s),
  no corner mark (`LectureScene.BRAND = False`). Its testbed and runs live in `agents_course/` (see BUILDING.md).
- **Sound in a pause is muted, not re-voiced.** The cloned voice can fill the pause between two sentences with a
  steady buzz (Lecture 1, 19:06: 0.9 s at -20 dB between «…topamiz.» and «Kyu…»). `patch_audio.py at <build> <m:ss>`
  aligns the clip's words, mutes only sound lying between two words near that time, in the cached clip and in the
  built video's audio track (picture copied, length unchanged), and keeps both originals. Noise inside a word is
  refused. `patch_audio.py scan` only lists candidates: a held vowel the aligner squeezed looks the same, so nothing
  is muted unheard.
- **The voice's «yuz» can end in «zh».** Word-final z after «yu» sometimes has its hiss centred at 3-4 kHz («sh»
  band) instead of ~6 kHz («biz» is always clean). It varies with the take, not the flow checkpoint, prompt or
  spelling (tested 2026-10-13). Latin letter names («kyu», «ay kyu ar») are blurred too: four respellings failed both
  recognisers; the spoken term («birinchi kvartil», «kvartillararo oraliq») passed.
- **The cloned voice can stop early on a long run of repeated words** (Lecture 2's line of spelled decimals), and
  its fixed seed repeats the same cut on every retry. Since 2026-11-13 `NavoiyService` voices **every** line sentence by
  sentence (`voice_split.voice_chunks`: cut at . ? ! only, two small sentences of at most 10 words share a request, a
  sentence of at most 3 words joins its neighbour) and joins the pieces with `SENTENCE_GAP_S`; a long whole-line request
  loses words in its middle (Lecture 4: «agent» right 75-82 % up to 55 words, 47 % above). Cache keys carry
  `"split": "sentences-v1"` for Navoiy only; `revoice.py` and the revoice tools cut the same way.
- **The cloned voice can also pause too long inside a line** (2.3 s between two sentences of Lecture 5's 10.9).
  `NavoiyService` now runs `common.cap_pauses` on every clip: silences over 0.8 s shrink to under a second, normal
  breaths (~0.4 s) stay. Clips cached before the fix keep their audio; cap one by hand with `cap_pauses(path)`.
- **The cloned voice can garble or cut off a line while the clip keeps a normal length.** Lecture 3's first line lost a
  phrase to 1.6 s of hiss; Lecture 4's stopped inside its last word. About a fifth of the clips in Lectures 1-5 failed.
  After voicing, run `voice_check.py <build>` (two Uzbek recognisers per clip; fails on a run of 3 missed words, CER
  over 0.15, a lost last word, or a clip still loud in its last 50 ms), then `revoice.py <build>`: it re-voices each
  failure sentence by sentence, tries other seeds where a sentence still fails (the server takes an optional `seed`),
  and replaces the cached clip only if the new take scores better; originals stay in `<build>/revoiced/`. Then
  re-render the scenes it lists and concatenate. Both run in the Navoiy env
  (`~/navoiy-stack/CosyVoice/.venv/bin/python`); `audio_fx.py` holds the clip clean-up they share with `common.py`.
  Recognisers stumble on spoken letters and numbers ("ey karra eks"), so a failure is a lead, not a verdict.
  Two more listeners back them up: **forced alignment** (Meta's MMS aligner in torchaudio) scores every approved
  word against the audio and names the lost ones (the 0:18 garble: 8 words at 0.00), and **DNSMOS** (Microsoft's
  P.835 model, `~/navoiy-stack/models/dnsmos/sig_bak_ovr.onnx`) scores background noise per 2 s window (the 6:17
  hiss: 1.15 of 5; clean speech ~3-4). The aligner also stumbles on dense spelled numbers, so its lost-word run
  fails a clip only when the recognisers lose words too. Softer signals put a clip on the **listen list**:
  `uv run python listen_list.py <build>` writes `<build>/listen_list.md`, each flagged line with its time in the
  final video, for the instructor to hear first. Every check is calibrated on the defects the instructor reported.
- **join_parts.sh prefixes `$PWD`** to its out-dir: call it with paths relative to video/.

## Rules carried over from the decks
Uzbek narration follows **Uzbek translation rules** in the repo-root `CLAUDE.md` (berilganlar, tavsiflovchi, native "we" phrasing, approval before voicing).
Numbers on screen come from a saved raw output, never retyped. Narration spells numbers for the ear while the screen shows digits. One concept per section; problem first, concept as the answer; each section ends with the question the next one answers.
**Explain from several sides, and recap** (instructor, after watching Lecture 4: "explanations are so short, mostly
from one side"). Each core concept gets more than one angle: the intuition in words, the picture, the formula read
aloud, a worked number, and where it helps a contrast or a common mistake. Before a section leans on an earlier idea
(Beta, likelihood, standard error), recap it in a sentence or two. Longer sections are fine.
A pause task may reuse a number the section already showed, the way a teacher repeats a point in class; it does not
have to be new.

## Instructor voice (Navoiy, fine-tuned)
`VOICE_ENGINE=navoiy LANG_CODE=uz JOBS=4 ./render.sh lecture01 h` narrates in the instructor's own voice.
The stack lives **outside the repo** in `~/navoiy-stack/` (CosyVoice @ 074ca6d, Python 3.10, torch 2.3.1+cu121,
Navoiy `emotion_600h_joint.pt`, fine-tuned LLM epoch 1 + flow epoch 12 in `ft/exp/`). Start the server first:
`cd ~/navoiy-stack/CosyVoice && .venv/bin/python ../work/tts_server.py 8765` — it loads the model once; `NavoiyService`
in `common.py` POSTs each line to it. Stop it by PID, never `pkill -f` (the pattern matches your own shell).

Lessons from building it:
- **Instruct mode is the wrong cloning mode.** `inference_instruct2` deletes the prompt's speech tokens, so rhythm and
  intonation come from the model's training speakers. `inference_zero_shot` with the prompt's exact transcript keeps them.
- **The prompt recording matters as much as training.** A phone recording scored 0.60 speaker similarity to the lecture
  voice; a lecture clip scored 0.80 with no training at all. The clone copies mic and room along with the voice.
- **Stock Whisper cannot transcribe spoken Uzbek** ("berenchi qorub" for "birinchi guruh"). Use Kotib/uzbek_stt_v1 and
  islomov/rubaistt_v2_medium, and keep only clips where the two agree (CER <= 0.05).
- **Strip `step`/`epoch` from Navoiy's checkpoint before training** — it carries step 89999, which train.py reads and
  which would put the LR schedule 90k steps in.
- **The LLM overfits fast on ~50 min**: 99.7% train accuracy by epoch 29, dev loss best at epoch 1. Save every epoch and
  choose by dev loss. Flow dev loss is noisy (random t and prompt length per eval) — treat its "best" as approximate.
- **CosyVoice2 flow training needs a patch** for clips not a multiple of 40 ms (25 Hz tokens vs 50 Hz mel). See
  `~/navoiy-stack/CosyVoice/cosyvoice/flow/flow.py` vs `flow.py.orig`.
- The TTS server runs from another directory, so the service must send it **absolute** output paths.
- **English in the instructor's voice (tested 2026-10-12, not yet used; English is on hold by the instructor's
  choice):** the fine-tuned LLM no longer reads English (Whisper heard gibberish), and English respelled in Uzbek
  orthography drops whole sentences. The stock CosyVoice2 LLM with the fine-tuned flow (epoch 12),
  `inference_cross_lingual(text, prompt_wav)`, was word-perfect under Whisper large-v3 with speaker similarity 0.63
  (the Uzbek clips score ~0.67, two real recordings ~0.80). A true English fine-tune would need 30-60 min of the
  instructor reading English.
