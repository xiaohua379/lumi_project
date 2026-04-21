from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path="D:\\chrome-win64\\chrome-win64\\chrome.exe"
        )
        page = browser.new_page()
        page.goto("https://store-merchant.deercal.com/login")
        page.get_by_role("textbox", name="邮箱").fill("wangyonghua@deercal.com")
        page.get_by_role("textbox", name="密码").fill("wangyonghua")
        page.get_by_role("button", name="登录").click()
        page.wait_for_load_state("networkidle")
        browser.close()

if __name__ == "__main__":
    main()
