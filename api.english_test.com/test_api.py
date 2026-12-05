#!/usr/bin/env python3
"""
API 测试脚本 - 用于诊断后端是否正常运行
"""

import requests
import json
import sys

# 配置
API_URL = "http://192.168.253.1:8000"
PHONE = "13800138000"

def test_health():
    """测试健康检查"""
    print("=" * 50)
    print("测试 1: 健康检查")
    print("=" * 50)
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        print(f"状态码: {response.status_code}")
        print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def test_send_code():
    """测试发送验证码"""
    print("\n" + "=" * 50)
    print("测试 2: 发送验证码")
    print("=" * 50)
    try:
        data = {"phone": PHONE}
        print(f"请求 URL: {API_URL}/api/v1/auth/send-code")
        print(f"请求数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
        
        response = requests.post(
            f"{API_URL}/api/v1/auth/send-code",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        print(f"状态码: {response.status_code}")
        print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 200:
            resp_data = response.json()
            if resp_data.get("code") == 0:
                print("✅ 验证码发送成功")
                return True
        
        print("❌ 验证码发送失败")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def test_login():
    """测试登录"""
    print("\n" + "=" * 50)
    print("测试 3: 登录")
    print("=" * 50)
    try:
        # 先获取验证码
        send_response = requests.post(
            f"{API_URL}/api/v1/auth/send-code",
            json={"phone": PHONE},
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        if send_response.status_code != 200:
            print("❌ 无法获取验证码")
            return False
        
        # 从响应中提取验证码（这里需要手动输入或从日志中获取）
        print("请从后端终端日志中查看验证码，然后输入:")
        code = input("验证码: ").strip()
        
        if not code or len(code) != 6:
            print("❌ 验证码格式错误")
            return False
        
        data = {"phone": PHONE, "code": code}
        print(f"请求 URL: {API_URL}/api/v1/auth/login")
        print(f"请求数据: {json.dumps(data, indent=2, ensure_ascii=False)}")
        
        response = requests.post(
            f"{API_URL}/api/v1/auth/login",
            json=data,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        print(f"状态码: {response.status_code}")
        print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        
        if response.status_code == 200:
            resp_data = response.json()
            if resp_data.get("code") == 0:
                print("✅ 登录成功")
                return True
        
        print("❌ 登录失败")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def main():
    """主函数"""
    print(f"API 诊断工具")
    print(f"API 地址: {API_URL}")
    print(f"测试手机号: {PHONE}")
    print()
    
    results = []
    
    # 测试健康检查
    results.append(("健康检查", test_health()))
    
    # 测试发送验证码
    results.append(("发送验证码", test_send_code()))
    
    # 测试登录
    results.append(("登录", test_login()))
    
    # 总结
    print("\n" + "=" * 50)
    print("测试总结")
    print("=" * 50)
    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name}: {status}")
    
    all_passed = all(result for _, result in results)
    if all_passed:
        print("\n✅ 所有测试通过！")
        sys.exit(0)
    else:
        print("\n❌ 部分测试失败，请检查后端配置")
        sys.exit(1)

if __name__ == "__main__":
    main()
