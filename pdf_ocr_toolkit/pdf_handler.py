"""PDF处理模块 - 将PDF转换为图片"""

import fitz  # PyMuPDF
import os
from typing import List
import tempfile


def pdf_to_images(pdf_path: str, output_dir: str = None, dpi: int = 144) -> List[str]:
    """
    将PDF转换为PNG图片

    Args:
        pdf_path: PDF文件路径
        output_dir: 输出目录（默认使用临时目录）
        dpi: 图片分辨率 (默认144 DPI = 2x zoom)

    Returns:
        list: 图片文件路径列表

    Example:
        >>> images = pdf_to_images("book.pdf")
        >>> print(f"转换了 {len(images)} 张图片")
    """
    # 创建输出目录
    if output_dir is None:
        output_dir = tempfile.mkdtemp(prefix="pdf_ocr_")
    os.makedirs(output_dir, exist_ok=True)

    # 打开PDF
    doc = fitz.open(pdf_path)
    total_pages = len(doc)

    image_paths = []
    zoom = dpi / 72  # PyMuPDF使用72 DPI作为基准

    for page_num in range(total_pages):
        try:
            page = doc[page_num]

            # 设置缩放矩阵
            mat = fitz.Matrix(zoom, zoom)

            # 渲染为图片
            pix = page.get_pixmap(matrix=mat)

            # 保存为PNG
            output_path = os.path.join(output_dir, f"page_{page_num + 1:04d}.png")
            pix.save(output_path)

            image_paths.append(output_path)

        except Exception as e:
            print(f"警告: 第 {page_num + 1} 页转换失败: {e}")
            continue

    doc.close()

    return image_paths
