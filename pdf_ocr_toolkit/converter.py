"""PDF转换器 - 核心模块"""

import os
from typing import Optional
from .pdf_handler import pdf_to_images
from .checkpoint import CheckpointManager
from .ocr_services import OCRSpaceService, LocalDockerService


class PDFConverter:
    """PDF OCR转换器"""

    SERVICE_MAP = {
        'ocr_space': OCRSpaceService,
        'local_docker': LocalDockerService,
    }

    def __init__(self, service: str = "ocr_space", api_key: Optional[str] = None, **kwargs):
        """
        初始化PDF转换器

        Args:
            service: OCR服务名称 ('ocr_space', 'local_docker')
            api_key: API密钥（某些服务需要）
            **kwargs: 其他参数

        Example:
            >>> converter = PDFConverter(service="ocr_space", api_key="your_key")
            >>> text = converter.convert("book.pdf")
        """
        if service not in self.SERVICE_MAP:
            raise ValueError(f"不支持的服务: {service}. 可选: {list(self.SERVICE_MAP.keys())}")

        # 初始化OCR服务
        service_class = self.SERVICE_MAP[service]
        if api_key:
            self.ocr_service = service_class(api_key=api_key, **kwargs)
        else:
            self.ocr_service = service_class(**kwargs)

        self.show_progress = kwargs.get('show_progress', True)
        self.checkpoint_enabled = kwargs.get('checkpoint', True)
        self.checkpoint_interval = kwargs.get('checkpoint_interval', 10)

    def convert(self, pdf_path: str, output: Optional[str] = None,
                checkpoint_file: Optional[str] = None) -> str:
        """
        转换PDF为文本

        Args:
            pdf_path: PDF文件路径
            output: 输出文件路径（可选）
            checkpoint_file: 断点文件路径（可选）

        Returns:
            str: 提取的文本

        Example:
            >>> converter = PDFConverter(service="ocr_space", api_key="your_key")
            >>> text = converter.convert("book.pdf", output="book.txt")
        """
        # 检查服务是否可用
        if not self.ocr_service.is_available():
            print("警告: OCR服务可能不可用")

        # 步骤1: 转换PDF为图片
        if self.show_progress:
            print(f"正在转换PDF为图片: {pdf_path}")

        images = pdf_to_images(pdf_path)
        total_images = len(images)

        if self.show_progress:
            print(f"共 {total_images} 页")

        # 步骤2: 准备断点管理
        if checkpoint_file is None:
            checkpoint_file = pdf_path + ".checkpoint.json"

        checkpoint = None
        start_index = 0

        if self.checkpoint_enabled:
            checkpoint = CheckpointManager(checkpoint_file)
            start_index = checkpoint.get_start_index()
            if start_index > 0:
                print(f"从断点继续: 第 {start_index + 1} 页")

        # 步骤3: 批量OCR
        all_text = []
        failed_count = 0

        for idx in range(start_index, total_images):
            image_path = images[idx]
            image_name = os.path.basename(image_path)

            if self.show_progress:
                print(f"处理 {idx + 1}/{total_images}: {image_name}...", end='', flush=True)

            try:
                text = self.ocr_service.recognize(image_path)
                all_text.append(text)

                if self.show_progress:
                    print(f" [OK] ({len(text)} 字符)")

                # 更新断点
                if checkpoint and self.checkpoint_enabled:
                    checkpoint.update(
                        idx,
                        result={
                            'page': idx + 1,
                            'image': image_name,
                            'text': text,
                            'char_count': len(text)
                        }
                    )

                    # 每N页保存一次
                    if (idx + 1) % self.checkpoint_interval == 0:
                        checkpoint.save()
                        if self.show_progress:
                            print(f"  [断点已保存]")

            except Exception as e:
                failed_count += 1
                if self.show_progress:
                    print(f" [FAIL] {e}")

                # 记录失败
                if checkpoint and self.checkpoint_enabled:
                    checkpoint.update(
                        idx,
                        failed={
                            'page': idx + 1,
                            'image': image_name,
                            'error': str(e)
                        }
                    )

        # 保存最终断点
        if checkpoint and self.checkpoint_enabled:
            checkpoint.save()

        # 步骤4: 合并文本
        final_text = "\n\n".join(all_text)

        # 步骤5: 保存到文件
        if output:
            with open(output, 'w', encoding='utf-8') as f:
                f.write(final_text)
            if self.show_progress:
                print(f"\n结果已保存: {output}")

        # 总结
        if self.show_progress:
            print(f"\n完成! 成功: {total_images - failed_count}/{total_images}")
            if failed_count > 0:
                print(f"失败: {failed_count} 页")

        return final_text

    def get_service_info(self):
        """获取当前OCR服务信息"""
        return self.ocr_service.get_service_info()
