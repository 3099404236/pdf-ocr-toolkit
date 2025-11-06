# PDF OCR Toolkit

**一行代码将PDF转为文本** - 无需本地部署大模型

支持多种免费OCR服务，自动断点续传，简单易用。

## ✨ 特性

- 🚀 **一行代码** - 极简API设计
- 💰 **完全免费** - 支持多种免费OCR服务
- 🔄 **断点续传** - 自动保存进度，中断后可继续
- 🌍 **多语言** - 支持中文、英文等26+种语言
- 🔌 **可扩展** - 轻松添加新的OCR服务
- 📦 **零配置** - 开箱即用

## 🎯 快速开始

### 安装

```bash
pip install pdf-ocr-toolkit
```

### 基础使用

```python
from pdf_ocr_toolkit import convert_pdf

# 一行代码转换PDF
text = convert_pdf("book.pdf", service="ocr_space", api_key="your_key")
print(text)
```

## 📖 详细使用

### 方式1: 一行代码（最简单）

```python
from pdf_ocr_toolkit import convert_pdf

text = convert_pdf(
    "book.pdf",
    output="output.txt",  # 可选：保存到文件
    service="ocr_space",
    api_key="your_api_key"
)
```

### 方式2: 使用转换器对象（更灵活）

```python
from pdf_ocr_toolkit import PDFConverter

# 创建转换器
converter = PDFConverter(
    service="ocr_space",
    api_key="your_api_key",
    show_progress=True  # 显示进度
)

# 查看服务信息
print(converter.get_service_info())

# 转换PDF
text = converter.convert("book.pdf", output="output.txt")
```

### 方式3: 使用本地Docker（最强大）

```python
from pdf_ocr_toolkit import PDFConverter

# 使用本地DeepSeek-OCR (需要GPU)
converter = PDFConverter(service="local_docker")
text = converter.convert("book.pdf")
```

### 断点续传

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(
    service="ocr_space",
    api_key="your_key",
    checkpoint=True,  # 启用断点（默认开启）
    checkpoint_interval=10  # 每10页保存一次
)

# 如果中断，重新运行会自动从断点继续
text = converter.convert("large_book.pdf", checkpoint_file="progress.json")
```

## 🌐 支持的OCR服务

### 1. OCR.space（推荐）

**免费额度**: 25,000次/月
**注册地址**: https://ocr.space/ocrapi

```python
converter = PDFConverter(
    service="ocr_space",
    api_key="your_api_key",
    language="chs"  # 简体中文
)
```

**优点**:
- ✅ 完全免费
- ✅ 额度充足（每月25000次）
- ✅ 支持中文
- ✅ 无需复杂配置

### 2. 本地Docker DeepSeek-OCR（最强）

**要求**: Docker Desktop + GPU

```python
converter = PDFConverter(service="local_docker")
```

**优点**:
- ✅ 无限制使用
- ✅ 识别精度高
- ✅ 数据不上传（隐私保护）
- ❌ 需要GPU

## 💡 示例场景

### 场景1: 处理学术论文

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(service="ocr_space", api_key="your_key")

# 批量处理多篇论文
papers = ["paper1.pdf", "paper2.pdf", "paper3.pdf"]

for paper in papers:
    text = converter.convert(paper, output=paper.replace('.pdf', '.txt'))
    print(f"✓ {paper} 完成")
```

### 场景2: 大文件处理（带断点）

```python
from pdf_ocr_toolkit import PDFConverter

# 处理418页的大文件
converter = PDFConverter(
    service="ocr_space",
    api_key="your_key",
    checkpoint=True,
    show_progress=True
)

text = converter.convert(
    "big_book_418pages.pdf",
    output="result.txt",
    checkpoint_file="progress.json"
)

# 中断后重新运行，会自动从断点继续！
```

### 场景3: 本地高精度OCR

```python
from pdf_ocr_toolkit import PDFConverter

# 使用本地DeepSeek-OCR（3B参数模型）
converter = PDFConverter(service="local_docker")

text = converter.convert("complex_document.pdf")
```

## 🔧 高级配置

### 自定义图片分辨率

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(service="ocr_space", api_key="your_key")

# 使用converter.convert时，内部会调用pdf_to_images
# 默认DPI=144，可以通过修改源码或扩展来自定义
```

### 扩展：添加新的OCR服务

```python
from pdf_ocr_toolkit.ocr_services import OCRServiceBase

class MyCustomOCR(OCRServiceBase):
    def recognize(self, image_path: str) -> str:
        # 实现你的OCR逻辑
        pass

    def is_available(self) -> bool:
        return True

# 注册到转换器
PDFConverter.SERVICE_MAP['my_service'] = MyCustomOCR
```

## 📊 性能参考

| PDF大小 | 页数 | OCR服务 | 预计时间 |
|---------|------|---------|----------|
| 小型    | 10页 | OCR.space | 2-3分钟 |
| 中型    | 50页 | OCR.space | 10-15分钟 |
| 大型    | 418页 | OCR.space | 2-3小时 |
| 大型    | 418页 | Local Docker | 30-45分钟 |

## 🛠️ 故障排查

### 问题1: OCR.space返回错误

```python
# 检查API密钥是否有效
converter = PDFConverter(service="ocr_space", api_key="your_key")
print(converter.get_service_info())
```

### 问题2: 本地Docker连接失败

```bash
# 1. 确保Docker Desktop已启动
# 2. 检查容器是否运行
docker ps

# 3. 测试API
curl http://localhost:8000/health
```

### 问题3: 断点文件损坏

```python
# 删除断点文件重新开始
import os
os.remove("progress.json")
```

## 📝 开发计划

- [ ] 支持更多OCR服务（百度OCR、腾讯OCR）
- [ ] CLI命令行工具
- [ ] 批量处理优化
- [ ] Web界面
- [ ] Markdown输出格式
- [ ] 表格识别优化

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

## 🙏 致谢

- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) - 强大的开源OCR模型
- [OCR.space](https://ocr.space/) - 免费的OCR API服务
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF处理库

---

**如果这个项目对你有帮助，请给个Star⭐️!**
