# Playwright의 동기(sync) API 불러오기 
from playwright.sync_api import sync_playwright

# Playwright 런 타임 시작 / 블록 안에 broswer, page 객체 쓸 수 있음
with sync_playwright() as p :
    
    # Chromium 브라우저를 눈으로 보이게(headless=False) 실행
    browser = p.chromium.launch(headless=False)

    # 새 탭 열기
    page = browser.new_page()

    # 네이버로 이동 / wait_until="domcontentloaded"는 기본 DOM이 로드될 때까지 기다림
    page.goto("http://naver.com", wait_until="domcontentloaded")


    keywords = ["자동화 테스트","파이썬","Playwright"]

    for kw in keywords:

        # 네이버에 보이는 검색창을 가장 정확하게 찾는다. 숨겨진 input(hidden)이나 자동완성용 hidden 필드와 섞이지 않아서 안정적
        search_box = page.get_by_role("combobox", name="검색어를 입력해 주세요.")
        search_box.wait_for(state="visible")
        search_box.fill("")
        search_box.fill(kw)
        search_box.press("Enter")
        page.wait_for_timeout(5000)
        # 페이지 제목에 검색어가 포함되어 있는지 검사.
        assert kw.split()[0] in page.title()
        
        page.screenshot(path=f"{kw}.png")

    input("브라우저 확인 후 Enter를 누르면 종료 됩니다...")
    browser.close()
