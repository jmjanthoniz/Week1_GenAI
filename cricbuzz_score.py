"""
cricbuzz_score.py

Purpose:
    Open Cricbuzz using Playwright, wait for the live score element,
    print the score to the terminal, and save a screenshot.
    
    python pip install playwright
    python -m playwright install chromium

"""

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)

    try:
        page = browser.new_page()
        page.goto(
            "https://www.cricbuzz.com/",
            wait_until="domcontentloaded",
            timeout=60000,
        )

        # Wait for the page body, rather than all network activity, to be ready.
        page.locator("body").wait_for(state="visible", timeout=15000)
        page.screenshot(path="page_loaded.png")
        print("Screenshot saved as page_loaded.png")

    finally:
        browser.close()