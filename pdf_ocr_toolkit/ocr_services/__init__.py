"""OCR服务适配器"""

from .base import OCRServiceBase
from .ocr_space import OCRSpaceService
from .local_docker import LocalDockerService

__all__ = ["OCRServiceBase", "OCRSpaceService", "LocalDockerService"]
