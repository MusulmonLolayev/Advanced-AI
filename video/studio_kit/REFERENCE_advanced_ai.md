[11/13/26 18:57:12] WARNING  SoX could not be found!              __init__.py:10
                                                                                
                                 If you do not have SoX, proceed                
                             here:                                              
                                  - - -                                         
                             http://sox.sourceforge.net/ - - -                  
                                                                                
                                 If you do (or think that you                   
                             should) have SoX, double-check your                
                                 path variables.                                
                                                                                
# Helper reference: Advanced AI (Modules 0 and 7)

A scene piece has no imports. Its namespace holds Manim's names, the base helpers below, this workspace's library, `label(key)` (screen words from labels.yaml) and `N` (the lecture's numbers, `N["name"]`). `s` is the scene (`s.say`, `s.cue`, `s.play`, `s.wait`, `s.add`, `s.remove`, `s.clear_all`), `shared` the dict that carries named objects between scenes (listed in NEEDS / LEAVES). A helper returns a mobject (a VGroup whose parts are indexed as written in its docstring) unless said otherwise.

## Style constants

`RLBLUE RLGREEN RLORANGE RLRED` (the deck's colours), `GOOD` (green), `BAD` (red), `HILITE` (orange), `SAFE` = 0.45 (the edge margin), `MONO` (code font), `LIMIT_X = 6.95`, `LIMIT_TOP = 3.85`, `LIMIT_BOTTOM = -3.28`: what stays on screen lies inside these.

## Base helpers

Generic drawings, the same for every workspace.

### Text

**`txt(text, size=32, color=WHITE, weight='NORMAL')`**

Text in the course font (the build language's own family where the script needs one). `size` is the font size, `weight` NORMAL or BOLD. Words come from label(key) or the data; a `{placeholder}` left unfilled stops the render.

```python
den = txt(label("grand_total"), size=34)
```

**`tagged(value, words, after=True, size=32, color=WHITE, weight='NORMAL', value_color=None, value_weight=None)`**

A number and its label on one line, as two objects (value, words). The value comes from
the data, the words from labels.yaml: a label never holds a number. Use it only where both
languages put the words on the same side of the number ("40 talaba" / "40 students");
where they differ, show the number as math with the label under it.

Typeset as one Text and split, so the two parts share a baseline.

```python
lab_w = tagged(NINE[-1], f"{label('included')}:", size=28)
```

**`mono(text, size=20, color=WHITE, width=None)`**

Monospace text (code, ids, JSON), wrapped to `width` characters when given. Never a label.

```python
lib2 = mono(label("m7l2_scr_outlines"), size=24)
```

**`short(text, n)`**

`text` cut to at most n characters, ending in an ellipsis when it was longer.

```python
schema = code(fill(label("m7l2_scr_schema_card"), desc=short(label("m7l2_scr_desc_search"), 40)).split("\n"), size=22)
```

**`wrapped(text, width=28)`**

`text` broken over lines of at most `width` characters (for a narrow column). Returns a str.

```python
then = wrapped(label("counts_in_a_sample_we_measured"), size=30, color=GREY_B)
```

**`fit(m, width=12.4)`**

Shrink mobject `m` to `width` if it is wider (nothing may reach the frame edge). Returns m.

```python
worse = fit(txt(label("m7_worse"), size=24, color=RLRED), 6.0)
```

**`squeeze(m, left=-6.8, right=6.8)`**

Shrink `m` only when it sticks out of [left, right], keeping the edge that stays inside. Returns m.

```python
lab = squeeze(txt(label("m7l5_speaks_of_group"), size=24, color=GREY_B).next_to(cc, RIGHT, buff=0.8))
```

**`calc(rows, size=30, color=WHITE, buff=0.3)`**

Arithmetic rows (strings the scene builds from N, never typed): one Text each, left-aligned, to reveal in turn.

```python
rows = calc(["P(ℓ ≥ j) = P(U ≤ e^(−j/m_L))", "= e^(−j/m_L)"], size=44).move_to(UP * 0.6)
```

**`rows_of(items, size=26, color=WHITE, buff=0.4)`**

Plain lines of words (labels), left-aligned under each other.

```python
part0 = rows_of([(mini_density, label("summary_density")), (mini_cdf, label("summary_cdf"))])
```

**`bullets(texts, size=30, buff=0.35, mark='#F4BD70')`**

A recap list: one line per idea, a small square in front of each.

```python
measure = bullets([label("ac_measure_recall")], size=30).next_to(table, DOWN, buff=0.7)
```

**`info(text, size=20)`**

Small note pinned near the bottom, inside the edge-safe margin.

```python
ill = info(label("illustration"))
```

**`title_card(line1, line2=None, color='#3A35B7')`**

A big title and an optional second line, stacked. Returns a VGroup.

```python
card = title_card(label("m7l1_title"), label("m7l1_subtitle"))
```

**`pause_card(steps, note=None)`**

The 'Videoni toxtating' card: the pause label and a numbered list of step labels. Returns a VGroup.

```python
card = pause_card(label("m7l4_pause_sees"))
```

**`pause(steps)`**

The pause card for a list of step labels, fitted to the frame.

```python
card = pause([label("m7l1_pause_99")])
```

### Boxes and tags

**`box(label, color='#3A35B7', width=3.2, height=1.1, size=26)`**

A rounded frame with a label shrunk to fit its width. Returns VGroup(rect, text). Prefer node() or tile(): they keep one text size.

```python
q1 = box(label("rain_tomorrow_q"), color=RLBLUE, width=4.4, height=1.1, size=30)
```

**`node(text_, color='#3A35B7', width=2.4, height=0.9, size=26)`**

A labelled rounded box at one text size (the words shrink only if they do not fit). Returns VGroup(rect, text).

```python
q = node(label("m7_question"))
```

**`tile(text, color='#3A35B7', width=None, height=0.9, size=26, text_color=WHITE)`**

A labelled box that grows to its words unless `width` is given; the words keep their size. Returns VGroup(rect, text).

```python
head = tile(label(name), color=c, width=3.9, size=24)
```

**`chip(text, color='#3A35B7', size=22, pad=0.2)`**

A small rounded tag around a word. Returns VGroup(rect, text).

```python
a = chip(label("m7_final"), color=OKC, size=32)
```

**`pill(text, color, size=20)`**

A bold coloured word in a pill-shaped outline. Returns VGroup(rect, text).

```python
g = pill(label("ac_s4_yes"), GOOD, size=22)
```

**`slip(text, color=GREY_B, size=24, width=5.0)`**

A request or quote on a slip of paper: plain text in a filled rounded box, shrunk to `width`. Returns VGroup(rect, text).

```python
said = slip(label("m7l2_scr_prose_request"), size=20, width=5.2)
```

**`card(label, value=None, color='#3A35B7', width=2.9, height=1.5, size=26)`**

A data card: the variable's name, and one example value under it.

```python
card(label("mode", 1), label("categorical"), color=HILITE, width=4.0, height=2.3, size=30),
```

**`hypo(group, note=True, pad=0.25)`**

A dashed frame and the caption "hypothetical" around material that only shows a SHAPE (a sketch, an example), not a
recorded result. Returns VGroup(frame, group, caption).

```python
hyp = hypo(VGroup(txt(label("m7_action"), size=22, weight=BOLD, color=GOOD), act_).arrange(DOWN, buff=0.25))
```

**`tick(size=0.32, color='#5FA0A4')`**

A check mark, about 2*size wide.

```python
VGroup(tick(0.3), txt(label("m7l2_guaranteed"), size=24, color=GOOD)).arrange(RIGHT, buff=0.3)
```

**`cross(size=0.32, color='#D6455D')`**

A cross mark, about 2*size wide.

```python
t2 = VGroup(chip(label("m7l8_demo"), color=RLRED, size=30), cross(0.4)).arrange(DOWN, buff=0.4)
```

**`check_row(text, ok=True, size=26, color=WHITE)`**

A tick (or a cross when ok is False) and a line of words.

```python
ver = check_row(label("verifier"), ok=False, size=26)
```

### Arrows and rows

**`arrow_between(a, b, color=GREY_B, buff=0.12)`**

An arrow from the right side of mobject a to the left side of b.

```python
arrow = arrow_between(ret[0], out, color=HILITE)
```

**`flow_row(items, color='#3A35B7', size=24, buff=0.7, width=None, height=0.9)`**

Tiles left to right with arrows between. `items` are label strings (made with tile()) or ready mobjects.
Returns VGroup(boxes, arrows); the two parts are also .boxes and .arrows.

```python
boxes, arrows = flow_row([label(k) for k in names], color=LBLUE, size=28, buff=0.6, width=2.6)
```

**`column(rows, buff=0.18, left=-6.5, top=2.7)`**

Mobjects left-aligned under each other, from the top left of the frame (left, top).

```python
dense = column(label("ac_dense"), LBLUE, ranking(1))
```

**`layers(texts, width=6.4, height=0.62, size=24, colors=None, buff=0.1)`**

Labelled bars stacked bottom-up (texts[0] at the bottom): a road map, the layers of a system. One font size for all rows.

### Bars and charts

**`seg_bar(parts, width=10.0, height=0.6, total=None, color=GREY_B)`**

A frame of `total` units and the consecutive segments `parts` = [(amount, color)] inside it (a context window, a budget).
Returns VGroup(frame, seg, seg ...); the frame is [0]; a zero segment is an empty VGroup.

```python
long_ = seg_bar([(1, TRACE)], width=3.0, height=0.3, total=1)
```

**`bar_with_text(parts, left=None, right=None, **kw)`**

A seg_bar with a mobject on its left and/or right (a name, a note). **kw go to seg_bar.

```python
bar = bar_with_text([(N["turn_cached"], CACHED), (N["turn_new"], NEWTOK)], width=10.5, total=SCALE).move_to(UP * 0.7)
```

**`hbar(name, value, total, color='#5FA0A4', width=6.0, height=0.5, number=None, name_size=24)`**

A horizontal bar of `value` against `total`, its name on the left and its number (from the data; default value with
thousands separators) on the right. `name` is a label string.

```python
b1 = hbar(label("m7l4_single_agent"), N["single_bill"], N["single_bill"], color=GREY_B, width=6.0)
```

**`bars(pairs, fmt, height=3.2, width=0.9, step=1.6, base=-2.3, color='#8C88F0', vmax=None, size=26)`**

Column chart: `pairs` = [(label string or mobject, value)] as bars on a floor, the value above each (text from fmt(value)),
the label below. Returns (rects, tops, labs, floor): four groups to add and animate.

```python
b = bars((P_BIKE, P_NOBIKE))
```

**`bars_row(values, base=-2.4, height=2.7, step=1.05, width=0.72, vmax=None, color='#3A35B7', labels=True, size=28)`**

Values as a row of bars on a floor, with the number above each bar.

```python
bars, nums, floor, k, xs = bars_row(NINE, base=-2.6, height=2.4)
```

**`window_box(width=3.6, height=2.6, color=GREY_B, name=None, size=22)`**

A plain frame, optionally named on top. Returns VGroup(frame[, name]).

```python
box_ = window_box(5.0, 2.8, name=label("context_window")).move_to(UP * 0.2)
```

**`blocks_in(box_, count, color='#5FA0A4', height=0.28, gap=0.07, start=0)`**

`count` thin blocks stacked from the bottom of the frame `box_` (a window_box()[0]), the first at index `start`.

```python
stack = blocks_in(box_[0], 8, color=TRACE)
```

### Tables, code, figures, math

**`grid_table(rows, col_widths, size=22, head=None, row_h=0.62)`**

A small table: `rows` = [[cell text or mobject, ...]], `col_widths` in scene units, left aligned, `head` an optional header row
(bold grey). Returns a VGroup of rows (each a VGroup of cells).

```python
tab = grid_table(rows, [1.6, 5.4, 5.0], row_h=0.8)
```

**`code(lines, size=20, width=None, buff=0.1, color=WHITE)`**

Monospace lines, one object each, left-aligned (reveal them one by one, light one with lit_line). `lines` may hold
(text, color) pairs. `width` shrinks the block to fit. Leading spaces are kept as a shift (Manim's Text drops them).

```python
old = code([label("m7l2_scr_api_old")], size=30)
```

**`code_frame(rows, color=GREY_B, pad=0.25)`**

The rounded dark panel behind a code block. Returns VGroup(panel, rows).

```python
made = code_frame(code(label("m7l2_scr_made_shape").split("\n"), size=26, color=HILITE))
```

**`lit_line(rows, i, color='#F4BD70')`**

An animation lighting line i of a code block: self.play(lit_line(rows, 2)).

```python
s.play(FadeIn(rows[1]), lit_line(rows, 1), run_time=0.6)
```

**`figure(topic, name, height=4.6, dpi=300)`**

Load a chart the figure scripts already produced.

The PDF written by generate_*_graphics.py is the single source of truth; we
rasterise it once at high DPI and cache the PNG in screens/figures/ so a
video can be re-rendered later even if the script changes. Manim's SVG
parser rejects matplotlib's SVGs (paths with no "d" attribute), and video is
a raster medium anyway, so nothing is lost.

**`frac(a, b, size=44, color=WHITE)`**

A small fraction a/b as MathTex (\tfrac), for numbers shown as math. Returns MathTex.

```python
parts = [txt(name, size=28, weight=BOLD, color=color), frac(a, b, size=40)]
```

### Brand

**`brand_mark()`**

Small persistent mark, inset from the corner to stay edge-safe.

**`brand_outro()`**

The closing card: course name, tagline, url and e-mail. Returns a VGroup.

```python
s.play(FadeIn(brand_outro()), run_time=1.0)
```

## Library helpers

Specific to this workspace's subject (the course kits, `video/*_kit.py`). The source file is named under each entry; a name defined in several kits shows the first one.

### `actions_box(names=None, size=26)`

The class agent's whole action space (D["actions"], from its own reply), in a closed box.

```python
box_ = actions_box().move_to(UP * 0.6)
```

_defined in `m7_lecture08_kit.py`_

### `agent(name, color=SUB, width=2.6, height=0.9, size=24, loop=True)`

An agent as a labelled box; `loop` draws a small circular arrow just above its top-right corner, clear of the name (it runs its own loop).

```python
ver = agent(label("verifier"), color=VERIF, width=2.8, loop=False)
```

_defined in `m7_lecture04_kit.py`_

### `answer_card(i, width=5.4, size=20)`

The i-th of the four answers (D["four"]) on a slip, on two lines when long: its text and its citation, as the slide's table gives them.

```python
a = answer_card(i, width=6.2, size=24).move_to(LEFT * 3.4 + UP * 1.7)
```

_defined in `m7_lecture08_kit.py`_

### `answer_doc()`

The answering article as the corpus stores it: (heading line, [paragraphs]) of this build's law.

```python
heading, paras = answer_doc()
```

_defined in `m7_lecture05_kit.py`_

### `arrow(a, b, color=WHITE, buff=0.12, sw=4)`

```python
a1 = arrow(art.get_right(), v.get_left())
```

_defined in `m7_lecture06_kit.py`_

### `article_card(aid, phrase=None, chars=260, width=10.5, size=20, lead=80, text=None, head=None)`

A real provision: its number and title, then the start of its text (or of `text`, one paragraph of it) with
`phrase` lit.

```python
result = article_card(*FACT["week"], chars=170, width=8.0, size=18)
```

_defined in `m7_lecture01_kit.py`_

### `article_stack(n_shown=5, color=GREY_B, width=1.6, height=0.4)`

A stack of article slips (the document store): a few drawn, offset, the front one named by the caller.

```python
bodies = [kv_table(size=18), article_stack(4, width=1.6, height=0.35), episodes()]
```

_defined in `m7_lecture03_kit.py`_

### `big_card(aid, phrase=None, text=None, chars=120, size=22, wrap=30, lead=40)`

A real provision as a card whose body is set large (Lecture 1's article_card wraps at 64 characters and shrinks): its id and title, then the start of its
text (or of `text`) with `phrase` lit.

```python
c1 = big_card("183", phrase="415-moddasi", chars=110, size=21)
```

_defined in `m7_lecture08_kit.py`_

### `bike_bus_table(**kw)`

```python
tb = bike_bus_table(size=30)
```

_defined in `lecture02_kit.py`_

### `bubble(role, text, max_chars=46, max_rows=4, size=20)`

One message of a real conversation. role: 'user' (customer, left), 'assistant' (agent, right),
'call' (a tool call, monospace), 'tool' (a tool result, monospace, dim). Long text is cut with '…'.

```python
q = bubble("user", label("ac_s5_question"), size=24).move_to(LEFT * 3.6 + UP * 1.8)
```

_defined in `agents_course_kit.py`_

### `cells(width=7.2, height=3.4, per_cell=7, seed=3)`

IVF: a 3 x 2 grid of cells, each with a centroid and a few vectors. Returns a VGroup with .cells (list of rectangles),
.centroids, .dots (per cell, list of lists) and .query (a dot in the middle cell's lower half) attached.

```python
g = cells().move_to(DOWN * 0.1)
```

_defined in `m7_lecture07_kit.py`_

### `chat_messages(messages)`

[(role, text)] for bubble(): a real trajectory's messages, each tool call on its own row.

```python
ROWS = chat_messages(OK_RUN["messages"])
```

_defined in `agents_course_kit.py`_

### `chat_panel(rows, width=11.5, size=20, max_rows=3, buff=0.18)`

Bubbles for (role, text) rows, customer on the left, agent and its calls on the right, top to bottom.

```python
page1 = chat_panel(look, size=18, max_rows=2, width=12).next_to(head, DOWN, buff=0.35)
```

_defined in `agents_course_kit.py`_

### `code_panel(fname, start, end=None, size=24, width=12.5, tag=None)`

Lines of the real file code/<fname> (or a path under video/agents_course/), syntax highlighted, with their
true line numbers and the file name on top. tag: "run" or "shown". At most 18 lines.

The panel uses the frame: it is as large as fits in `width` units and the frame's height, so short lines get a
big font (up to ~44 px capitals at 1080p) and only long lines shrink it (at size 24 a capital is 33 px; a
~95-character line still gets ~21 px). Centred; move it if the scene needs room beside it.
Returns a VGroup(title, code); code.code_lines[i] is the i-th shown line (for highlight()).

```python
panel = code_panel("common.py", "def client", "api_key=os.environ", size=22, tag="run")
```

_defined in `agents_course_kit.py`_

### `curve_axes(width=7.0, height=3.6)`

Axes for the schematic position curves: relative position 0..1 on x (first, middle, last), accuracy on y, no numeric ticks
(the curves are a sketch of the shape, not data).

```python
ax = curve_axes(8.0, 3.2).move_to(UP * 0.5)
```

_defined in `m7_lecture03_kit.py`_

### `curve_graph(ax, cv, color)`

One schematic curve (N["curves"][i]) on `ax`: a line through the captured points, with a dot per passage.

```python
g10 = curve_graph(ax, short_, GOOD)
```

_defined in `m7_lecture03_kit.py`_

### `cut_row(chunks, total, width=10.0, height=0.55, name=None, gap=0.04, ends=True)`

One way of cutting the answering article (a row from D["fixed"] / D["sentence"] / …): boxes as wide as their characters,
green where a chunk holds both halves of the clause (answers alone), orange where it cannot, with its character count inside.

```python
fx = cut_row(D["fixed"], D["doc_chars"], width=9.0, name=label("m7l5_fixed_size")).move_to(UP * 1.2)
```

_defined in `m7_lecture05_kit.py`_

### `defcard(name, body, color=ORCH, width=5.8, height=2.0, size=22)`

A framed definition: the term in bold on top, its body (a label, wrapped) under it.

```python
defcard(label("m7l4_subagent"), label("m7l4_def_subagent"), color=SUB),
```

_defined in `m7_lecture04_kit.py`_

### `deleg_diagram(width=3.0)`

The slide's pattern: the orchestrator on top, retriever, drafter and verifier under it, arrows both ways.
Returns VGroup with .orch, .subs (retriever, drafter, verifier), .arrows.

```python
d = deleg_diagram()
```

_defined in `m7_lecture04_kit.py`_

### `doc_box(lines, width=7.0, size=18, title=None, color=SOFT, chars=None)`

A framed block of real text: `lines` (strings from the corpus), wrapped, in a rounded frame; `title` is a heading above.

```python
s_ = doc_box([short(para, 150)], width=6.2, size=20, title=ref(ANSWER)).move_to(RIGHT * 3.4 + UP * 0.8)
```

_defined in `m7_lecture05_kit.py`_

### `doc_card(text, color=RLBLUE, width=3.2, size=20, height=0.8)`

_defined in `m7_lecture08_kit.py`_

### `doc_slip(i, size=20, width=3.6, color=GREY_B, height=1.5)`

A sample provision as a slip: its id and its real title, wrapped at a fixed text size; every slip has the same size.

```python
arts = doc_slip(TARGET, width=2.4, size=18)
```

_defined in `m7_lecture06_kit.py`_

### `dots(n, per_row=40, r=0.045, color=GREY_B)`

n small dots in rows (the chunks of a corpus).

```python
stack = dots(300, per_row=30).scale(0.9).move_to(LEFT * 3.5 + UP * 0.4)
```

_defined in `m7_lecture05_kit.py`_

### `down_up(down, up, size=20, width=3.4)`

Two lines under a subagent: what goes down, and what comes up (both screen words, from labels).

_defined in `m7_lecture04_kit.py`_

### `draft_tag()`

The corner tag every frame of the draft carries.

_defined in `m7_lecture01_kit.py`_

### `entry_card(width=6.4, size=20, with_verdict=False)`

One episodic entry as the Monday session would write it: what was asked, the articles cited, whether it was answered.
Built from the recorded run q1_week: the question is Lecture 1's label, the articles are N["entry"]["cited"]
(the write itself is not recorded: pair it with rec()).

```python
entry = entry_card(size=22).move_to(LEFT * 3.2 + UP * 0.6)
```

_defined in `m7_lecture03_kit.py`_

### `flat_bar(parts, width=10.5, height=0.7, same_color=None)`

The context window as one flat bar: [(weight, color, name)]. With same_color every segment is drawn in it (the point: nothing tells them apart).

```python
return flat_bar([(w, c, label(k)) for w, k, c in SEGS], width=10.5, same_color=same)
```

_defined in `m7_lecture08_kit.py`_

### `four_cuts(width=8.0, gap_y=0.95, with_parent=True)`

The answering article cut four ways, as rows (D["fixed"], D["sentence"], D["semantic"], D["hier"] + the parent): VGroup of
cut_row groups, each with its name at the left; .rows is the list in that order, .parent the parent bar (or None).

```python
cuts = four_cuts(width=8.0, gap_y=1.05).move_to(LEFT * 0.6 + DOWN * 0.1)
```

_defined in `m7_lecture05_kit.py`_

### `funnel(width=11.0)`

The slide's funnel: all articles, top 50, top 5, generator. Returns VGroup(bands, arrows) with .bands.

```python
f = funnel().move_to(UP * 1.2)
```

_defined in `m7_lecture05_kit.py`_

### `grid2x2(size=2.2)`

Correct / incorrect (rows) against grounded / ungrounded (columns). Returns VGroup; .cell[(i, j)] is a square, i 0 correct / 1 incorrect, j 0 grounded / 1 ungrounded.

```python
grid = grid2x2(2.0).move_to(RIGHT * 0.9 + DOWN * 0.3)
```

_defined in `m7_lecture08_kit.py`_

### `highlight(panel, file_line, color=HILITE, last=None)`

A box around real line numbers file_line..last of a code_panel: one line pitch tall per line (so it never
reaches the neighbouring lines), behind the text, a faint fill of `color`.

```python
facts = highlight(panel, a, color=LBLUE, last=b)
```

_defined in `agents_course_kit.py`_

### `interval(n, width=9.0, name=True)`

A 95 % interval on a 0-100 % axis for n queries (N["ci"]): the axis, the interval bar, the true rate's dot, the numbers from the data.

```python
a = interval(20).move_to(UP * 1.6)
```

_defined in `m7_lecture08_kit.py`_

### `json_block(obj, size=20, width=None, color=WHITE, chars=56)`

A real JSON value (a tool call's arguments, a request) as compact monospace lines of at most `chars`.

```python
args = json_block(miss["arguments"], size=20, color=GREY_A, chars=48)
```

_defined in `agents_course_kit.py`_

### `kv_table(size=20)`

The key-value pairs of the slide (data in capture_l03.py), as 'key = value' monospace rows.

```python
bodies = [kv_table(size=18), article_stack(4, width=1.6, height=0.35), episodes()]
```

_defined in `m7_lecture03_kit.py`_

### `layers_graph(width=9.0, gap=1.35, seed=5)`

HNSW: three layers of nodes (0 = all, 1 = fewer, 2 = few), links along each layer. Returns VGroup with .layers (list of
VGroup nodes), .links (list of VGroup lines), .names (the layer names) attached. Node x positions are shared across layers
so that a descent goes straight down.

```python
g = layers_graph(width=8.6, gap=1.3).move_to(RIGHT * 0.5 + DOWN * 0.1)
```

_defined in `m7_lecture07_kit.py`_

### `legend(items, size=24)`

[(colour, label)] as small swatches in a row.

```python
leg = legend([(BUS_C, BUS), (NOBUS_C, NOBUS)]).next_to(grid, DOWN, buff=0.3)
```

_defined in `lecture02_kit.py`_

### `loop_diagram(scale=1.0)`

Thought → Action → Observation → back to Thought, with an exit to the Answer.

```python
loop = loop_diagram(0.9).move_to(DOWN * 0.4)
```

_defined in `m7_lecture01_kit.py`_

### `memgpt_diagram(scale=1.0)`

The slide's paging picture: main context (system instructions, working context, message queue + summary) and external
context (recall, archival), page out / page in between. Returns the VGroup; .main, .ext, .out_arrow, .in_arrow,
.boxes (name -> box) are attached.

```python
d = memgpt_diagram()
```

_defined in `m7_lecture03_kit.py`_

### `numbered(value, words, size=32, color=WHITE, weight=NORMAL, value_color=None, value_weight=None)`

The number goes on the side each language needs: English "Rank 2" (words, then the number, as tagged(after=False)), Uzbek "2-oʻrin"
(the number first, joined by a hyphen). The value comes from the data, the words from the labels: a label never holds a number.

```python
rk = numbered(P["rank"], label("m7l8_rank"), size=28, value_color=BADC, value_weight=BOLD).move_to(RIGHT * 5.7 + UP * 0.2)
```

_defined in `m7_lecture08_kit.py`_

### `para_lines(doc_lines, mark)`

The lines of the answering article that start with `mark` (a heading or a paragraph) — for lighting a part of the article.

_defined in `m7_lecture05_kit.py`_

### `paragraph(aid, mark)`

One numbered paragraph of a provision, '(2)' or '(a)', as its text says it.

```python
text=paragraph("WTR 5A", "(1)") + " " + paragraph("WTR 5A", "(a)") + " "
```

_defined in `m7_lecture01_kit.py`_

### `pause_card_math(tex, size=44)`

The pause card with its question as math the languages share (numbers from the data).

```python
card = pause_card_math(rf"p = {p_low:.2f}:\quad k = 10 \;\to\; k = 5")
```

_defined in `agents_course_kit.py`_

### `pile(n=5, color=TRACE, w=1.2, h=0.22)`

A small pile of papers (the trace, as on our desk), n slips.

```python
old = pile(5).move_to(LEFT * 4.6 + DOWN * 0.2)
```

_defined in `m7_lecture03_kit.py`_

### `pmf_bars(pmf, base=-2.3, height=3.6, step=1.4, width=0.9, vmax=None, color=RLBLUE, size=30, fmt=dec, x_labels=None)`

{value: probability} as bars on a floor: the probability above each bar, the value under it.
Returns (bars, probs, values, floor).

```python
bars, probs, vals, floor = pmf_bars(PASTRY, base=-2.4, height=3.0, step=1.5)
```

_defined in `lecture03_kit.py`_

### `prompt_strip(parts, height=0.7, gap=0.12, width=11.0)`

The prompt as a row of blocks: parts = [(text, color)]; each as wide as its text.

```python
pr = prompt_strip([("[id]", GOOD), (label("m7l5_chunk"), GOOD), (label("m7_question"), HILITE)], width=4.6, height=0.5)
```

_defined in `m7_lecture05_kit.py`_

### `ptex(*parts, size=40, color=WHITE)`

A probability statement in LaTeX; Uzbek words go through Text, so keep these symbolic.

_defined in `lecture02_kit.py`_

### `ranked(rows, size=24, width=4.6, hi=None, scores=None)`

A column of ranked items: rows = [text]; `hi` = the set of texts to light; `scores` = {text: number shown at the right}.

```python
res = ranked([ref(i) for i in D["search_ranked"]], size=26, hi={ref(ANSWER)})
```

_defined in `m7_lecture05_kit.py`_

### `rec(n)`

The grey 'recording needed' corner note of a beat whose real run does not exist yet (narration: R1 … R4).

```python
s.play(FadeIn(rest), FadeIn(rec(2)), run_time=0.5)
```

_defined in `m7_lecture03_kit.py`_

### `rec_note(n)`

The small grey corner note on a beat that needs a recording (narration R<n>): a real run goes here.

```python
note = rec_note(3)
```

_defined in `m7_lecture02_kit.py`_

### `recap(scene, key, texts, size=30)`

The section's last line: the recap bullets appear one by one with the line's sentences.

```python
recap(s, "1.16", [label("ac_recap_1_loop"), label("ac_recap_1_cost"), label("ac_recap_1_reliability")])
```

_defined in `agents_course_kit.py`_

### `run_pill(size=20)`

Marks code we ran against DeepSeek; what it printed is on screen.

```python
head = VGroup(txt(label("ac_our_run"), size=30, weight=BOLD, color=LBLUE), run_pill()).arrange(RIGHT, buff=0.3)
```

_defined in `agents_course_kit.py`_

### `run_table(name, size=20, width=11.0)`

A recorded run, scored (D["runs"][name]): one row per turn: the turn, the action as recorded, a tick or cross for the call, a tick or
a stalled mark for the step. Returns VGroup of rows (.rows); fit to `width`.

```python
tab2 = run_table("q1_week", size=22, width=9.5).move_to(UP * 0.4)
```

_defined in `m7_lecture08_kit.py`_

### `schema_card(name, show=None, width=8.6, size=20, mark=None)`

A τ²-bench tool as its schema says it: name, the description's first sentences, and each argument with its
type (and enum or pattern). show: argument names to list (default all). mark: a phrase of the description to
colour (the part the narration points at).

```python
card = schema_card("transfer_to_human_agents", width=9.5, size=20).next_to(top, DOWN, buff=0.5)
```

_defined in `agents_course_kit.py`_

### `search_list(ids, size=18, mark=None, strike=None, width=11.5, planted=None, chars=58)`

The class agent's real search list, one row per provision: its id (as cited) and its real title. `mark`: ids lit; `strike`: id drawn
struck out; `planted`: id drawn as our illustrative article.

```python
right = search_list(D["deleted_top5"], size=18, width=col, chars=26)
```

_defined in `m7_lecture08_kit.py`_

### `search_schema(width=10.0, size=20, wrap=50)`

The search tool as the model receives it (slide 'Worked Example: The Search Tool, Declared'), a code block, one
object per line. rows.index[name] is the slice of rows a part occupies: name, desc, query, code, code_desc,
required (a long description goes over several lines).

```python
rows = search_schema(width=10.0, size=20)
```

_defined in `m7_lecture02_kit.py`_

### `section_chip_row(items, size=24)`

Chips in a row: [(label, color)].

_defined in `m7_lecture06_kit.py`_

### `shown_pill(size=20)`

Marks an idea snippet: shown, never run, no output quoted.

```python
pills = VGroup(*[(run_pill(16) if i < 2 else shown_pill(16)) for i in range(8)])
```

_defined in `agents_course_kit.py`_

### `slots(ids, k=None, gold=(), lost=(), size=0.95)`

The ranked results as a row of slots (ids as the law writes them): gold ones framed in orange; `k` brackets the first k;
`lost` ones (gold outside the k) are crossed. Returns VGroup(slots, bracket or None); .row is the VGroup of slots.

```python
row = slots(nogold).move_to(UP * 1.0)
```

_defined in `m7_lecture05_kit.py`_

### `sprint_row(active=None, size=26)`

```python
sp = sprint_row(N["sprint"], size=22).move_to(UP * 2.9)
```

_defined in `m7_lecture08_kit.py`_

### `stack(texts, width=6.4, height=0.62, size=24, colors=None, buff=0.1)`

Labelled bars stacked bottom-up (texts[0] at the bottom): the course road map, the layers of a system.

_defined in `agents_course_kit.py`_

### `stage_diagram(with_store=True)`

The slide's four stages: query -> retrieve (fed by the chunked corpus, top k) -> augment (prompt) -> generate.
Returns VGroup with .q, .r, .a, .g (the boxes), .c (the store), .arrows.

```python
d = stage_diagram()
```

_defined in `m7_lecture05_kit.py`_

### `store_card(name, body, color=RLBLUE, width=3.9, height=2.7, size=26)`

One of the three stores: a framed card, its name on top, a mobject body under it.

_defined in `m7_lecture03_kit.py`_

### `student_grid(side=0.4, gap=0.07)`

The 100 students as a 10 × 10 grid, ordered by cell so the 60 bike owners fill the first six
rows (as in the slide's figure). Orange takes the bus, green does not. Returns the grid and,
per square, its (bike, bus) pair.

```python
grid, who = student_grid()
```

_defined in `lecture02_kit.py`_

### `table(rows, cols, cells, size=30, cw=2.3, ch=0.72, head_w=2.7, totals=True)`

A contingency table: row labels, column labels, inner counts and margins.
cells[r][c] are counts. Returns a dict: grid (all), cell[r][c], rowtot[r], coltot[c], grand,
rowlab[r], collab[c], and row/col/whole rectangles for highlighting denominators.

_defined in `lecture02_kit.py`_

### `tile_row(n_good, n_bad, size=0.9, gap=0.25)`

The five demo tiles: n_good green, n_bad red.

```python
tiles = tile_row(N["flawless_in_5"], N["fail_in_5"]).move_to(UP * 0.4)
```

_defined in `m7_lecture08_kit.py`_

### `tool(name)`

A τ²-bench retail tool's record: {'name', 'type' (READ/WRITE/GENERIC), 'schema'} from raw/tau2_retail_tools.json.

```python
f = tool(name)["schema"]["function"]
```

_defined in `agents_course_kit.py`_

### `trace_line(kind, text, size=19, width=70)`

One line of a ReAct trace: the coloured kind ('Fikr') and the recorded text beside it.

```python
ac = trace_line("action", action, size=19, width=width)
```

_defined in `m7_lecture01_kit.py`_

### `tree(root, firsts, seconds, x=(-5.6, -2.2, 1.4), dy1=1.6, dy2=0.8, size=24)`

A two-stage tree. firsts = [(label, p)] * 2; seconds = [[(label, p)] * 2] * 2.
Returns a dict of mobjects: root, n1[i], e1[i], p1[i], n2[i][j], e2[i][j], p2[i][j], leaf ends.

_defined in `lecture02_kit.py`_

### `tree_group(T)`

```python
g = tree_group(T)
```

_defined in `lecture02_kit.py`_

### `turn_card(thought, action, observation=None, width=11.5, size=18)`

One recorded turn: the model's thought and action as it wrote them, the code's observation under it.

_defined in `m7_lecture02_kit.py`_

### `turns_bar(turns, total, label_value=None, width=9.0, height=0.5, color=TRACE, name=None)`

A bar whose length is a number of turns (against `total`): the survivors of a window, as a row with an optional name
on the left and the count (from the data) on the right.

```python
b11 = turns_bar(N["fits_uncapped"], N["fits_capped"], name=txt(label("m7l3_uncapped"), size=24, color=GREY_B))
```

_defined in `m7_lecture03_kit.py`_

### `vec(n=5, color=DENSE, w=0.38, h=0.2, vertical=True)`

A vector as a stack of small cells (a column of numbers, not drawn as numbers).

```python
v = vec(7, color=DENSE).move_to(LEFT * 0.6 + UP * 0.6)
```

_defined in `m7_lecture06_kit.py`_

### `vec_column(n=7, width=1.5, height=0.3, color=MEM, gap=0.1)`

A column of stored vectors (rectangles with a few ticks in them).

```python
col = vec_column(7).move_to(RIGHT * 2.4 + DOWN * 0.1)
```

_defined in `m7_lecture07_kit.py`_

### `window_like(width=3.6, height=2.6, color=GREY_B)`

A context window as a plain box.

```python
win = window_like(5.0, 2.4).move_to(LEFT * 3.0 + UP * 0.4)
```

_defined in `m7_lecture05_kit.py`_

