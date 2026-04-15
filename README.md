# PythonTools

A collection of Python utility scripts.

## Project Structure

```
PythonTools/
├── src/              # Python packages/modules
├── scripts/          # Standalone executable scripts
├── tests/            # Unit tests
├── pyproject.toml    # Project configuration
└── README.md
```

## Getting Started

```bash
# Install the package in development mode
pip install -e .

# Run tests
pytest
```

## Scripts

- `scripts/split_excel.py` - 将 Excel 文件按指定行数分割为多个文件，每个文件包含表头
- `scripts/call_api_with_excel.py` - 遍历文件夹中的 Excel 文件，按顺序调用 API，支持自定义请求头和间隔时间

### call_api_with_excel.py

```bash
# 基本用法
python scripts/call_api_with_excel.py --folder /path/to/excels

# 指定间隔和 URL
python scripts/call_api_with_excel.py --folder /path/to/excels --interval 20 --url https://api.example.com/upload

# 带自定义 Header
python scripts/call_api_with_excel.py --folder /path/to/excels --header-key Authorization --header-value "Bearer xxx"
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--folder` | Excel 文件夹路径 | 必需 |
| `--interval` | 调用间隔（分钟） | 20 |
| `--url` | API 地址 | `https://api.example.com/upload` |
| `--header-key` | 自定义请求头 key | - |
| `--header-value` | 自定义请求头 value | - |
