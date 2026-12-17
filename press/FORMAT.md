# Press scene blocks (frozen)

A film = `spec.json` (words and numbers, written by a free model) + frozen blocks (layout and motion, written once) + one voice track.
`python3 press/validate.py spec.json` checks the spec. `python3 press/build.py <film-dir>` turns `<film-dir>/spec.json`, `timing.json` and `captions.srt` into `<film-dir>/index.html`.
Look: swiss-grid, as in the Goal 1 film (`film/index.template.html`): grid paper `#f2f2f2`, navy `#0a1e3d`, gold `#d4a017`, gold text `#8a6400`, soft text `#46546e`, Helvetica. Canvas 1920x1080, navy rail 0 to 110 px with the counter `n / N`, grid drift, cross-fades, hard captions at the bottom (y 925 to 1045).

## Timing rule (the same for every block)
- A scene lists narration line ids: `"lines": ["s2a","s2b"]`. The scene starts at the first line's start time and ends where the next scene starts (the last scene ends at the film end). The cross-fade runs from 0.5 s before the next scene.
- Item `i` of a block (a card, node, bar, code line group, panel, text row) appears at the start of `lines[min(i, len-1)]`; if there are more items than lines, the extra items appear 0.5 s apart after the last line's start. Nothing appears before its line starts (up to 0.2 s early is fine).

## Safe area and sizes
Content box x 160..1840, y 130..900 (kicker at y 84, 32 px). Nothing outside x 130..1900, y 40..920. Text in a box has at least 24 px padding. Use the whole box: a block with few items makes its items bigger, never leaves most of the canvas empty. Minimum text 44 px (except a code line: 44 px mono). Fonts: Helvetica Neue 900 for headings, 300 for body.

## Blocks (data shape; character limits are in `limits.json`)
| Block | data | Layout |
|---|---|---|
| `bigtext` | `{"head","sub"?,"tag"?}` | head 130 px, bold, y 260, up to 2 lines. sub 64 px gold text, y 640. tag 52 px soft, y 780. Items in that order. |
| `cards` | `{"layout":"grid"\|"stack","cards":[{"h","b"?}]}` 2 to 4 | grid: 2 cards = 2 columns, 3 = 3 columns, 4 = 2x2; cards fill y 150..880 (2 rows of 340 with 50 gap for 4). Text h 60 px bold, b 44 px (limits: h 24 characters, b 45). stack: full-width rows (x 160..1840), equal heights filling y 150..880 with 24 gap, h 52 px (up to 44 characters), b 40 px (up to 60), one line each, text vertically centred. Cards are white with a 4 px navy-tint border and the hard shadow. |
| `flow` | `{"nodes":[{"t","s"?,"gold"?}] 3-4,"notes"?:[],"back"?}` | One row of boxes, y 230..500 (height 270), equal widths filling x 160..1840 with 100 px gaps, arrows between (divs, not SVG markers). t 56 px bold (no word over 10 characters), s 40 px light. gold node = gold fill. `back` = gold line under the row (div bars, 8 px) from the last box to the first with the label centred on it in a chip (40 px bold gold text on grid colour), y 560..620. notes = up to 3 lines, 52 px, left x 160, from y 690, 14 px apart. Items: nodes, then back, then notes. |
| `chart` | `{"title","unit"?,"bars":[{"label","value"}] 3-6,"note"?}` | title 64 px bold y 130. Horizontal bars: label column x 160..620 (48 px), bar area x 660..1420, bar height 70, gap 36, starting y 250; bar width = value / max * 760; value text (48 px bold) right of the bar with the unit. Bars grow with scaleX. Largest bar gold, all others navy; the value (and unit, at most 10 characters) sits right of the bar. note 52 px soft at y 850 max (above 900). |
| `code` | `{"file","lines":[str] 4-8,"hl"?:[line numbers],"note"?}` | Navy panel x 160..1840, y 150, header strip with the file name (40 px, white on a darker navy), code font Menlo 44 px, line height 62, colour white, line numbers soft. Lines appear one by one (items = lines); `hl` lines get a gold left bar and a lighter background when the last item appears. note 56 px under the panel (panel ends by y 800). |
| `beforeafter` | `{"before":{"t","lines":[]},"after":{"t","lines":[]}}` | Two panels x 160..900 and x 1020..1760 (740 wide), y 170..800. Before: white panel, grey header chip. After: white panel with a gold border, gold header chip. t 56 px bold, lines 48 px, bullet-less, 20 px apart. A big navy arrow between the panels (x 900..1020, div). Items: before, then after. |
| `screen` | `{"image","marks":[{"x","y","label"}] 0-4,"note"?}` | Picture in a navy frame (6 px border), exactly 1280 x 720 at left 160, top 130, object-fit cover. Each mark: gold ring 84 px (8 px border, white fill, navy number 44 px bold) centred at (x%, y%) of the picture; navy chip, white text 44 px, padding 12 x 24, no wrap, max width 560, right of the ring (left when x above 60), clamped inside the picture. note 44 px soft at left 160, top 862, one line. Limits: label 22 characters, note 60; image a PNG or JPG file name in `assets/`. Items: picture, then marks, then note. |

## Rules for spec writers (free models)
Only the seven block names. Use facts that appear in the fact sheet. No tool, model or factory names (`limits.json` lists forbidden words). Plain short English for junior engineers. 6 to 8 scenes, 300 to 400 words of narration, one idea per line, lines of 6 to 20 words. Item text is short: what is on screen is a keyword-style summary of what the voice says, not a copy of it.
