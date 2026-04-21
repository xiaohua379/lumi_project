from multiprocessing.managers import Token

import requests


product_name = "煌记 酱薄夹心饼干（4盒）"
get_pitem_id_url = f"https://api.juanliuhui.com/v2/admin/productions"
x_app_token = "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJma" 
"WVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NjgzNzA1MH0.ryrUkr30ay1btejUw8lpEMVPjsLw2UKs4WBdpQo_2xI"

headers = {
    "X-App-Token": x_app_token
}
data = {
          "keyword": product_name, 
          "pitem_status": 1,
          "choosed": True,
          "inner_exhibition_park_id":0,
          "page": 1,
          "per_page": 20}

get_pitem_id = requests.get(get_pitem_id_url, params=data, headers=headers)

pitem_id = get_pitem_id.json()["data"]["items"][0]["pitem_id"] # 获取第一个商品的pitem_id

print(pitem_id)
get_product_details_url = f"https://api.juanliuhui.com/v2/admin/productions/{pitem_id}"
get_product_details = requests.get(get_product_details_url, headers=headers)

product_title = get_product_details.json()["data"]["custom_title"]  # 商品标题
product_describe = get_product_details.json()["data"]["custom_desc"] # 商品描述
company_name = get_product_details.json()["data"]["supplier"]["name"] # 供应商名称
specification_name_prices = get_product_details.json()["data"]["v2_production_items"] # 规格名称和价格列表
head_images = get_product_details.json()["data"]["custom_head_pictures"] # 主图链接

# for item in range(0, len(specification_name_prices)):
#     print(specification_name_prices[item]["attribute1"], specification_name_prices[item]["agent_price"])



# 假设原始数据变量名为 data
template_items = get_product_details.json()['data']['express_template_data']['data']

# 1. 提取单独计费（加运费）的地区
shipping_fee_regions = {}
# 2. 提取不发货（屏蔽）的地区
dismissed_regions = []


# 定义匹配关键词
keywords = ["省", "自治区", "特别行政区", "上海市", "北京市", "深圳市"]
for item in template_items:
    # 获取该配置项下的所有城市/省份名称
    # 使用列表推导式进行过滤
    region_names = [
    city['name'] 
    for city in item.get('cities', []) 
    if any(key in city['name'] for key in keywords)
    ]
    print(region_names) 
    price = item.get("base_price")
    print(price)
    
    # 逻辑判断：如果包含 base_price 则是计费区，否则是不发货区
    if 'base_price' in item:
        for region_name in region_names:
            shipping_fee_regions[region_name] = price
    elif item.get('category') == 'dismissed':
        dismissed_regions.extend(region_names)

skus_list = []
specification_name_list = get_product_details.json()['data']["attribute1"]
for spec in specification_name_prices:
    sku = {
        "id": "",
        "image": None,
        "original_price": None,
        "price": int(spec["agent_price"] / 100),  # 转换为分
        "promotion_end": None,
        "promotion_price": None,
        "promotion_start": None,
        "promotion_tag": None,
        "specs": {"规格": spec["attribute1"]},
        "stock": 100
    }
    skus_list.append(sku)

print(specification_name_list)


Access_Token = "6irKGFkcZZXaB9b9bGOgQQ"
clinet = "3Kkci9koatnQ3rbSo7Naew"
Uid = "wangyonghua@deercal.com"
x_Merchant_Code = "UFT3IUKA"
headers = {
    "Referer": "https://store-merchant.deercal.com/products/new",
    "Access-Token": Access_Token,
    "Client": clinet,
    "Uid": Uid,
    "X-Merchant-Code": x_Merchant_Code
}

body = {
    "product": {
        "category_path": "食品/水果生鲜",
        "custom_field_values": {"供应商": company_name},
        "description": product_describe,
        "distribution_rule": None,
        "images": head_images, # 主图链接
        "name": product_name,
        "shipping_rule": {"default_shipping_fee": None,
                          "enabled": True,
                          "free_shipping_threshold": None,
                          "items_per_fee": 1,
                          "non_free_shipping": shipping_fee_regions,
                          "remark": "",
                          "restricted_provinces": dismissed_regions
                          },
        "skus": skus_list,
        "spec_options": [{"name": "规格", "values": specification_name_list}],
        "status": "draft",
        "tags": None,
        "title": product_title
        }
}

ade = requests.post("https://store-merchant.deercal.com/api/merchant/products", json=body, headers=headers)
print(ade.status_code)
print(ade.headers["access-token"])
if ade.headers["access-token"]:
    Access_Token = ade.headers["access-token"]
else:
    Access_Token = Access_Token


from playwright.sync_api import sync_playwright
import time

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

        # ========== 任务2: 操作商品 ==========
        print("=== Task 2: Edit Product ===")

        # 点击"我的商品"菜单 - 使用 link 定位，取第一个（导航栏中的我的商品）
        page1.locator('a[href="/products"]').first.click()
        page1.wait_for_load_state("networkidle")
        print(" 已点击我的商品菜单")
        time.sleep(1)  # 等待页面加载
        # 搜索商品名称 - 使用 textbox 定位
        page1.get_by_role("textbox", name="搜索商品名称").fill(product_name)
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
        print(" 已保存商品信息")

if __name__ == "__main__":
    main()
