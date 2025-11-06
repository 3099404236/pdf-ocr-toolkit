"""使用断点续传功能"""

from pdf_ocr_toolkit import PDFConverter

# 启用断点续传（默认开启）
converter = PDFConverter(
    service="ocr_space",
    api_key="your_api_key_here",
    checkpoint=True,  # 启用断点
    checkpoint_interval=10,  # 每10页保存一次
    show_progress=True
)

# 转换大文件
text = converter.convert(
    "large_book.pdf",
    output="output.txt",
    checkpoint_file="progress.json"  # 指定断点文件
)

print(f"\n完成! 提取了 {len(text)} 个字符")
print("提示: 如果中断，重新运行此脚本将从断点继续")
