from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd

BASE = "https://www.betexplorer.com"

# Best-guess URL list. Some slugs (esp. Copa America / Gold Cup older editions)
# may be wrong - the script logs failures instead of crashing, so we can fix
# individual entries after seeing the run output.
TOURNAMENT_URLS = [
    # FIFA World Cup
    "https://www.betexplorer.com/football/world/world-cup-2002/results/",
    "https://www.betexplorer.com/football/world/world-cup-2006/results/",
    "https://www.betexplorer.com/football/world/world-cup-2010/results/",
    "https://www.betexplorer.com/football/world/world-cup-2014/results/",
    "https://www.betexplorer.com/football/world/world-cup-2018/results/",
    "https://www.betexplorer.com/football/world/world-cup-2022/results/",

    # UEFA Euro
    "https://www.betexplorer.com/football/europe/euro-2000/results/",
    "https://www.betexplorer.com/football/europe/euro-2004/results/",
    "https://www.betexplorer.com/football/europe/euro-2008/results/",
    "https://www.betexplorer.com/football/europe/euro-2012/results/",
    "https://www.betexplorer.com/football/europe/euro-2016/results/",
    "https://www.betexplorer.com/football/europe/euro-2020/results/",
    "https://www.betexplorer.com/football/europe/euro-2024/results/",

    # Copa America (recent = no year, older = with year - per your note)
    "https://www.betexplorer.com/football/south-america/copa-america/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2021/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2019/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2016/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2015/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2011/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2007/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2004/results/",
    "https://www.betexplorer.com/football/south-america/copa-america-2001/results/",

    # Gold Cup (recent = no year, older = with year - per your note)
    "https://www.betexplorer.com/football/north-central-america/gold-cup/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2023/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2021/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2019/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2017/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2015/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2013/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2011/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2009/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2007/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2005/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2003/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2002/results/",
    "https://www.betexplorer.com/football/north-central-america/gold-cup-2000/results/",

    # Africa Cup of Nations (always has year)
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2025/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2023/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2021/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2019/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2017/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2015/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2013/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2012/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2010/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2008/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2006/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2004/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2002/results/",
    "https://www.betexplorer.com/football/africa/africa-cup-of-nations-2000/results/",

    # AFC Asian Cup (always has year)
    "https://www.betexplorer.com/football/asia/asian-cup-2023/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2019/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2015/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2011/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2007/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2004/results/",
    "https://www.betexplorer.com/football/asia/asian-cup-2000/results/",
]


def accept_cookies(page):
    try:
        page.click("#onetrust-accept-btn-handler", timeout=4000)
    except Exception:
        pass


def get_stage_links(page):
    hrefs = page.eval_on_selector_all(
        "a[href*='?stage=']",
        "els => els.filter(e => e.offsetParent !== null).map(e => e.href)"
    )
    return sorted(set(hrefs))


def scrape_current_view(page, tournament_url):
    html = page.content()
    soup = BeautifulSoup(html, 'html.parser')

    rows_data = []
    current_round = None

    table = soup.find('table', class_='table-main')
    if not table:
        return rows_data

    for tr in table.find_all('tr'):
        th = tr.find('th')
        if th:
            current_round = th.get_text(strip=True)
            continue

        link = tr.find('a', class_='in-match')
        if not link:
            continue

        odds_tds = tr.find_all('td', class_='table-main__odds')
        odds = [td.get_text(strip=True) for td in odds_tds]

        date_td = tr.find('td', class_='h-text-right')
        date_text = date_td.get_text(strip=True) if date_td else None

        rows_data.append({
            'tournament_url': tournament_url,
            'round': current_round,
            'teams': link.get_text(strip=True),
            'url': BASE + link['href'],
            'date': date_text,
            'odds_1': odds[0] if len(odds) > 0 else None,
            'odds_X': odds[1] if len(odds) > 1 else None,
            'odds_2': odds[2] if len(odds) > 2 else None,
        })

    return rows_data


def scrape_one_tournament(page, results_url):
    rows = []
    try:
        page.goto(results_url, wait_until="networkidle", timeout=20000)
    except Exception as e:
        print(f"  FAILED to load page: {e}")
        return rows

    accept_cookies(page)

    try:
        page.wait_for_selector('a.in-match', timeout=8000)
    except Exception:
        print("  No matches found on this URL - SKIPPING (check slug).")
        return rows

    stage_links = get_stage_links(page)
    if not stage_links:
        stage_links = [results_url]

    for stage_url in stage_links:
        try:
            page.goto(stage_url, wait_until="networkidle", timeout=20000)
            accept_cookies(page)
            page.wait_for_selector('a.in-match', timeout=8000)
        except Exception:
            continue
        rows.extend(scrape_current_view(page, results_url))

    return rows


def friendly_name(url):
    # turns ".../europe/euro-2024/results/" into "euro-2024"
    parts = [p for p in url.split('/') if p and p != 'results']
    return parts[-1]


if __name__ == "__main__":
    all_rows = []
    failed_urls = []
    total = len(TOURNAMENT_URLS)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for i, url in enumerate(TOURNAMENT_URLS, start=1):
            name = friendly_name(url)
            print(f"\n[{i}/{total}] {name} - starting...")
            rows = scrape_one_tournament(page, url)
            if rows:
                print(f"[{i}/{total}] {name} - DONE, {len(rows)} matches found")
            else:
                print(f"[{i}/{total}] {name} - DONE, NO MATCHES FOUND (check this URL)")
                failed_urls.append(url)
            all_rows.extend(rows)

        browser.close()

    df = pd.DataFrame(all_rows)
    if not df.empty:
        df = df.drop_duplicates(subset='url')

    df.to_excel("all_tournaments_odds.xlsx", index=False)

    print(f"\n\n=== DONE ===")
    print(f"Total matches scraped: {len(df)}")
    print(f"Failed/empty URLs ({len(failed_urls)}):")
    for u in failed_urls:
        print(f"  - {u}")
    print("Saved to all_tournaments_odds.xlsx")
