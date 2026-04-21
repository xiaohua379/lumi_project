import time
from playwright.sync_api import sync_playwright

def main():
    token = "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NjUxNTQ3MX0.-PfjK3AZDRNNv71z6F6LQjWbFDuEy-wF-HQiV_dsRXw"

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path="/Users/xiaohua/Downloads/chrome-mac-x64/Google Chrome for Testing.app"
        )

        # # ========== 任务1: 登录 deercal.com ==========
        # print("=== Task 1: Login to deercal.com ===")
        # page1 = browser.new_page()
        # page1.goto("https://store-merchant.deercal.com/login")
        # page1.get_by_role("textbox", name="邮箱").fill("wangyonghua@deercal.com")
        # page1.get_by_role("textbox", name="密码").fill("wangyonghua")
        # page1.get_by_role("button", name="登录").click()
        # page1.wait_for_load_state("networkidle")
        # print(" deercal.com login successful")

        # ========== 任务2: 登录 admin.juanliuhui.com ==========
        print("\n=== Task 2: Login to admin.juanliuhui.com ===")
        page2 = browser.new_page()
        page2.goto("https://admin.juanliuhui.com/login")

        # 尝试设置token到localStorage
        page2.evaluate(f"""
            localStorage.setItem('token', '{token}');
            localStorage.setItem('admin_token', '{token}');
        """)

        # 刷新页面
        page2.reload()
        page2.wait_for_load_state("networkidle")

        # 检查是否登录成功
        if "login" not in page2.url:
            print(" Token login successful!")
        else:
            print(" Using phone login...")
            # 使用手机号登录
            page2.get_by_role("textbox", name="账号").fill("18611369227")
            page2.get_by_role("button", name="获取验证码").click()
            print(" Code sent! Please enter code in browser")
            print(" Waiting 90 seconds for manual code entry...")
            time.sleep(90)

        print(" admin.juanliuhui.com login done")

        # ========== 任务3: 页面2操作 - 商品管理 ==========
        print("\n=== Task 3: Page2 - Navigate to product ===")
        time.sleep(2)

        # 获取页面内容用于调试
        print(f" Current URL: {page2.url}")

        # 尝试点击商品管理 - 使用CSS选择器
        try:
            # 尝试使用文本匹配
            page2.locator("text=商品管理").click(timeout=5000)
            print(" Clicked '商品管理'")
        except Exception as e:
            print(f" First attempt failed: {e}")
            try:
                # 尝试点击包含"商品"的元素
                page2.locator(".menu-item, [class*='menu'], [class*='nav']").filter(has_text="商品管理").click(timeout=5000)
                print(" Clicked '商品管理' (alt selector)")
            except Exception as e2:
                print(f" Second attempt failed: {e2}")
                # 截图查看当前页面
                page2.screenshot("page2_debug.png")
                print(" Screenshot saved to page2_debug.png")

        page2.wait_for_load_state("networkidle")
        time.sleep(1)

        # 点击平台商品
        try:
            page2.locator("text=平台商品").click(timeout=5000)
            print(" Clicked '平台商品'")
        except:
            page2.screenshot("page2_platform_debug.png")
            print(" Could not find '平台商品'")

        page2.wait_for_load_state("networkidle")
        time.sleep(1)

        # 搜索商品
        try:
            page2.get_by_placeholder("请输入商品名称").fill("脆吉吉马蹄")
            page2.get_by_role("button", name="搜索").click()
            print(" Searched for '脆吉吉马蹄'")
        except Exception as e:
            print(f" Search failed: {e}")
            page2.screenshot("page2_search_debug.png")

        page2.wait_for_load_state("networkidle")
        time.sleep(2)

        # 点击商品进入详情
        try:
            page2.locator("text=脆吉吉马蹄").first.click(timeout=5000)
            print(" Clicked product to view details")
        except Exception as e:
            print(f" Product click failed: {e}")
            page2.screenshot("page2_product_debug.png")

        page2.wait_for_load_state("networkidle")

        print("\n=== All tasks completed ===")
        print("Browser will remain open. Press Enter to close...")
        input()
        browser.close()

if __name__ == "__main__":
    main()
