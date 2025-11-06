"""直接测试OCR服务（不转换PDF）"""
import sys
sys.path.insert(0, 'G:/大三上学期/pdf-ocr-toolkit')

from pdf_ocr_toolkit.ocr_services.local_docker import LocalDockerService

# 使用已经存在的图片测试
ocr = LocalDockerService()

# 测试一张图片
test_image = "G:/大三上学期/金融衍生品/2410.07222v2_ocr/pdf_pages/page_0001.png"

print(f"测试图片: {test_image}")
print("=" * 70)

try:
    text = ocr.recognize(test_image)
    print(f"识别成功！")
    print(f"文本长度: {len(text)} 字符")
    print(f"前100字符: {text[:100]}")
except Exception as e:
    print(f"识别失败: {e}")
