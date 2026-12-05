# Route B verification

Written fresh in this session: render.py, stories.py, main.ts. Generated: entry.png.
Only stories.md was used as the news source. Full source wording for all 20 stories and all five numbers is retained in stories.py; the image uses concise display summaries.

- Final render run 1: 522,863 bytes; SHA-256 3ad88a1b741a9d5dae8b9342ddcbe637bbd384fd6f4a52dca6a034da94180067
- Final render run 2: 522,863 bytes; SHA-256 3ad88a1b741a9d5dae8b9342ddcbe637bbd384fd6f4a52dca6a034da94180067
- Byte comparison: identical.
- PNG: 1024 × 1024; size below 1,048,576 bytes.
- Text fits: 123 / 123; no overflow. Fonts never shrunk to repair an overflow.
- Map: 11 pins, no Bitcoin pin, all pin centres on land, no pin-circle overlaps. Lebanon and Gaza use short leader offsets to avoid collisions.
- Ledger: all 12 full card source lines, all eight full one-liner source lines, and all five number source lines match stories.md verbatim.
- main.ts: both picture gates PASS; out/entry.png is byte-identical to entry.png.
- Runtime limitation: installed Node is v24.22.1. No node22 executable is available; direct execution under Node 22 was not verified. The entrypoint uses Node stdlib only and has no Pillow dependency.
- Preview: /tmp/route-b-300.png (300 × 300). Inspected visually at native width.
- Hero date: 12.89px at 300px width; readable. Masthead: 8.79px; readable.
- No git commands, push, or submission were performed.

## 300px title verdicts

| Card | Title | Effective size | Verdict |
|---|---|---|---|
| 1 | Hostages at Reko Diq | 5.86px | Marginal; not reliably readable |
| 2 | Firing squad today | 5.86px | Marginal; not reliably readable |
| 3 | Bitcoin below $50,000 | 5.86px | Marginal; not reliably readable |
| 4 | Three soldiers wounded | 5.86px | Marginal; not reliably readable |
| 5 | At least 23 die at sea | 5.86px | Marginal; not reliably readable |
| 6 | Women’s quota passes | 5.86px | Marginal; not reliably readable |
| 7 | Gonzalez returns home | 5.86px | Marginal; not reliably readable |
| 8 | Rain floods Gaza camps | 5.86px | Marginal; not reliably readable |
| 9 | Kim’s China visit ends | 5.86px | Marginal; not reliably readable |
| 10 | Nobel chair ousted | 5.86px | Marginal; not reliably readable |
| 11 | Abby Choi: life terms | 5.86px | Marginal; not reliably readable |
| 12 | Rajoelina warrant | 5.86px | Marginal; not reliably readable |

## Limitations

The compact card titles meet the required 20px minimum at 1024px but do not pass a comfortable-readability standard after reduction to 300px. Increasing their size sufficiently would require changing the fixed layout or content density.
The specified header counter is stacked in the right-hand column to accommodate the full 44px date. Footer strings wrap within their allocated area.
Early overflow checks caught five long WHY summaries and a narrow number cell; these were corrected before the two final renders. There are no remaining overflow or picture-gate failures.
