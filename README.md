# Knockout Draws: The Market's Blind Spot

> **+18.0% ROI** betting the draw in every knockout-stage match across six major international tournaments (n = 443, p = 0.023).

---

## The finding

Backing the draw in knockout football has been quietly profitable for over two decades — and the edge is getting stronger, not weaker.

| Stage | ROI | n | p-value |
|---|---|---|---|
| Group stage | −4.1% | 1,199 | 0.41 |
| **Knockout stage** | **+18.0%** | **443** | **0.023** |
| Knockout · last 7 years (2019–2026) | +24.9% | 198 | 0.045 |

All six tournaments show a positive knockout-draw ROI independently. None share scheduling, refereeing, or betting markets.

## Why it happens

In the group stage a draw is just one of three equally neutral outcomes. In a knockout match, finishing level sends the game to extra time and penalties — giving underdogs a rational incentive to sit in and defend, and giving cautious favourites a reason to protect a lead rather than push for more.

The result: **draws happen at 34.8% in knockout matches vs. 25.9% in the group stage** — nearly 9 percentage points more often. Bookmakers adjust the odds, but not enough to erase the edge.

The companion finding: favourites are significantly overpriced in both stages (group −8.3%, p = 0.001; knockout −17.5%, p < 0.0001).

## Data

- **6 tournaments**: FIFA World Cup, UEFA Euro, Copa América, CONCACAF Gold Cup, Africa Cup of Nations, AFC Asian Cup
- **Period**: 2000–2026
- **1,642 matches** with opening bookmaker odds (draw odds coverage ~80%)
- Odds sourced from BetExplorer; results from a separate historical dataset

## Methodology

1. **Scrape odds** — `scrape_all_tournaments.py` uses Playwright to hit BetExplorer across 57 tournament URLs and all stage tabs, collecting home/draw/away opening odds. Output: `all_tournaments_odds.xlsx` (2,106 rows).

2. **Load results** — `results.csv` contains historical match outcomes for all major international tournaments from 2000 onward.

3. **Merge** — `world_cup.ipynb` normalises team names (accent stripping, alias mapping, hyphenated-name handling), then fuzzy-matches on `{team pair, date ± 1 day}`. Final dataset: `final_data.csv` (1,642 matched matches).

4. **Analysis** — ROI calculated as flat-stake returns on the draw across stage, tournament, and time-period splits. Statistical significance via one-sample t-test.

## Files

| File | Description |
|---|---|
| `scrape_all_tournaments.py` | Playwright + BeautifulSoup odds scraper |
| `world_cup.ipynb` | Data cleaning, merging, and all analysis |
| `all_tournaments_odds.xlsx` | Raw scraped odds — 2,106 matches |
| `final_data.csv` | Merged, analysis-ready dataset — 1,642 matches |
| `results.csv` | Source historical match results |
| `knockout_draw_story.html` | Interactive data story with charts |
| `knockout_draw_poster.png` | Visual summary poster |

## Setup

```bash
pip install pandas playwright openpyxl beautifulsoup4
playwright install chromium
```

Run the scraper (opens a visible Chromium window):

```bash
python scrape_all_tournaments.py
```

Then open `world_cup.ipynb` in Jupyter to reproduce the merge and analysis.

---

*This is a statistical backtest, not financial advice. Bookmakers may adjust pricing over time, and past edge does not guarantee future returns.*
