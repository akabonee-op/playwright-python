from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://naver.com", wait_until="domcontentloaded")
    page.locator('input[name="q"]').wait_for(state="visible")
    page.fill('input[name="q"]', '자동화 테스트')
    page.press('input[name="q"]', 'Enter')
    browser.close()
