from playwright.sync_api import sync_playwright

with sync_playwright() as p :

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto ("https://www.naver.com")

    search_box = page.locator("input#query")
    search_box.fill("파이썬")
    search_box.press("Enter")

    news_tab = page.locator("a[role='tab']", has_text="뉴스").first
    news_tab.click()
    page.wait_for_timeout(3000)

    first_news = page.locator("span.sds-comps-text-type-headline1").first
    first_news.wait_for(state="visible", timeout=1000)
    print("첫번째 뉴스 제목: ", first_news.inner_text())

    input("브랄우저 확인 후 Enter를 누르면 종료됩니다...")
    browser.close()