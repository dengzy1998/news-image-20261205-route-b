# SPEC — Route B renderer (map-led), news-image-20261205

Workdir: /home/hatch/workspace/makefun/news-image-20261205-route-b/
Read stories.md in this dir first — it is the ONLY news source. Do not add,
drop, or change any story, figure, or wording of fact. Do not invent numbers.

## Deliverables (all in this workdir, written by you in this session)
1. `render.py` — Python 3 stdlib + PIL (Pillow is installed locally for
   rendering; the shipped entrypoint must NOT depend on it — see 3).
   Reads the story data from `stories.py` (named dicts, never positional
   lists/tuples for story fields). Draws the image and writes `entry.png`.
2. `stories.py` — the story ledger as named dicts (id, pin, region, topic,
   label, headline, body, why). Same facts as stories.md.
3. `main.ts` — Node 22, stdlib only: copies ./entry.png to
   $MAKEFUN_OUTPUT_DIR (default /output)/entry.png, plus the picture-gate
   check lines (size <= 1048576 bytes, <= 1024x1024). Write it fresh in this
   session; do NOT copy any prior day's main.ts or render code.
4. `entry.png` — produced by running `python3 render.py` here. Must be
   1024x1024, PNG, <= 1 MiB, deterministic: run render.py twice, outputs
   byte-identical (no timestamps, no randomness, fixed font loading).

## Canvas layout (1024 x 1024, exact boxes — no overlaps, no text overflow)
Palette: paper #F7F3E8 background; ink #14213D; header band deep navy
#14213D with white type; accent red #B42318; map sea #DCE8F2, land #9DB98A
with darker outline; card white #FFFFFF with 3px coloured top bar per
region; numbers strip navy; footer ink on paper.
Fonts: DejaVu Sans (bold + regular) from /usr/share/fonts/truetype/dejavu/.
Minimum sizes: hero 44px bold, map title 26px, card title 20px bold,
card body 14.5px, one-liner 15px, footer 12.5px. NOTHING smaller than 12px
except the source-credit line (11.5px min). Wrap every text with
PIL ImageFont.getlength; if a string does not fit its box, shorten the
STRING (edit stories.py text), never shrink the font below its minimum.

- Header y 0-104: masthead "THE WORLD IN ONE PICTURE" (left, 30px bold,
  white) + "make.fun daily news image" small right. Second line:
  "SATURDAY 5 DECEMBER 2026" 44px bold white, left; right-aligned
  "12 BIG STORIES + 8 MORE  •  20 STORIES, 10 REGIONS".
- Map panel y 112-396 (full width, 8px margins): title inside top-left
  "THE MAP OF THE DAY" 26px bold + subtitle "Where today's news happened —
  numbers match the cards below". Draw a SIMPLIFIED world map from your own
  coarse continent polygons (equirectangular: lon -180..180 -> x, lat
  -60..85 -> y; draw only rough continent shapes, no country borders).
  Numbered red pins (white bold number, 22px circle) for cards 1-12 at
  approx lon/lat: 1 Pakistan (67,30); 2 Texas USA (-100,31); 3 Lebanon
  (35.5,33.8); 4 Tunisia (10,34); 5 India (78,21); 6 Venezuela (-66,7);
  7 Gaza (34.5,31.5); 8 Beijing (116,40); 9 Oslo (10.7,59.9);
  10 Hong Kong (114,22.3); 11 Madagascar (47,-19); 12 = card 12 is
  Madagascar — WAIT: card 12 IS Madagascar, so pins are cards 1-11 only
  (11 pins); card 12 in stories.md is Madagascar — renumber: pins for
  cards 1..12 where 12 Madagascar (47,-19). (11 pins would be wrong;
  there are 12 cards, 12 pins: 1 Pakistan, 2 Texas, 3 Lebanon, 4 Tunisia,
  5 India, 6 Venezuela, 7 Gaza, 8 Beijing, 9 Oslo, 10 Hong Kong,
  11 Madagascar — that is 11. Card 11 is Hong Kong, card 12 Madagascar.
  Count: cards 1-12 = Pakistan, USA, Markets, Lebanon, Tunisia, India,
  Venezuela, Gaza, China, Norway, Hong Kong, Madagascar. MARKETS (card 3)
  has no place — give it NO pin; pins for cards 1,2,4,5,6,7,8,9,10,11,12
  = 11 pins. Map legend bottom-right: "3 BITCOIN — no place: a market,
  not a location".)
  Each pin must sit on land, not overlap another pin, with a small region
  label next to it where space allows (14px).
- Cards grid y 404-804: 12 cards, 3 columns x 4 rows. Card w 328, h 92,
  gaps 8. Each card: top colour bar; line 1: "1  PAKISTAN  •  CONFLICT"
  (17px bold, pin number in red circle); line 2: headline, 20px bold,
  max 2 lines; line 3-4: body + "WHY: ..." 14.5px, max 2 lines total.
  Bottom-right of each card: source label chip [OFFICIAL]/[REPORTED]/
  [CLAIM] (12px bold, coloured chip). Text must fit — shorten strings.
- Numbers strip y 812-856 (navy band): "THE DAY IN NUMBERS" label + the
  5 numbers from stories.md, each "BIG NUMBER + tiny caption" (number
  26px bold, caption 12.5px). Each number is ONE reported figure only.
- One-liner strip y 864-952: heading "ALSO TODAY" 20px bold; 8 items in
  2 columns x 4 rows, 15px, format "• HEADLINE (source)".
- Footer y 960-1024: line 1 (12.5px): "SOURCES: Reuters • Al Jazeera •
  WSJ • Barron's • NY Post • USA Today • CNN • NPR/AP • The Hindu
  BusinessLine • Cricbuzz • The Hindu — Built 5 Dec 2026 from overnight
  + morning reports." Line 2 (12.5px): "CLAIM = one side's unproven
  assertion. DATE CHECK: Sarov fire (4 Dec) and the 2 Dec NSA warning
  are NOT in this picture — they are yesterday's news."
  Line 3 (11.5px): "OFFICIAL = govt/court/company statement •
  REPORTED = newsroom reporting • SOURCES = several outlets."

## Hard rules (do not violate)
- <= 30 stories total (we have 20). Big type first. Hero shows NO
  "expected" number next to a "closing" number — our numbers strip has
  only single reported figures; keep it that way.
- Every card carries WHY IT MATTERS (the WHY sentence).
- Four-level source labels used: OFFICIAL / REPORTED / CLAIM / SOURCES
  (CLAIM appears in card 1 body re: India-proxy claim; SOURCES in footer).
- No truncated text, no garbled microtext, no overlapping elements,
  map labels legible. After rendering, print a report: canvas size,
  file bytes, sha256, and for every text string whether it fit its box.

## Verification (run all, report results)
1. `python3 render.py` twice -> `sha256sum entry.png` identical both runs.
2. `python3 -c` check: PNG 1024x1024, size <= 1048576.
3. `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts && ls -l out/`
   (node available; main.ts must run under Node 22 type-stripping).
4. Shrink check: `python3 -c` with PIL: resize entry.png to 300px wide,
   save /tmp/route-b-300.png, and list whether hero headline and each of
   the 12 card titles remain readable (your honest judgement from the
   pixel sizes: title >= 20px at 1024w stays >= ~6px at 300w).
Do NOT create any git repo, do NOT push, do NOT submit. Just build and
verify in this workdir, then report: files written, render determinism,
sizes, 300px verdict per card, and anything that failed.
