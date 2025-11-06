"""OCR.space服务适配器 - 免费25000次/月"""

import requests
from typing import Optional
from .base import OCRServiceBase, OCRError


class OCRSpaceService(OCRServiceBase):
    """
    OCR.space服务

    免费额度：25,000次/月
    文件限制：1MB
    支持语言：26+种语言包括中文
    """

    API_URL = "https://api.ocr.space/parse/image"

    def __init__(self, api_key: Optional[str] = None, language: str = "chs", **kwargs):
        """
        初始化OCR.space服务

        Args:
            api_key: API密钥（从 https://ocr.space/ocrapi 获取）
            language: 语言代码 (chs=简体中文, eng=英文等)
            **kwargs: 其他参数
        """
        super().__init__(**kwargs)
        self.api_key = api_key or kwargs.get("K87899142388957")  # 默认测试密钥
        self.language = language

    def recognize(self, image_path: str) -> str:
        """
        使用OCR.space识别图片

        Args:
            image_path: 图片文件路径

        Returns:
            str: 识别出的文本
        """
        try:
            with open(image_path, 'rb') as f:
                files = {'file': f}
                data = {
                    'apikey': self.api_key,
                    'language': self.language,
                    'isOverlayRequired': False
                }

                response = requests.post(
                    self.API_URL,
                    files=files,
                    data=data,
                    timeout=60
                )

                if response.status_code != 200:
                    raise OCRError(f"HTTP {response.status_code}: {response.text}")

                result = response.json()

                if not result.get('IsErroredOnProcessing'):
                    parsed_results = result.get('ParsedResults', [])
                    if parsed_results:
                        return parsed_results[0].get('ParsedText', '')
                else:
                    error_msg = result.get('ErrorMessage', ['Unknown error'])[0]
                    raise OCRError(f"OCR.space error: {error_msg}")

                return ""

        except Exception as e:
            raise OCRError(f"OCR.space recognition failed: {e}")

    def is_available(self) -> bool:
        """检查OCR.space服务是否可用"""
        try:
            response = requests.get(self.API_URL, timeout=5)
            return response.status_code in [200, 405]  # 405是因为只支持POST
        except:
            return False

    def get_service_info(self) -> dict:
        """获取服务信息"""
        return {
            "name": "OCR.space",
            "free_quota": "25,000次/月",
            "file_limit": "1MB",
            "languages": "26+ 包括中英文",
            "website": "https://ocr.space/ocrapi"
        }
