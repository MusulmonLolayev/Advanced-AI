---
name: uzbek-narration
description: Drafts and revises the Uzbek (Latin) narration, on-screen labels and slide text for this course's lecture videos so they read as spoken by the instructor, not as a translation. Use whenever you translate English narration or labels into Uzbek, rewrite or review an Uzbek line in video/narration/*.md or labels.yaml, or are asked to check Uzbek for terminology, register or numbers. Covers the draft, reviewer and revision passes, the checklist, the error catalogue and the mechanical check script.
---

# Uzbek narration

The rules are in `CLAUDE.md`, section "Uzbek translation rules". That section is the authority: terminology
(Lectures 1-7 and the Module 7 law terms), "we" not "you", spoken Latin letters, orthography, numbers, the approval
rule. Read it before drafting; this skill does not copy it. It adds the method, a checklist, the mistakes seen in
practice, and `check_uz.py`.

Two rules from CLAUDE.md that models forget most often:
- **An approved line is not a reference translation.** The instructor approves under time pressure; approved text
  can hold a weaker word (action space was approved as «harakatlar toʻplami», the term is **harakatlar fazosi**).
  Use approved lines for context and for the instructor's recorded corrections, never as the answer to imitate.
- **The instructor approves every Uzbek line** before the final video. Show the draft with the English alongside,
  list any new term, and record decisions in CLAUDE.md. Never mark a line approved yourself.

## When it applies

Drafting Uzbek from English narration, labels or slide text; revising a line the instructor flagged; reviewing a
draft before showing it. For a whole lecture, work in batches of about 20 lines, each with the line before and
after as context.

## Method (four passes)

Measured with a blind pairwise judge (a fresh Sonnet call, both orders, a tie when the orders disagree).
Dev set, 40 lines, against the plain rules-only pass: the rich pass 16 wins / 20 ties / 4 losses; plain pass plus a
reviewer and revision 12 / 28 / 0; reviewer added on top of the rich pass changed 1 line in 40. Held-out test, 40
lines, rich pass without any test-line corrections in the prompt, against the plain pass: 9 / 20 / 11, i.e. no
measurable gain. What the dev gain was made of: wrong decimal denominators, missing ʻ, glued letter names, which the
plain pass sometimes makes and the checklist removes; the test lines had none of those. What the judge penalised in
the rich pass on the test: an added «yaʼni», a dropped intensifier («exactly»), a vaguer noun (see catalogue 21).
So the honest summary: the rich pass and the reviewer remove hard errors and elliptical endings, and do not make
already-good text better. Use them for the safety net, expect no more, and keep the judge as a check on the prompt.

**The instructor's own ranking overrides the judges** (2026-11-11, blind, 15 lines, three versions each: Opus with
this method, Gemma 4 26B, the old draft): the instructor chose Gemma's fuller, connected sentences 13 times, Opus's
compressed ones twice, the draft never; both model judges had ranked Opus first. So the target is the fuller
sentence: «… eʼlon boʻlib, … tuzilishini oʻz ichiga oladi», «Keyin argumentlarga oʻtamiz», «Biroq», «Yaʼni». A model
judge that rewards terseness is wrong for this course; judge against the instructor's choices.

1. **Meaning first.** Restate the line in plain words to yourself: facts, numbers, logic, who does what. Nothing
   added, nothing dropped.
2. **Draft as the instructor would say it aloud.** Short active clauses, "we", verb last, the small connectives
   (chunki, yaʼni, biroq, demak, xoʻp endi). Spoken but academic: full, connected sentences that link their clauses
   (-ib, boʻlib, oʻz ichiga oladi), no slang, no ellipsis. Fuller beats compressed (the instructor's ranking above).
   Give the model the previous and next English line (and the previous Uzbek) for flow and pronouns, and tell it
   the previous Uzbek is not a model to imitate. Give it the glossary and the catalogue below.
3. **Independent reviewer pass.** A fresh subagent (Agent tool, `model: "sonnet"`) that sees only the English, the
   Uzbek, the checklist, the catalogue and the CLAUDE.md terminology, never the drafting conversation. It returns
   `ok` or concrete issues per line with a replacement fragment. Template below.
4. **Revision pass.** Another fresh call fixes only the flagged issues. Apply its output only for lines the reviewer
   flagged; keep every `ok` line byte for byte. Re-read each changed line: a fragment swap can break the grammar
   (a replaced word may need its suffix changed), and a reviewer can push a rare synonym over the established term.

Then run `check_uz.py` on the result. Send the instructor the lines that changed from any earlier approved text,
and every new term.

## Checklist (every line)

1. Meaning and every number exactly as in the English; nothing added or dropped.
2. Numbers spelled out, no digits: ordinals for articles and years ("bir yuz sakson ikkinchi modda", "ikki ming
   yigirma toʻrtinchi yilda"), decimals with the right denominator (see 14 below).
3. CLAUDE.md terms and the glossary; newer decisions win over older tables in the narration files.
4. No viewer imperatives (tanlang, yozing, qarang): "we" forms. Only the pause card says "Videoni toʻxtating".
5. No calque of English structure, no conversational ellipsis; full connected sentences, not telegraphic ones.
6. Latin letters spoken as separate words by their English names (eks, en, pi); in the cloned voice say the term
   where it would blur (birinchi kvartil). The screen shows the symbol.
7. Code, tool and on-screen names untouched (`search[...]`), quotes as «…».
8. oʻ gʻ with U+02BB, ʼ with U+02BC, no Cyrillic or Turkish letters; no missing ʻ in oʻ/gʻ words.
9. Labels: words only, quantity not thing ("farzandlar soni"); reuse a term already in `labels.yaml`.
10. It sounds like speech. Read it aloud once.

## Error catalogue (bad -> good)

Sources: [I] instructor's recorded corrections in `git log -p -- video/narration/`, [R] CLAUDE.md, [M] mistakes
seen in model drafts. Excluded as not the instructor's: m7_lecture02 lines 4.25-4.29 saved 2026-11-08. The m7
lecture 1 edits of 2026-10-23 mix the instructor's fixes (pipeline, "Har bir qadamda", "shuki", "boʻladi") with
machine-style rewrites ("Ushbu", "(mixed loop)", digits "2023-yilda"); only the first kind is used here.

1. [R] data: «maʼlumot» -> «berilganlar». "yangi maʼlumot" -> "yangi berilganlar"; "Bu nominal maʼlumot" ->
   "Bular nominal berilganlar". Maʼlumot is only information.
2. [R] law: «182-maqola» -> «bir yuz sakson ikkinchi modda» (the instructor added «bir» before «yuz»);
   «Mehnat Kodeksi» -> «Mehnat kodeksi»; a law is «qonun».
3. [I,R] «konveyer» -> «pipeline»; «moda» -> «mod»; «siljimagan» -> «tarafkash boʻlmagan»; «tavsifiy» ->
   «tavsiflovchi»; «harakatlar toʻplami» -> «harakatlar fazosi».
4. [I] Latin letters, separate words: "x bir" -> "eks bir"; "enga boʻlamiz" (glued) -> "en ga boʻlamiz"; "eks va uayning
   kovariatsiyasi" -> "eks bilan uay ning kovariatsiyasi"; "kyu bir" or better "birinchi kvartil".
5. [R] imperatives: "Tanlang va yozing" -> "Tanlaymiz va yozamiz"; "Qarang" -> "Keling, qarab chiqaylik".
6. [R] ellipsis: "Bizniki uchta." -> "Bizda bu toʻplam uchta harakatdan iborat."
7. [R] telegraphic: "Keyin argumentlar." -> "Keyin argumentlarga oʻtamiz."; "Bu …ning taʼrifi: a, b, c." -> "U …
   boʻlib, a, b va c ni oʻz ichiga oladi." (the instructor's ranking; connectives and linked clauses are not padding).
8. [R] calque "X ga ega": "maʼnoga ega emas" -> "maʼnosi yoʻq"; "aniq taʼrifga ega" -> "aniq taʼrifi bor";
   (but "oʻz ichiga oladi" for "contains / consists of" is fine: the instructor chose it).
9. English noun-phrase arithmetic: "Qirq karra qirq besh boʻlinsin yuz" -> "Qirqni qirq beshga koʻpaytirib,
   yuzga boʻlamiz". (The instructor's own "Toshkent qoʻshuv Samarqand, va boʻlamiz ikkiga" for a literal sum is fine.)
10. [I] definitions: English "is called / we call" -> "deb ataladi / deymiz": "Bu — dispersiya" -> "Mana shu
    dispersiya deb ataladi"; "Bunday ketma-ketlikni pipeline deymiz". A dash between short parallel items ("Qon
    guruhi — nominal") is normal, do not flag it.
11. [I] "Bir qadamda tanlash mumkin boʻlgan harakatlar" -> "Har bir qadamda ..."; "Eng muhim nuqta shu:" -> "...
    nuqta shuki:"; "xavfsizlik chegarasi aynan shu yerda" -> "... shu yerda boʻladi".
12. [I] Case endings for in/on/with: "Mashina: oʻn sakkiz" -> "Mashinada: oʻn sakkiz".
13. [I] Spoken connectives: "Mediana — beshinchisi, qirq yetti." -> "Mediana beshinchisi, yaʼni qirq yetti."
14. [M] Decimals: one digit after the point "oʻndan", two "yuzdan", three "mingdan". 0.5 -> "nol butun oʻndan besh";
    0.49 -> "nol butun yuzdan qirq toʻqqiz"; 0.816 -> "nol butun mingdan sakkiz yuz oʻn olti" (a draft wrote "yuzdan
    sakson bir yarim": wrong). Copy figures from the English; never re-derive.
15. [M] Missing ʻ changes the word: "oʻn sakkiz" (not "on"), "oʻttiz" (not "ottiz"), "boʻron", "boʻy".
16. [R] "number of children" -> "farzandlar soni" (the quantity, not the thing).
17. [M] A raw English word where Uzbek has a plain one: "retrieval ishlatadigan" -> "qidirishdan foydalanadigan".
    Kept as is: agent, token, prompt, pipeline, softmaks, and the glossary names.
18. [I] possessive "we": "Bugungi savol oddiy" -> "Bugungi savolimiz oddiy"; "ikkinchi maʼruzani tugatamiz" ->
    "ikkinchi maʼruzamizni tugatamiz"; greeting "Assalomu alaykum, aziz doʻstlar".
19. [M] Abstract English subject stiff in Uzbek -> a "we" or human clause, when that is how it is said.
20. [M] Dropped or added content: "and a third one if it must" -> "kerak boʻlsa uchinchisini ham".
21. [M, seen in the held-out test] Fidelity over polish: keep intensifiers and qualifiers (exactly, only, all, whole),
    do not add a fact or gloss the English lacks, do not swap a specific noun for a vaguer one. Connectives (yaʼni,
    biroq, demak) that make the logic audible are welcome; a closing «Keyingi boʻlimda.» becomes a full clause.

## Reviewer pass template

Prompt for the fresh subagent (put the checklist, catalogue and the CLAUDE.md "Uzbek translation rules" text in
the same prompt; give it only `id`, `en`, `uz` per line):

> You are a strict native-speaker editor of Uzbek (Latin script) for a university course. The Uzbek lines are
> narration read ALOUD in video lectures, translated from the English line given with each. You see only the
> English and the Uzbek. Check in this order: (1) meaning, anything added, dropped or changed, wrong numbers
> (decimal denominators); (2) terminology against the glossary and catalogue; (3) register and naturalness:
> calques, ellipsis, telegraphic compression, a sentence a native lecturer would not say; (4) viewer imperatives;
> (5) letters spoken as words, code names untouched, orthography. Be conservative: a dash between short parallel
> items, a missing copula in a short spoken clause or a synonym choice are not issues. Flag only what a native
> lecturer-editor would change. Output JSON `{id: "ok" | "issue 1: what is wrong -> replacement fragment; ..."}`.

Reviser prompt: "Return `ok` lines unchanged, character for character. Otherwise fix only the flagged issues,
changing as little as possible. If a flagged issue is wrong, leave that part alone. Output `{id: final_line}`."

## Mechanical check

```bash
python3 .claude/skills/uzbek-narration/check_uz.py lines.json --field out   # JSON or JSONL; list of {id, out, en}, or {id: text}
```

Flags: maqola, maʼlumot, tavsifiy, moda, siljimagan, konveyer, harakatlar toʻplami, Cyrillic/Turkish letters, wrong
apostrophes, digits, a lone Latin letter, acronyms (the voice says the term), English stop-words, viewer imperatives
(known verb stems + -ing/-ang forms; the genitive -ning is not matched; "Videoni toʻxtating" is allowed), «X ga ega»
calques, «siz», conversational «Bizniki», a decimal denominator that differs from the English "point" digits
(needs the `en` field), oʻ-less «ottiz». It reads text, not meaning: every hit is a flag for a human, e.g. «maʼlumot»
is right when it means information, and a digit is right inside a code name. It cannot see glued letter names
("enga") or a wrong but well-formed number; the reviewer pass covers those.

## Pitfalls

- The model that drafts also approves its own line too easily: keep the reviewer a separate call without the draft's
  reasoning, and give it the English.
- A reviewer told to find issues will invent them (it flagged dashes the instructor uses). Say "be conservative".
- Judge by running a blind pairwise comparison (both orders, tie when the orders disagree) rather than by eye, when
  tuning the prompt; and tune on lectures that are not the ones you will translate next, to avoid fitting to them.
- Names in the glossary tables of older narration files can lag CLAUDE.md. CLAUDE.md wins; flag the old word.
