from playwright.sync_api import expect


def test_google_title(page):
    page.goto("https://www.google.com")
    expect(page).to_have_title("Google")


def test_google_search_input(page):
    page.goto("https://www.google.com")
    
    # 使用 get_by_role 定位搜尋欄
    search_box = page.get_by_role("combobox", name="搜尋")
    
    # 填入搜尋欄
    search_box.fill("Playwright")
    
    # 使用 expect 斷言搜尋欄的值
    expect(search_box).to_have_value("Playwright")
    
    # 驗證搜尋欄是可見的
    expect(search_box).to_be_visible()