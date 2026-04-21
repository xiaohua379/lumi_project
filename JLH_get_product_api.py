import requests


product_name = "妞烘烘 绿豆冰糕（3盒）"
get_pitem_id_url = f"https://api.juanliuhui.com/v2/admin/productions"
headers = {
    "X-App-Token": "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJma"
    "WVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NjgzNzA1MH0.ryrUkr30ay1btejUw8lpEMVPjsLw2UKs4WBdpQo_2xI"
}
data = {
          "keyword": "巴氏鲜乳云朵吐司", 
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

for item in range(0, len(specification_name_prices)):
    print(specification_name_prices[item]["attribute1"], specification_name_prices[item]["agent_price"])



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

# 输出结果
print(f"需要加运费的地区: {shipping_fee_regions}")
print(f"不发货的地区: {dismissed_regions}")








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