from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path="D:\\chrome-win64\\chrome-win64\\chrome.exe"
        )
        page = browser.new_page()

        # 打开 deercal.com 登录页面
        page.goto("https://store-merchant.deercal.com/login")

        # 填写邮箱
        page.get_by_role("textbox", name="邮箱").fill("wangyonghua@deercal.com")

        # 填写密码
        page.get_by_role("textbox", name="密码").fill("wangyonghua")

        # 点击登录按钮
        page.get_by_role("button", name="登录").click()
        page.wait_for_load_state("networkidle")

        print(" deercal.com 登录成功")

        # 保持浏览器打开
        input("按回车键关闭浏览器...")
        browser.close()

if __name__ == "__main__":
    main()
