from playwright.sync_api import sync_playwright

# 브라우저 열기
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    # 새 페이지 생성
    page = browser.new_page()

    #페이지 이동
    page.goto("https://naver.com", wait_until="domcontentloaded")

    #요소 기다리기
    search_box = page.locator('input[name="query"]')
    search_box.wait_for(state="visible")

    #입력 및 키 조작 
    search_box.fill('자동화 테스트')
    search_box.press('Enter')

    # page.wait_for_timeout(3000)
    
    #검증 결과 
    assert "자동화" in page.title()
    print("검증 성공! 검색어가 제목에 포함됨.")
    page.screenshot(path="result.png")
    print("스크린샷 성공 ! result.png")
    input("브라우저 확인 후 Enter를 누르면 종료됩니다...")
    # browser.close()
