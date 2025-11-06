"""
PDF OCR Toolkit - 一行代码将PDF转为文本

支持多种OCR服务：
- OCR.space (免费，25000次/月)
- 本地Docker DeepSeek-OCR (需要GPU)
- 可扩展支持更多服务
"""

from .converter import PDFConverter
from .pdf_handler import pdf_to_images
from .ocr_services.base import OCRServiceBase

__version__ = "0.1.0"
__all__ = ["PDFConverter", "pdf_to_images", "OCRServiceBase"]


def convert_pdf(pdf_path, output_path=None, service="ocr_space", api_key=None, **kwargs):
    """
    一行代码转换PDF为文本

    Args:
        pdf_path: PDF文件路径
        output_path: 输出文件路径（可选）
        service: OCR服务 ('ocr_space', 'local_docker')
        api_key: API密钥（某些服务需要）
        **kwargs: 其他参数

    Returns:
        str: 提取的文本

    Example:
        >>> from pdf_ocr_toolkit import convert_pdf
        >>> text = convert_pdf("book.pdf", service="ocr_space", api_key="your_key")
    """
    converter = PDFConverter(service=service, api_key=api_key, **kwargs)
    return converter.convert(pdf_path, output=output_path)
