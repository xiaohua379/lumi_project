

LOGIN_URL = "https://admin.juanliuhui.com/statistics-center"

# def run(playwright):
#     browser = playwright.chromium.launch()
#     page = browser.new_page()
#     # Step 1:访问登录页面
#     page.goto(LOGIN_URL)
#     # Step 2:获取 token
#     Token = "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2Nz" \
#     "EwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NzEwNDI0OX0.WESLUnL49r4olv4qZzitJlAK8XLsK9mr9MEprOCI8yw"

#     # Step 3:设置token
#     page.context.add_cookies([{
#         'X-App-Token': Token,
#         }])
#     #Step 4:跳过滑块，直接访问测试页面
#     page.goto(LOGIN_URL)
#     browser.close()


# with sync_playwright() as playwright:
#     run(playwright)


from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, executable_path="D:\\chrome-win64\\chrome-win64\\chrome.exe")  # 设置 False 方便观察效果
    context = browser.new_context()
    cookies = f"se__snaker__id=8Pr4JvHNBZ07etHr; gdxidpyhxdE=J0K90fn54%2FLMfEkOfVype1kI%2Bm6f6PuSR2F5gokygDcdS5Ceor8alqUMxE9jhL9VVR%2FKWes7RR%5Ca8IHyEEaxwc9fq0HciYGeTMbWSt%5CtYlJTTYHuci0JncLPpo0jcNbJTeb9feBHOpd840agOB97oynelA5XoQ3UWLjPsO5UGjwPPKN1l%3A1774513117527;supvege_admin=eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NzEwNDI0OX0.WESLUnL49r4olv4qZzitJlAK8XLsK9mr9MEprOCI8ywssion_id"
    # 1. 注入写死的 Token
    context.add_cookies([{
        'X-App-Token': 'eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2'
        'NzEwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NzEwNDI0OX0.WESLUnL49r4olv4qZzitJlAK8XLsK9mr9MEprOCI8yw',   # 换成你写死的 token 值
        'domain': 'admin.juanliuhui.com',        # 必须匹配域名
        'path': '/'
        }])

    page = context.new_page()
    
    # 2. 直接访问登录后的页面
    page.goto(LOGIN_URL)
    
    # 观察结果
    time.sleep(5)
    browser.close()