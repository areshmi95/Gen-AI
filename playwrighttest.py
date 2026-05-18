from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Launch browser
    browser = p.chromium.launch(headless=False)

    # Open new page
    page = browser.new_page()

    # Open website
    page.goto("https://www.google.com")

    # Type in search box
    page.fill('textarea[name="q"]', "Playwright Python")

    # Press Enter
    page.keyboard.press("Enter")

    # Wait 5 seconds
    page.wait_for_timeout(5000)

    # Close browser
    browser.close()