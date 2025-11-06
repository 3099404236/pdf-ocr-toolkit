"""测试 PDF OCR Toolkit"""

import sys
sys.path.insert(0, 'G:/大三上学期/pdf-ocr-toolkit')

from pdf_ocr_toolkit import PDFConverter

# 使用本地Docker服务测试
converter = PDFConverter(
    service="local_docker",
    show_progress=True,
    checkpoint=True,
    checkpoint_interval=5
)

# 查看服务信息
print("=" * 70)
print("OCR服务信息:")
print(converter.get_service_info())
print("=" * 70)
print()

# 转换PDF
pdf_path = "G:/大三上学期/金融衍生品/1-s2.0-S2667305323000650-main.pdf"
output_path = "G:/大三上学期/金融衍生品/1-s2.0-S2667305323000650-main_output.txt"

print(f"开始处理: {pdf_path}")
print()

try:
    text = converter.convert(
        pdf_path,
        output=output_path,
        checkpoint_file="G:/大三上学期/金融衍生品/test_checkpoint.json"
    )

    print()
    print("=" * 70)
    print("测试完成!")
    print(f"提取文本长度: {len(text)} 字符")
    print(f"输出文件: {output_path}")
    print("=" * 70)

except Exception as e:
    print()
    print("=" * 70)
    print(f"错误: {e}")
    print("=" * 70)
    import traceback
    traceback.print_exc()
