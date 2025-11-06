"""本地Docker DeepSeek-OCR服务适配器"""

import requests
from typing import Optional
from .base import OCRServiceBase, OCRError


class LocalDockerService(OCRServiceBase):
    """
    本地Docker DeepSeek-OCR服务

    要求：
    - Docker Desktop已启动
    - DeepSeek-OCR容器正在运行
    - 需要GPU支持
    """

    def __init__(self, api_url: str = "http://localhost:8000/ocr/image", **kwargs):
        """
        初始化本地Docker服务

        Args:
            api_url: Docker容器的API地址
            **kwargs: 其他参数
        """
        super().__init__(**kwargs)
        self.api_url = api_url

    def recognize(self, image_path: str) -> str:
        """
        使用本地Docker服务识别图片

        Args:
            image_path: 图片文件路径

        Returns:
            str: 识别出的文本
        """
        import time
        import os

        # 禁用代理，确保直接访问本地Docker服务
        proxies = {
            'http': None,
            'https': None,
        }

        max_retries = 3
        retry_delay = 5  # 秒

        for attempt in range(max_retries):
            try:
                with open(image_path, 'rb') as f:
                    files = {'file': (f.name, f, 'image/png')}

                    response = requests.post(
                        self.api_url,
                        files=files,
                        timeout=300,
                        proxies=proxies  # 禁用代理
                    )

                    if response.status_code == 502 and attempt < max_retries - 1:
                        # 502错误表示服务忙碌，等待后重试
                        print(f" [服务忙碌,{retry_delay}秒后重试{attempt+1}/{max_retries-1}]", end='', flush=True)
                        time.sleep(retry_delay)
                        continue

                    if response.status_code != 200:
                        raise OCRError(f"HTTP {response.status_code}")

                    result = response.json()

                    if result.get('success'):
                        return result.get('result', '')
                    else:
                        error_msg = result.get('error', 'Unknown error')
                        raise OCRError(f"Docker OCR error: {error_msg}")

            except requests.exceptions.Timeout:
                if attempt < max_retries - 1:
                    print(f" [超时,{retry_delay}秒后重试]", end='', flush=True)
                    time.sleep(retry_delay)
                    continue
                raise OCRError("Request timeout")
            except requests.exceptions.ConnectionError:
                raise OCRError(
                    "无法连接到Docker服务。请确保：\n"
                    "1. Docker Desktop已启动\n"
                    "2. DeepSeek-OCR容器正在运行\n"
                    f"3. API可访问: {self.api_url}"
                )
            except Exception as e:
                if "OCRError" in str(type(e)):
                    raise
                if attempt < max_retries - 1:
                    print(f" [错误,{retry_delay}秒后重试]", end='', flush=True)
                    time.sleep(retry_delay)
                    continue
                raise OCRError(f"Docker OCR recognition failed: {e}")

    def is_available(self) -> bool:
        """检查Docker服务是否可用"""
        try:
            health_url = self.api_url.replace('/ocr/image', '/health')
            # 禁用代理
            proxies = {'http': None, 'https': None}
            response = requests.get(health_url, timeout=5, proxies=proxies)
            return response.status_code == 200
        except:
            return False

    def get_service_info(self) -> dict:
        """获取服务信息"""
        return {
            "name": "Local Docker DeepSeek-OCR",
            "free_quota": "无限制（本地运行）",
            "requirements": "Docker Desktop + GPU",
            "api_url": self.api_url,
            "model": "DeepSeek-OCR 3B"
        }
