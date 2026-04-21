from playwright.sync_api import sync_playwright
import time
# ========== 商品名称变量 ==========
商品名称_input = input("请输入商品名称（多个用英文逗号分隔）：")
商品名称列表 = [name.strip() for name in 商品名称_input.split(",") if name.strip()]

def main():

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path="D:\\chrome-win64\\chrome-win64\\chrome.exe"
        )

        # ========== 任务1: 登录 deercal.com ==========
        print("=== Task 1: Login to deercal.com ===")
        page1 = browser.new_page()
        page1.goto("https://store-merchant.deercal.com/login")
        page1.get_by_role("textbox", name="邮箱").fill("wangyonghua@deercal.com")
        page1.get_by_role("textbox", name="密码").fill("wangyonghua")
        page1.get_by_role("button", name="登录").click()
        page1.wait_for_load_state("networkidle")
        print(" deercal.com login successful")

        # ========== 任务2: 操作多个商品 ==========
        for index, 商品名称 in enumerate(商品名称列表):
            print(f"\n=== Task 2.{index + 1}: Edit Product [{index + 1}/{len(商品名称列表)}] ===")
            print(f"正在编辑商品: {商品名称}")

            # 点击"我的商品"菜单 - 使用 link 定位，取第一个（导航栏中的我的商品）
            page1.locator('a[href="/products"]').first.click()
            page1.wait_for_load_state("networkidle")
            print(" 已点击我的商品菜单")
            time.sleep(1)  # 等待页面加载

            # 搜索商品名称 - 使用 textbox 定位
            page1.get_by_role("textbox", name="搜索商品名称").fill(商品名称)
            page1.keyboard.press("Enter")
            page1.wait_for_load_state("networkidle")
            print(f" 已搜索商品: {商品名称}")
            time.sleep(1)  # 等待搜索结果加载

            # 点击编辑按钮 - 定位到编辑链接（第二个链接，带/edit路径）
            page1.locator('a[href*="/edit"]').first.click()
            page1.wait_for_load_state("networkidle")
            print(" 已进入商品编辑页面")

            # 定位商品描述 - 使用 div[contenteditable="true"] 定位富文本编辑器
            description_box = page1.locator('div[contenteditable="true"]').first
            description_box.click()
            time.sleep(1)  # 等待编辑器激活

            # 全选内容并复制
            page1.keyboard.press("Control+a")
            page1.keyboard.press("Control+x")
            time.sleep(1)
            print(" 已复制商品描述内容")

            # 粘贴商品描述
            page1.keyboard.press("Control+v")
            time.sleep(1)
            print(" 已将描述粘贴回商品描述框")

            # 点击保存修改按钮
            page1.get_by_role("button", name="保存修改").click()
            page1.wait_for_load_state("networkidle")
            time.sleep(1)
            print(f" 商品 [{商品名称}] 保存完成")

            # 如果不是最后一个商品，等待一下再继续
            if index < len(商品名称列表) - 1:
                time.sleep(2)

        print(f"\n=== 全部完成！共同步 {len(商品名称列表)} 个商品 ===")

if __name__ == "__main__":
    main()
