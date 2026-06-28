# International Football Tournament Analytics

Scraped match results and bookmaker odds for major international football tournaments (2000–present), merged into a single analysis-ready dataset.

## Tournaments covered

| Competition | Editions |
|---|---|
| FIFA World Cup | 2002–2022 |
| UEFA Euro | 2000–2024 |
| Copa América | 2001–2024 |
| CONCACAF Gold Cup | 2000–2025 |
| Africa Cup of Nations | 2000–2025 |
| AFC Asian Cup | 2000–2023 |

## Dataset

`final_data.csv` — **1,642 matches** with columns:

- `home_team`, `away_team`, `home_score`, `away_score`, `date`, `tournament`
- `odds_1` (home win), `odds_X` (draw), `odds_2` (away win) — opening bookmaker odds
- `is_draw` — binary label

The odds cover ~80% of all matches; the remaining ~20% had no corresponding odds listing.

## How it was built

1. **`scrape_all_tournaments.py`** — Playwright-based scraper that hits BetExplorer for each tournament URL and extracts match odds across all stage tabs. Saves to `all_tournaments_odds.xlsx`.
2. **`world_cup.ipynb`** — Loads a separate historical results CSV, filters to the tournaments above (post-2000, non-qualification), normalises team names (accent stripping, alias mapping, hyphenated-name handling), then fuzzy-merges on `{team_pair, date ± 1 day}` to attach odds to results.
3. Outputs `final_data.csv` and visualisations: `knockout_draw_poster.png` and `knockout_draw_story.html`.

## Setup

```bash
pip install pandas playwright openpyxl beautifulsoup4
playwright install chromium
```

Run the scraper (opens a visible browser window):

```bash
python scrape_all_tournaments.py
```

Then open and run `world_cup.ipynb` in Jupyter to reproduce the merge and visualisations.

## Files

| File | Description |
|---|---|
| `scrape_all_tournaments.py` | Odds scraper (Playwright + BeautifulSoup) |
| `world_cup.ipynb` | Data cleaning, merging, and visualisation notebook |
| `all_tournaments_odds.xlsx` | Raw scraped odds (2,106 matches) |
| `final_data.csv` | Merged dataset ready for analysis |
| `results.csv` | Source historical match results |
| `knockout_draw_poster.png` | Knockout bracket visualisation |
| `knockout_draw_story.html` | Interactive HTML bracket |
