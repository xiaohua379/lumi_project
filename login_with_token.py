#!/usr/bin/env python3
"""
Token 注入登录 - 使用 playwright-cli
通过路由拦截为所有请求添加 X-App-token 请求头
"""

import subprocess
import sys

TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJtb2RlbCI6eyJuYW1lIjoiQWRtaW4iLCJjb2RlIjo3MDY5MzEyOTc2NDE2NzEwMzI3LCJmaWVsZCI6ImFkbWluX2xvZ2luX3Rva2VuIn0sImV4cCI6MTc3NzEwNDI0OX0.WESLUnL49r4olv4qZzitJlAK8XLsK9mr9MEprOCI8yw"
LOGIN_URL = "https://admin.juanliuhui.com/login"

def run_command(cmd):
    result = subprocess.run(
        cmd, shell=True, capture_output=True,
        encoding="utf-8", errors="replace"
    )
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    return result.returncode == 0

def main():
    print("=" * 60)
    print("Token Inject Login - playwright-cli")
    print("=" * 60)
    print(f"Target URL: {LOGIN_URL}")
    print(f"Header: X-App-token")
    print("=" * 60)

    # Step 1: Open browser in headed mode
    print("\n[Step 1] Open browser (headed mode)...")
    run_command(f'playwright-cli open {LOGIN_URL} --headed')

    # Step 2: Route interception - inject X-App-token header
    print("\n[Step 2] Inject X-App-token header via route interception...")
    run_code = (
        "async page => {"
        "  await page.route('**/*', async route => {"
        f"    const headers = {{ ...route.request().headers(), 'X-App-token': '{TOKEN}' }};"
        "    await route.continue_({ headers });"
        "  });"
        "  return 'Token injected';"
        "}"
    )
    run_command(f"playwright-cli run-code \"{run_code}\"")

    # Step 3: Navigate to login page
    print("\n[Step 3] Navigate to login page...")
    run_command(f"playwright-cli goto {LOGIN_URL}")

    # Step 4: Take snapshot
    print("\n[Step 4] Get page snapshot...")
    run_command("playwright-cli snapshot")

    print("\n" + "=" * 60)
    print("Browser is open. Check if login succeeded.")
    print("Press Enter to close browser...")
    print("=" * 60)
    try:
        input()
    except EOFError:
        pass

    print("\nClosing browser...")
    run_command("playwright-cli close")
    print("Done.")

if __name__ == "__main__":
    main()
