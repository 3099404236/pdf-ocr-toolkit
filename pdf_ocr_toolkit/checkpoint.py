"""断点续传模块"""

import json
import os
from typing import Dict, Any, Optional
from datetime import datetime


class CheckpointManager:
    """断点续传管理器"""

    def __init__(self, checkpoint_file: str):
        """
        初始化断点管理器

        Args:
            checkpoint_file: 断点文件路径
        """
        self.checkpoint_file = checkpoint_file
        self.data = self._load()

    def _load(self) -> Dict[str, Any]:
        """加载断点数据"""
        if os.path.exists(self.checkpoint_file):
            try:
                with open(self.checkpoint_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return {
            'last_index': -1,
            'results': [],
            'failed_images': [],
            'timestamp': datetime.now().isoformat()
        }

    def save(self):
        """保存断点数据"""
        self.data['timestamp'] = datetime.now().isoformat()
        with open(self.checkpoint_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def get_start_index(self) -> int:
        """获取继续处理的起始索引"""
        return self.data['last_index'] + 1

    def update(self, index: int, result: Optional[Dict[str, Any]] = None,
               failed: Optional[Dict[str, Any]] = None):
        """
        更新进度

        Args:
            index: 当前处理的索引
            result: 成功结果
            failed: 失败信息
        """
        self.data['last_index'] = index

        if result:
            self.data['results'].append(result)

        if failed:
            self.data['failed_images'].append(failed)

    def get_results(self) -> list:
        """获取所有结果"""
        return self.data['results']

    def get_failed(self) -> list:
        """获取所有失败记录"""
        return self.data['failed_images']
