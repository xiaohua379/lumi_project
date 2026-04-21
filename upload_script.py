import requests
import os
import time
from PIL import Image
import uuid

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


def get_upload_token(access_token, client, file_name, file_size):
    """获取上传token"""
    headers = {
        "Access-Token": access_token,
        "Client": client,
        "Uid": "wangyonghua@deercal.com",
        "X-Merchant-Code": "VKHLTE0P",
        "Referer": "https://store-merchant.deercal.com/products/new"
    }
    response = requests.post(TOKEN_URL, json={
        "file_name": file_name,
        "size": file_size
    }, headers=headers)
    return response.json().get("data", {}).get("token")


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

            # 5. 重新登录获取最新token（避免过期）
            access_token, client = login()

            # 6. 获取上传token
            file_name = os.path.basename(file_to_upload)
            upload_token = get_upload_token(access_token, client, file_name, actual_size)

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


if __name__ == "__main__":
    # 示例用法
    urls = [
        "https://files.juanliuhui.com/uploads/flownimal/product_pic_codes/48d7378b6e6c565f.png",
        "https://files.juanliuhui.com/uploads/flownimal/product_pic_codes/9a42bd681faa2d90.png"
    ]

    uploaded_urls = upload_images(urls)
    print(f"\n上传结果: {uploaded_urls}")
