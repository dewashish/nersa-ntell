# Solution proposal deck

The deck is published as a claude.ai slide artifact. These are its source files.

```
deck/project/deck.json     order, sections, fonts
deck/project/deck.css      shared styles: light grey pages, white cards, ntell crimson
deck/project/slides/*.html one <section> per slide; speaker notes in its <aside>
assets/                    fonts, ntell.ai marks, AVA mascot, website orb and infographic
assets/blob-map.json       maps each /_blob/<id> used by the slides to its file here
data.json                  the synthetic market data behind the charts
pages.json                 slide id to page number
```

Every slide is static: no animation. Slides are 1920 × 1080; content stays above y 920 so the footer band is clear. Fonts are Inter Tight (titles), DM Sans (text) and JetBrains Mono (labels), all under the SIL Open Font License.

## Tools

Run from this folder. They need Python 3, Node and Playwright.

| Script | What it does |
| --- | --- |
| `node tools/preview.js . [slide ...]` | Renders slides to `prev/<id>.png` and reports anything that runs past the content area. |
| `python3 tools/sheet.py . <slide ...>` | Tiles rendered slides into `prev/sheet.png` for review. |
| `python3 tools/revise.py .` | Sets the slide order, sections, headings, eyebrows and page numbers. Safe to re-run. |
| `python3 tools/contents.py .` | Rebuilds the contents slide from the order. |
| `python3 tools/reqmap.py .` | Rebuilds the evaluation criteria table with page references. |
| `python3 tools/screens.py . [slide ...]` | Rebuilds the illustrative product screens (documents, market, ava, ask, casefile). |
| `node tools/sitecap.js .` | Captures the ntell.ai website's orb and field and its Today/Next infographic. It needs the website served on `localhost:8765`. The captures are then cropped into `hero-field.png`, `shift-today-c.png` and `shift-next-c.png`. |

After any change, run `revise.py`, then `contents.py` and `reqmap.py` if the order changed, then `preview.js`.
