"""基础使用示例"""

from pdf_ocr_toolkit import convert_pdf, PDFConverter

# 方式1: 一行代码转换（最简单）
print("=== 方式1: 一行代码转换 ===")
text = convert_pdf(
    "example.pdf",
    service="ocr_space",
    api_key="your_api_key_here"
)
print(f"提取了 {len(text)} 个字符")

# 方式2: 使用转换器对象（更灵活）
print("\n=== 方式2: 使用转换器对象 ===")
converter = PDFConverter(
    service="ocr_space",
    api_key="your_api_key_here",
    show_progress=True
)

# 查看服务信息
print("服务信息:", converter.get_service_info())

# 转换并保存
text = converter.convert(
    "example.pdf",
    output="output.txt"
)

print(f"\n完成! 文本已保存到 output.txt")
