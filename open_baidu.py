from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.baidu.com")
    print("页面标题:", page.title())
    page.wait_for_timeout(10000)  # 10秒后自动关闭
    browser.close()
