import re
import sys
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

URL = "https://www.cricbuzz.com/"
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)

# Match cards on the homepage link to the match page. If you find a better
# selector with DevTools, put it first in this list.
CARD_SELECTORS = [
    'a[href^="/live-cricket-scores/"]',
    'a[href*="/live-cricket-scores/"]',
]
# A cricket score looks like "287/4", "IND 287/4" or "120" followed by overs.
SCORE_RE = re.compile(r"\d{1,3}\s*/\s*\d{1,2}|\(\d+(\.\d)?\s*(ov|Ov)?\)")

# Matches "40-1 (2.5)" or "287/4 (45.2)" after whitespace is normalised.
SCORE_TEXT_RE = re.compile(r"\d{1,3}\s*[-/]\s*\d{1,2}\s*\(\s*\d{1,2}(\.\d)?\s*\)")

HEADLESS = "--headed" not in sys.argv
DEBUG = "--debug" in sys.argv


def find_card(page):
    """Return a locator for the first match card that appears, else None."""
    for sel in CARD_SELECTORS:
        try:
            # Wait for the element itself instead of sleeping a fixed time.
            page.wait_for_selector(sel, state="visible", timeout=10_000)
            return page.locator(sel).first
        except PlaywrightTimeout:
            continue
    # Last resort: any visible element whose text looks like a score.
    try:
        fallback = page.get_by_text(SCORE_RE).first
        fallback.wait_for(state="visible", timeout=5_000)
        return fallback
    except PlaywrightTimeout:
        return None


def main():
    with sync_playwright() as p:
        # "--headless=new" makes headless Chromium behave like a real browser,
        # which avoids the bot-blocking that the old headless mode triggers.
        launch_args = dict(
            headless=HEADLESS,
            args=["--disable-blink-features=AutomationControlled"],
        )
        try:
            # Real installed Chrome is much harder for sites to flag as a bot.
            browser = p.chromium.launch(channel="chrome", **launch_args)
        except Exception:
            browser = p.chromium.launch(**launch_args)
        context = browser.new_context(
            viewport={"width": 1366, "height": 900},
            user_agent=USER_AGENT,
            locale="en-IN",
        )
        page = context.new_page()
        try:
            page.goto(URL, wait_until="domcontentloaded", timeout=30_000)

            # Dismiss a cookie / consent popup if there is one.
            try:
                page.get_by_role("button", name=re.compile("accept|agree|got it", re.I)).first.click(timeout=2_000)
            except PlaywrightTimeout:
                pass

            card = find_card(page)

            if DEBUG:
                print("Title:", page.title())
                print("URL  :", page.url)
                links = page.locator("a[href*='cricket-scores']").all()
                print(f"{len(links)} score links found")
                for a in links[:15]:
                    print(" -", a.get_attribute("href"), "|", a.inner_text().replace("\n", " ")[:80])

            if card is None:
                print("No live match found (or the page was blocked).")
                print("Page title:", page.title())
                print("Page text :", page.inner_text("body")[:200].replace("\n", " "))
                page.screenshot(path="score.png")
                print("saved score.png")
                return

            # The link holds the title/status; the runs score usually sits in the
            # parent container, so read the parent (falling back to the link).
            # Score markup: <div><span class="mr-2">40-1</span><span>(2.5)</span></div>
            # Classes are generic, so match on the text pattern "40-1 (2.5)".
            score_div = (
                page.locator("div:has(> span.mr-2)")
                .filter(has_text=SCORE_TEXT_RE)
                .first
            )
            score_line = ""
            if score_div.count():
                # Parent usually also holds the team name (e.g. "RSA").
                score_line = " ".join(score_div.locator("xpath=..").inner_text().split())
                if not SCORE_TEXT_RE.search(score_line):
                    score_line = " ".join(score_div.inner_text().split())
            if score_line:
                print(score_line)

            status = " ".join(card.inner_text().split())
            print(status)

            page.screenshot(path="score.png")
            print("\nsaved score.png")
        finally:
            browser.close()


if __name__ == "__main__":
    main()