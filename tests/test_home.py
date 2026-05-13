from playwright.sync_api import sync_playwright, expect

def validatingtheUIOfHomeScreen():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        context=browser.new_context()
        page=context.new_page()
        page.goto("https://www.amazon.in")
        page.wait_for_timeout(3000)