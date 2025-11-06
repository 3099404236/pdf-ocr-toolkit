"""绕过代理测试OCR"""
import requests
import os

# 临时禁用代理
os.environ['NO_PROXY'] = 'localhost,127.0.0.1,172.28.137.130'
os.environ['no_proxy'] = 'localhost,127.0.0.1,172.28.137.130'

# 或者完全清除代理设置
if 'HTTP_PROXY' in os.environ:
    del os.environ['HTTP_PROXY']
if 'HTTPS_PROXY' in os.environ:
    del os.environ['HTTPS_PROXY']
if 'http_proxy' in os.environ:
    del os.environ['http_proxy']
if 'https_proxy' in os.environ:
    del os.environ['https_proxy']

# 测试图片
image_path = "G:/大三上学期/金融衍生品/2410.07222v2_ocr/pdf_pages/page_0001.png"

print(f"测试图片: {image_path}")
print("已禁用代理设置")

try:
    with open(image_path, 'rb') as f:
        files = {'file': ('page_0001.png', f, 'image/png')}
        print("发送请求到 http://localhost:8000/ocr/image...")
        response = requests.post('http://localhost:8000/ocr/image', files=files, timeout=60)
        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            text = result.get('result', '')
            print(f"成功! 文本长度: {len(text)} 字符")
            print(f"前100字符: {text[:100]}")
        else:
            print(f"失败: HTTP {response.status_code}")
            print(f"响应: {response.text[:200]}")
except Exception as e:
    print(f"错误: {e}")