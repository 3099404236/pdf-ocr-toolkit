# PDF OCR Toolkit 使用指南

## 快速开始

### 1. 安装

```bash
pip install pdf-ocr-toolkit
```

### 2. 获取OCR API密钥（免费）

访问 https://ocr.space/ocrapi 注册获取免费API密钥：
- 免费额度：25,000次/月
- 无需信用卡
- 立即可用

### 3. 第一个程序

创建 `test.py`：

```python
from pdf_ocr_toolkit import convert_pdf

text = convert_pdf(
    "你的PDF文件.pdf",
    service="ocr_space",
    api_key="你的API密钥"
)

print(text)
```

运行：
```bash
python test.py
```

## 常见使用场景

### 场景1: 学术论文处理

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(
    service="ocr_space",
    api_key="your_key",
    show_progress=True
)

# 转换论文
text = converter.convert("2410.07222v2.pdf", output="paper.txt")
```

### 场景2: 教材电子化

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(
    service="ocr_space",
    api_key="your_key",
    checkpoint=True,  # 大文件必须开启
    checkpoint_interval=10
)

# 418页的教材
text = converter.convert(
    "公司金融学习指导.pdf",
    output="textbook.txt",
    checkpoint_file="progress.json"
)
```

### 场景3: 批量处理

```python
from pdf_ocr_toolkit import PDFConverter
import os

converter = PDFConverter(service="ocr_space", api_key="your_key")

# 批量处理文件夹中的所有PDF
pdf_dir = "pdfs/"
output_dir = "texts/"

for filename in os.listdir(pdf_dir):
    if filename.endswith('.pdf'):
        pdf_path = os.path.join(pdf_dir, filename)
        txt_path = os.path.join(output_dir, filename.replace('.pdf', '.txt'))

        print(f"处理: {filename}")
        text = converter.convert(pdf_path, output=txt_path)
        print(f"✓ 完成")
```

## 本地Docker部署（高级）

### 1. 启动Docker容器

```bash
# 克隆DeepSeek-OCR仓库
git clone https://github.com/Bogdanovich77/DeekSeek-OCR---Dockerized-API.git

cd DeekSeek-OCR---Dockerized-API

# 启动容器（需要GPU）
docker compose up -d

# 等待模型加载（约2-3分钟）
docker logs -f deepseek-ocr-vllm
```

### 2. 使用本地服务

```python
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(service="local_docker")
text = converter.convert("book.pdf")
```

## 故障排查

### 问题1: ModuleNotFoundError

```bash
# 确保安装了所有依赖
pip install -r requirements.txt
```

### 问题2: API密钥无效

```python
# 测试API密钥
from pdf_ocr_toolkit import PDFConverter

converter = PDFConverter(service="ocr_space", api_key="your_key")
print(converter.get_service_info())
```

### 问题3: Docker连接失败

```bash
# 检查Docker状态
docker ps

# 检查日志
docker logs deepseek-ocr-vllm

# 测试API
curl http://localhost:8000/health
```

## 性能优化建议

### 1. 使用断点续传

对于大文件（>50页），务必启用断点：

```python
converter = PDFConverter(
    service="ocr_space",
    api_key="your_key",
    checkpoint=True,
    checkpoint_interval=10  # 每10页保存
)
```

### 2. 选择合适的服务

| 服务 | 适用场景 | 速度 | 成本 |
|------|---------|------|------|
| OCR.space | 小中型文件 | 中等 | 免费 |
| Local Docker | 大型文件、批量 | 快 | 需GPU |

### 3. 批量处理优化

```python
# 复用转换器对象
converter = PDFConverter(service="ocr_space", api_key="your_key")

for pdf in pdf_list:
    text = converter.convert(pdf)  # 复用连接
```

## 常见问题 (FAQ)

**Q: 免费额度用完了怎么办？**
A: 可以切换到本地Docker服务，或者等待下个月额度重置。

**Q: 支持哪些语言？**
A: OCR.space支持26+种语言，包括中文、英文、日文等。

**Q: 识别精度如何？**
A: OCR.space: 85-90%，Local Docker: 90-95%

**Q: 可以识别表格吗？**
A: 可以识别文字，但表格结构可能需要后处理。

**Q: 如何贡献代码？**
A: 欢迎提交PR到GitHub仓库！

## 下一步

- 尝试处理你的第一个PDF
- 了解更多示例：`examples/` 目录
- 加入社区讨论
- 给项目Star⭐️支持我们！

---

如有问题，请提交Issue: https://github.com/yourusername/pdf-ocr-toolkit/issues
