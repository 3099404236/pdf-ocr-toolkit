"""OCR服务基类"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class OCRServiceBase(ABC):
    """OCR服务基类 - 所有OCR服务适配器必须继承此类"""

    def __init__(self, **kwargs):
        """
        初始化OCR服务

        Args:
            **kwargs: 服务特定的配置参数
        """
        self.config = kwargs

    @abstractmethod
    def recognize(self, image_path: str) -> str:
        """
        识别图片中的文本

        Args:
            image_path: 图片文件路径

        Returns:
            str: 识别出的文本

        Raises:
            OCRError: 当识别失败时
        """
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """
        检查服务是否可用

        Returns:
            bool: 服务是否可用
        """
        pass

    def get_service_info(self) -> Dict[str, Any]:
        """
        获取服务信息

        Returns:
            dict: 包含服务名称、限制等信息
        """
        return {
            "name": self.__class__.__name__,
            "config": self.config
        }


class OCRError(Exception):
    """OCR处理异常"""
    pass
