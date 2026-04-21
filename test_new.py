import time
from playwright.sync_api import sync_playwright
import os
import glob

def main():
    # 图片文件夹路径
    image_folder = r"C:\Users\Administrator\Desktop\商品图片\巴旦木太妃糖"

    # 获取文件夹内所有图片文件
    image_extensions = ['*.jpg', '*.jpeg', '*.png', '*.gif', '*.bmp']
    image_files = []
    for ext in image_extensions:
        image_files.extend(glob.glob(os.path.join(image_folder, ext)))
        image_files.extend(glob.glob(os.path.join(image_folder, ext.upper())))

    # 去重
    image_files = list(set(image_files))
    print(f"Found {len(image_files)} images")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            executable_path="D:\\chrome-win64\\chrome-win64\\chrome.exe"
        )

        # ========== 步骤1: 登录 deercal.com ==========
        print("=== Step 1: Login to deercal.com ===")
        page = browser.new_page()
        page.goto("https://store-merchant.deercal.com/login")

        page.get_by_role("textbox", name="邮箱").fill("wangyonghua@deercal.com")
        page.get_by_role("textbox", name="密码").fill("wangyonghua")
        page.get_by_role("button", name="登录").click()
        page.wait_for_load_state("networkidle")
        print(" Login successful")

        # ========== 步骤2: 点击"我的商品" ==========
        print("\n=== Step 2: Click '我的商品' ===")
        time.sleep(2)
        page.get_by_role("link", name="我的商品").click()
        page.wait_for_load_state("networkidle")
        print(" Clicked '我的商品'")

        # ========== 步骤3: 点击"添加商品" ==========
        print("\n=== Step 3: Click '添加商品' ===")
        time.sleep(2)
        page.get_by_role("link", name="添加商品").click()
        page.wait_for_load_state("networkidle")
        print(" Clicked '添加商品'")

        # ========== 步骤4: 填写基本信息 ==========
        print("\n=== Step 4: Fill basic info ===")
        time.sleep(2)
        page.get_by_role("textbox", name="商品名称").fill("巴旦木太妃糖")
        page.get_by_role("textbox", name="商品标题").fill("美味的巴旦木太妃糖")
        print(" Filled product name and title")

        # ========== 步骤5: 上传主图 ==========
        print("\n=== Step 5: Upload main images ===")
        time.sleep(1)
        if image_files:
            page.locator("text=上传图片").click()
            time.sleep(1)
            page.set_input_files('input[type="file"]', image_files)
            time.sleep(3)
            print(f" Uploaded {len(image_files)} images")

        # ========== 步骤6: 添加规格 ==========
        print("\n=== Step 6: Add specifications ===")
        time.sleep(1)
        page.get_by_role("button", name="添加规格").click()
        time.sleep(1)
        page.get_by_role("textbox", name="规格名称").fill("口味")
        print(" Added spec: 口味")

        # ========== 步骤7: 添加规格子类 ==========
        print("\n=== Step 7: Add spec sub-options ===")
        time.sleep(1)
        page.get_by_role("combobox", name="规格值").fill("原味")
        page.keyboard.press("Enter")
        time.sleep(1)
        page.get_by_role("combobox", name="规格值").fill("奶香")
        page.keyboard.press("Enter")
        time.sleep(2)
        print(" Added options: 原味, 奶香")

        # ========== 步骤8: 设置每个规格的价格及库存 ==========
        print("\n=== Step 8: Set price and stock for each SKU ===")
        time.sleep(2)

        # 使用 page.locator() 创建定位器来查找输入框
        try:
            # 查找所有number类型的输入框
            locator = page.locator('input[type="number"]')
            count = locator.count()
            print(f"Found {count} number inputs")

            # 遍历并设置
            price_set = 0
            stock_set = 0
            for i in range(count):
                inp = locator.nth(i)
                try:
                    placeholder = inp.get_attribute('placeholder') or ''
                    aria_label = inp.get_attribute('aria-label') or ''

                    # 判断是价格还是库存
                    if '价格' in placeholder or '价格' in aria_label:
                        if price_set < 2:  # 最多设置2个价格
                            inp.fill('39.90')
                            price_set += 1
                            print(f" Set price {price_set}: 39.90")
                    elif '库存' in placeholder or '库存' in aria_label:
                        if stock_set < 2:  # 最多设置2个库存
                            inp.fill('100')
                            stock_set += 1
                            print(f" Set stock {stock_set}: 100")
                except Exception as e:
                    print(f" Error on input {i}: {e}")

            print(f"Total: {price_set} prices, {stock_set} stocks set")

        except Exception as e:
            print(f" Error in price/stock setting: {e}")

        # ========== 步骤9: 启用物流规则 ==========
        print("\n=== Step 9: Enable logistics rule ===")
        time.sleep(1)
        page.get_by_role("checkbox", name="启用物流规则").check()
        print(" Enabled logistics rule")
        time.sleep(1)

        # ========== 步骤10: 设置不发货地区 ==========
        print("\n=== Step 10: Set non-delivery areas ===")
        time.sleep(1)

        # 点击不发货地区下拉框
        page.get_by_role("combobox", name="选择不发货的省份").click()
        time.sleep(1)

        # 选择新疆
        page.get_by_role("option", name="新疆").click()
        time.sleep(0.5)
        print(" Selected: 新疆")

        # 选择西藏
        page.get_by_role("option", name="西藏").click()
        time.sleep(0.5)
        print(" Selected: 西藏")

        # 选择香港
        page.get_by_role("option", name="香港").click()
        time.sleep(0.5)
        print(" Selected: 香港")

        # 选择澳门
        page.get_by_role("option", name="澳门").click()
        time.sleep(0.5)
        print(" Selected: 澳门")

        # 选择台湾
        page.get_by_role("option", name="台湾").click()
        time.sleep(1)
        print(" Selected: 台湾")

        # 关闭下拉框
        page.keyboard.press("Escape")
        time.sleep(1)

        print(" Set non-delivery areas: 新疆, 西藏, 香港, 澳门, 台湾")

        # ========== 步骤11: 填写供应商 ==========
        print("\n=== Step 11: Fill supplier ===")
        time.sleep(1)
        page.get_by_role("combobox", name="供应商").fill("测试供应商")
        print(" Filled supplier")

        # ========== 步骤12: 保存商品 ==========
        print("\n=== Step 12: Save product ===")
        time.sleep(1)
        page.get_by_role("button", name="创建商品").click()
        page.wait_for_load_state("networkidle")
        print(" Product created!")

        print("\n=== Script completed ===")
        time.sleep(5)
        browser.close()

if __name__ == "__main__":
    main()
