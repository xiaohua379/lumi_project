import requests

APPID = "wxbed5351edadb85a5"
APPSECRET = "d325e71bc3a4db886940bda7c7286499"
# 获取 access_token
def get_token():
    url = f"https://api.weixin.qq.com/cgi-bin/token?grant_type=client_credential&appid={APPID}&secret={APPSECRET}"
    res = requests.get(url).json()
    return res.get("access_token")

# 获取单个用户信息（修复了！）
def get_user_info(access_token, openid):
    url = f"https://api.weixin.qq.com/cgi-bin/user/info?access_token={access_token}&openid={openid}&lang=zh_CN"
    return requests.get(url).json()

# 获取所有关注用户的 openid 列表
def get_all_users(token):
    url = f"https://api.weixin.qq.com/cgi-bin/user/get?access_token={token}"
    return requests.get(url).json()

# 批量获取用户名
def get_all_user_names(token, openid_list):
    user_list = []
    for openid in openid_list:
        info = get_user_info(token, openid)
        nickname = info.get("nickname", "获取失败")
        print(f"OpenID: {openid}  |  用户名: {nickname}")
        user_list.append({"openid": openid, "nickname": nickname})
    return user_list

# ===================== 执行 =====================
if __name__ == "__main__":
    print("正在获取 access_token...")
    token = get_token()

    print("正在拉取所有关注用户列表...")
    user_data = get_all_users(token)
    openid_list = user_data["data"]["openid"]

    print(f"\n共找到 {len(openid_list)} 个关注用户\n")
    print("="*50)

    # 批量获取用户名
    get_all_user_names(token, openid_list)