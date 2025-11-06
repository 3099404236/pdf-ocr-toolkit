"""使用本地Docker DeepSeek-OCR"""

from pdf_ocr_toolkit import PDFConverter

# 使用本地Docker服务（需要先启动容器）
converter = PDFConverter(
    service="local_docker",
    show_progress=True
)

# 查看服务信息
print("服务信息:", converter.get_service_info())

# 转换PDF
text = converter.convert(
    "example.pdf",
    output="output.txt"
)

print(f"\n完成! 提取了 {len(text)} 个字符")
