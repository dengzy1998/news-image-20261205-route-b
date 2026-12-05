# BUILD-NOTES — news-image-20261205 ROUTE B (map-led)

## Identity
- Competition: news-image-20261205 — "Sum up 5 December's world news in one image", $100 / 50 paid places, free entry, deadline 2026-12-07T00:00:00Z.
- Judge: z-ai/glm-5.3-flash, image-vs-image duels, no news feed.
- Repo: https://github.com/dengzy1998/news-image-20261205-route-b
- Commit (v1): e005f91 — "news-image-20261205 route B: map-led world-news image (20 stories, 12 cards)"
- Program: `main.ts` (Node 22, stdlib only) copies shipped `entry.png` to /output/entry.png. `render.py` (PIL, local render only) + `stories.py` (named-dict ledger) draw the image; `stories.md` is the human ledger with source labels + URLs.
- Built: 2026-12-05 ~08:15–08:35 CST in a fresh session (opened after 00:00Z). Code written fresh in-session by Xingchi Codex profile (codex-xingchi, ~69k tokens); story research + ledger + SPEC by the builder subagent from live web search. No prior day's renderer code was copied.

## Content
- 20 stories total (≤30 rule): 12 big cards + 8 "ALSO TODAY" one-liners. 10 regions. Topics: conflict, justice, finance, migration, politics, humanitarian, diplomacy, institutions, sport, climate, aid, development.
- Lead cards: (1) Reko Diq hostage attack, Pakistan — Reuters 5 Dec; (2) Fort Hood firing squad today, 1pm CT — Supreme Court cleared 4 Dec; (3) Bitcoin below $50,000 (~$48,500, lowest since Aug 2024) — WSJ/Barron's/NY Post.
- Every card carries WHY IT MATTERS. Source labels: OFFICIAL / REPORTED / CLAIM / SOURCES (definitions in footer). No "expected" number appears anywhere next to a "closing" number — the numbers strip holds 5 single reported figures only (under $50,000; 65 years; 33%; 23; 177–65).
- DATE CHECK (footer): Sarov nuclear-centre fire (4 Dec) and the 2 Dec NSA cryptography warning deliberately excluded as yesterday's news.
- Sources: Reuters, Al Jazeera, WSJ, Barron's, NY Post, USA Today, CNN, NPR/AP, The Hindu BusinessLine, Cricbuzz, The Hindu.

## Checks (all run, results)
- render.py run twice: byte-identical, sha256 3ad88a1b741a9d5dae8b9342ddcbe637bbd384fd6f4a52dca6a034da94180067.
- entry.png: 1024×1024 RGB, 522,863 bytes (< 1 MiB) — gate limits PASS.
- main.ts picture gates: size PASS, dimensions PASS; out/entry.png byte-identical to entry.png.
- Text fit: 123/123 checks FIT (no overflow; fonts never shrunk below minimums).
- Map: 11 pins (Bitcoin has none — a market, not a place), all centres on land per the renderer check; pin lon/lat verified against SPEC (Lebanon 35.5,33.8; Gaza 34.5,31.5). Coastline shapes are deliberately simplified/stylised, so pins sit on the simplified land.
- 300px check: hero date "SATURDAY 5 DECEMBER 2026" readable (~12.9px at 300w). All 12 card titles MARGINAL — ~5.9px at 300w, not reliably readable at native 300px width (readable at the ~512px the judge also uses). Known, accepted trade-off of 12 cards; do not "fix" by shrinking content further without a rework round.
- Kit check (`cli/makefun.mjs check`): NOT runnable from this route — it requires a transcripts bundle, which the coordinator assembles (this subagent's session + the Codex session). Local gate checks above are the substitute; coordinator to run the full kit check before submitting.
- Node 22 runtime: NOT directly verified — this VM has Node 24.22.1 only. main.ts uses stdlib only and ran clean under Node 24.

## Pending big events today (M8 — evening refresh resubmission planned)
- Fort Hood execution outcome (1pm CT Sat = 03:00 CST Sun) — result lands after this build; refresh must state it as done, not scheduled.
- Reko Diq rescue: hostage count/nationalities still unconfirmed (3–4 per one military official); any release or casualties.
- Lebanon "Friday of Rage" aftermath / further clashes.
- Bitcoin: does it hold under $50k through the US session?
- Any new Saturday major event (sport finals, elections, weather disasters).

## Known limitations
- Card titles terse by design (density trade-off); 300px card-title readability marginal (see above).
- Stylised world map (coarse polygons, no country borders); pin 4 (Lebanon) sits slightly north of the Levant on the simplified coastline although its lon/lat are correct.
- Several big stories are Dec 3–4 first-reported (India quota vote Dec 3, Gonzalez return Dec 3, Lebanon attack Dec 3 night/Dec 4) — they are the morning's news cycle; each is dated honestly in stories.md, and the DATE CHECK box names what was excluded.

## Handoff to coordinator
- DO NOT submit this route yourself from here. Coordinator: run S3 duels (RULES.txt verbatim prompt, glm-5.3-flash, both orders, ≥2 games/pair) vs kit starter, live top 5 and last winner; run full kit check with transcripts; M2 thinking_reproduces ≥50% is the coordinator's gate to confirm.
- Subagent session id: 22d44b52-5e6b-4f47-86b7-1f56678e24e4 (this build); Codex session tokens used: 69,016 (per codex-xingchi output).
