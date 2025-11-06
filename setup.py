"""Setup script for pdf-ocr-toolkit"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pdf-ocr-toolkit",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="一行代码将PDF转为文本 - 支持多种免费OCR服务",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/pdf-ocr-toolkit",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyMuPDF>=1.23.0",
        "requests>=2.31.0",
        "Pillow>=10.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "pdf-ocr=pdf_ocr_toolkit.cli:main",
        ],
    },
    keywords="pdf ocr text-extraction deepseek-ocr ocr-space",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/pdf-ocr-toolkit/issues",
        "Source": "https://github.com/yourusername/pdf-ocr-toolkit",
    },
)
