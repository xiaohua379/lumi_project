"""
商品API同步工具
功能：从源API获取商品信息，同步到目标商家伙伴平台创建草稿商品

使用前请填写以下配置：
"""

import requests
import os
import time
from PIL import Image
import uuid


# ==================== 用户配置区 ====================
# 请填写以下变量值

product_names_input = input("请输入商品名称（多个用英文逗号分隔）: ").strip()
product_names = [name.strip() for name in product_names_input.split(",") if name.strip()]

x_app_token = input("请输入 X-App-Token: ").strip()

# Access_Token = input("请输入 Access-Token: ").strip()

# clinet = input("请输入 Client: ").strip()

# Uid = input("请输入 Uid: ").strip()

# x_Merchant_Code = input("请输入 X-Merchant-Code: ").strip()



# ============ 配置 ============
LOGIN_URL = "https://store-merchant.deercal.com/api/merchant/auth/sign_in"
LOGIN_DATA = {
    "email": "wangyonghua@deercal.com",
    "password": "wangyonghua"
}

TOKEN_URL = "https://store-merchant.deercal.com/api/merchant/uploads/token"
UPLOAD_URL = "https://upload.qiniup.com/"
SIZE_LIMIT = 2 * 1024 * 1024
IMAGE_HOST = "https://store-files.deercal.com"


def login():
    """登录获取token"""
    response = requests.post(LOGIN_URL, json=LOGIN_DATA)
    return response.headers.get("access-token"), response.headers.get("client")
Access_Token = login()[0]
headers = {
    "Access-Token": Access_Token,
    "Client": login()[1],
    "Uid": "wangyonghua@deercal.com",
    "X-Merchant-Code": "VKHLTE0P"
    }

def get_upload_token():
    """获取上传token"""
    access_token, client = login()
    headers = {
        "Access-Token": access_token,
        "Client": client,
        "Uid": "wangyonghua@deercal.com",
        "X-Merchant-Code": "VKHLTE0P",
        "Referer": "https://store-merchant.deercal.com/products/new"
    }
    response = requests.post(TOKEN_URL, json={}, headers=headers)
    print(f"获取token响应状态: {response.status_code}")
    print(f"获取token响应内容: {response.text}")
    data = response.json()
    return data.get("data", {}).get("token")


def download_file(url, local_path):
    """下载文件"""
    if os.path.exists(local_path):
        os.remove(local_path)
    response = requests.get(url)
    with open(local_path, "wb") as f:
        f.write(response.content)
    return len(response.content)


def compress_image(local_path, compressed_path):
    """压缩文件，返回压缩后的文件路径"""
    if os.path.getsize(local_path) <= SIZE_LIMIT:
        return local_path

    quality = 90
    while quality > 10:
        img = Image.open(local_path).convert("RGB")
        img.save(compressed_path, "JPEG", quality=quality)
        if os.path.getsize(compressed_path) <= SIZE_LIMIT:
            return compressed_path
        quality -= 10
    return compressed_path


def upload_file(file_path, upload_token):
    """上传文件到七牛"""
    file_name = os.path.basename(file_path)
    today = time.strftime("%Y%m%d")
    uid = str(uuid.uuid4())

    with open(file_path, "rb") as f:
        file_content = f.read()

    files = {
        "file": (file_name, file_content, "image/jpeg"),
    }
    data = {
        "token": upload_token,
        "key": f"merchant/VKHLTE0P/{today}/{uid}.jpg",
        "fname": file_name
    }

    response = requests.post(UPLOAD_URL, files=files, data=data)
    return response.json()


def upload_images(download_urls):
    """
    上传多张图片

    Args:
        download_urls: 图片URL列表

    Returns:
        上传成功后的图片URL列表
    """
    results = []

    for url in download_urls:
        print(f"\n处理图片: {url}")

        try:
            # 1. 登录获取token
            access_token, client = login()

            # 2. 生成临时文件名
            uid = str(uuid.uuid4())
            local_file = f"/tmp/{uid}_original.png"
            compressed_file = f"/tmp/{uid}_compressed.jpg"

            # 3. 下载
            file_size = download_file(url, local_file)
            print(f"下载完成: {file_size} bytes")

            # 4. 压缩
            file_to_upload = compress_image(local_file, compressed_file)
            actual_size = os.path.getsize(file_to_upload)
            print(f"压缩后: {actual_size} bytes")



            # 6. 获取上传token
            file_name = os.path.basename(file_to_upload)
            upload_token = get_upload_token()
            if not upload_token:
                print("获取上传token失败")
                results.append(None)
                continue

            # 7. 上传
            result = upload_file(file_to_upload, upload_token)

            if "key" in result:
                image_url = f"{IMAGE_HOST}/{result['key']}"
                print(f"上传成功: {image_url}")
                results.append(image_url)
            else:
                print(f"上传失败: {result}")
                results.append(None)

        except Exception as e:
            print(f"处理失败: {e}")
            results.append(None)

        finally:
            # 清理临时文件
            for f in [local_file, compressed_file]:
                if os.path.exists(f):
                    os.remove(f)

    return results
# ==================== 以下代码无需修改 ====================

for product_name in product_names:
    print(f"\n{'='*50}")
    print(f"正在同步商品: {product_name}")
    print(f"{'='*50}")

    # 第一步：从源API获取商品ID
    get_pitem_id_url = "https://api.juanliuhui.com/v2/admin/productions"
    headers_get = {
        "X-App-Token": x_app_token
    }
    data = {
        "keyword": product_name,
        "pitem_status": 1,
        "choosed": True,
        "inner_exhibition_park_id": 0,
        "page": 1,
        "per_page": 20
    }

    get_pitem_id = requests.get(get_pitem_id_url, params=data, headers=headers_get)
    pitem_id = get_pitem_id.json()["data"]["items"][0]["pitem_id"]

    print(f"获取到商品ID: {pitem_id}")

    # 第二步：获取商品详情
    get_product_details_url = f"https://api.juanliuhui.com/v2/admin/productions/{pitem_id}"
    get_product_details = requests.get(get_product_details_url, headers=headers_get)

    product_title = get_product_details.json()["data"]["custom_title"]
    custom_name = get_product_details.json()["data"]["custom_name"]
    product_describe = get_product_details.json()["data"]["custom_desc"]
    company_name = get_product_details.json()["data"]["supplier"]["name"]
    specification_name_prices = get_product_details.json()["data"]["v2_production_items"]
    head_images = get_product_details.json()["data"]["custom_head_pictures"]
    uploaded_urls = upload_images(head_images)
    print(f"上传的图片URL: {uploaded_urls}")
    # 提取运费模板数据
    template_items = get_product_details.json()['data']['express_template_data']['data']

    shipping_fee_regions = {}
    dismissed_regions = []

    keywords = ["省", "自治区", "特别行政区", "上海市", "北京市", "深圳市"]
    for item in template_items:
        region_names = [
            city['name']
            for city in item.get('cities', [])
            if any(key in city['name'] for key in keywords)
        ]
        price = item.get("base_price")

        if 'base_price' in item:
            for region_name in region_names:
                shipping_fee_regions[region_name] = price
        elif item.get('category') == 'dismissed':
            dismissed_regions.extend(region_names)

    # 构建SKU列表
    skus_list = []
    specification_name_list = get_product_details.json()['data']["attribute1"]
    for spec in specification_name_prices:
        sku = {
            "id": "",
            "image": None,
            "original_price": None,
            "price": float(spec["agent_price"] / 100),
            "promotion_end": None,
            "promotion_price": None,
            "promotion_start": None,
            "promotion_tag": None,
            "specs": {"规格": spec["attribute1"]},
            "stock": 100
        }
        skus_list.append(sku)

    print(f"商品标题: {product_title}")
    print(f"供应商: {company_name}")
    print(f"规格数量: {len(skus_list)}")

    # 第三步：创建草稿商品
    # headers_post = {
    #     "Referer": "https://store-merchant.deercal.com/products/new",
    #     "Access-Token": Access_Token,
    #     "Client": clinet,
    #     "Uid": Uid,
    #     "X-Merchant-Code": x_Merchant_Code
    # }
    categories = get_product_details.json()['data']['v2_inner_categories'][0]['name']
    category_path = f"{categories}"
    body = {
        "product": {
            "category_path": category_path,
            "custom_field_values": {"供应商": company_name},
            "description": product_describe,
            "distribution_rule": None,
            "images": uploaded_urls,
            "name": custom_name,
            "shipping_rule": {
                "default_shipping_fee": None,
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

    # 创建草稿商品
    access_token_new, client_new = login()
    headers_post = {
        "Referer": "https://store-merchant.deercal.com/products/new",
        "Access-Token": access_token_new,
        "Client": client_new,
        "Uid": "wangyonghua@deercal.com",
        "X-Merchant-Code": "VKHLTE0P"
    }
    response = requests.post("https://store-merchant.deercal.com/api/merchant/products", json=body, headers=headers_post)
    print(f"响应状态码: {response.status_code}")

    # 更新Access_Token（如果响应头中有新token）
    if response.headers.get("access-token"):
        Access_Token = response.headers["access-token"]
        print(f"新 Access-Token: {Access_Token}")
    else:
        print("无新 Access-Token")
    print(f"上传的图片URL: {uploaded_urls}")
    print(f"商品 [{product_name}] 同步完成！")

print(f"\n共同步 {len(product_names)} 个商品，全部完成！")
