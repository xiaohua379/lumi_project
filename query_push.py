import requests
import json

# 登录接口
url = "https://store-merchant.deercal.com/api/merchant/auth/sign_in"
data = {
    "email": "wangyonghua@deercal.com",
    "password": "wangyonghua"
}

response = requests.post(url, json=data)

Access_Token, Client = response.headers["access-token"], response.headers["client"]

headers = {
    "Referer": "https://store-merchant.deercal.com/products/new",
    "Access-Token": Access_Token,
    "Client": Client,
    "Uid": "wangyonghua@deercal.com",
    "X-Merchant-Code": "VKHLTE0P"
}

ade = requests.get("https://store-merchant.deercal.com/api/merchant/orders?page=1&per_page=20&status=paid", headers=headers)
print("订单查询结果:", ade.json())

# 微信服务号推送
APPID = "wxbed5351edadb85a5"
APPSECRET = "d325e71bc3a4db886940bda7c7286499"
OPENID = "oEHh93Dk2dl8P3K5Q-6KMzjfuifY"
TEMPLATE_ID = "2vRww-2gyeztRL6hhLvMqKTIIOa_3PAn-O_46cha-NE"

# 获取 access_token
token_url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={APPSECRET}"
token_response = requests.get(token_url)
token_data = token_response.json()
access_token = token_data.get("access_token")

if access_token:
    # 格式化订单消息
    orders_data = ade.json()
    orders = orders_data.get("data", {}).get("orders", [])

    if orders:
        # 发送模板消息
        template_url = f"https://api.weixin.qq.com/cgi-bin/message/template/send?access_token={access_token}"

        for order in orders:
            template_data = {
                "touser": OPENID,
                "template_id": TEMPLATE_ID,
                "data": {
                    "character_string5": {"value": order['order_no'], "color": "#173177"},
                    "thing2": {"value": f"{order['user']['name']} {order['user']['phone']}", "color": "#173177"},
                    "time4": {"value": order['created_at'][:19].replace("T", " "), "color": "#173177"}
                }
            }
            send_response = requests.post(
                template_url,
                data=json.dumps(template_data, ensure_ascii=False),
                headers={"Content-Type": "application/json"}
            )
            print("微信推送结果:", send_response.json())
    else:
        print("无已支付订单，不推送")
else:
    print("获取access_token失败:", token_data)
