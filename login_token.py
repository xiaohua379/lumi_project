#!/usr/bin/env python3
"""Token 注入登录 - 使用 Playwright Python 库"""
from playwright.sync_api import sync_playwright

TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NzEwNDI0OX0.WESLUnL49r4olv4qZzitJlAK8XLsK9mr9MEprOCI8yw"
LOGIN_URL = "https://admin.juanliuhui.com/login"

def main():
    print("=" * 60)
    print("Token Inject Login - Playwright Python")
    print("=" * 60)
    print(f"Target URL: {LOGIN_URL}")
    print(f"Header: X-App-Token")
    print("=" * 60)

    with sync_playwright() as p:
        # 启动 headed 模式可视化浏览器
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # 设置路由拦截，注入 X-App-Token 到所有请求
        def handle_route(route):
            headers = {**route.request.headers}
            headers["X-App-Token"] = TOKEN
            route.continue_(headers=headers)

        page.route("**/*", handle_route)``````
        print("\n[X] X-App-Token 路由拦截已设置")

        # 导航到登录页
        print(f"[>] 打开: {LOGIN_URL}")
        page.goto(LOGIN_URL)
        print(f"[OK] 当前页面: {page.url}")
        print(f"[OK] 页面标题: {page.title()}")

        print("\n" + "=" * 60)
        print("浏览器已打开，请检查是否已自动登录。")
        print("关闭浏览器窗口后脚本自动结束。")
        print("=" * 60)

        # 保持浏览器打开
        page.wait_for_timeout(999999999)

        browser.close()

if __name__ == "__main__":
    main()
