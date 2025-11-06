"""最简单的API测试"""
import requests

# 测试图片
image_path = "G:/大三上学期/金融衍生品/2410.07222v2_ocr/pdf_pages/page_0001.png"

print(f"测试图片: {image_path}")

try:
    with open(image_path, 'rb') as f:
        files = {'file': ('page_0001.png', f, 'image/png')}
        print("发送请求...")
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
