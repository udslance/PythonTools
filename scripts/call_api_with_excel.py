#!/usr/bin/env python3
"""
Excel API Caller

遍历指定文件夹中的 Excel 文件，按顺序以每个 Excel 作为参数调用 API，
支持自定义请求头和时间间隔配置。
"""

import argparse
import logging
import time
from pathlib import Path

import requests


def setup_logging() -> None:
    """配置日志格式为带时间戳的格式"""
    logging.basicConfig(
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        level=logging.INFO,
    )


def get_excel_files(folder: Path) -> list[Path]:
    """获取文件夹下所有 Excel 文件并按名称排序"""
    excel_files = list(folder.glob("*.xlsx")) + list(folder.glob("*.xls"))
    excel_files.sort(key=lambda x: x.name)
    return excel_files


def call_api(url: str, excel_path: Path, headers: dict) -> bool:
    """
    使用 multipart/form-data 形式发送 Excel 文件到 API

    Args:
        url: API 地址
        excel_path: Excel 文件路径
        headers: 自定义请求头

    Returns:
        请求是否成功（状态码 200-299）
    """
    try:
        with open(excel_path, "rb") as f:
            files = {
                "file": (
                    excel_path.name,
                    f,
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )
            }
            response = requests.post(url, files=files, headers=headers, timeout=60)
            return 200 <= response.status_code < 300
    except requests.RequestException as e:
        logging.error(f"Request failed: {e}")
        return False


def main() -> None:
    parser = argparse.ArgumentParser(
        description="遍历 Excel 文件并调用 API"
    )
    parser.add_argument(
        "--folder",
        type=Path,
        required=True,
        help="Excel 文件夹路径",
    )
    parser.add_argument(
        "--interval",
        type=int,
        default=20,
        help="调用间隔时间（分钟），默认 20 分钟",
    )
    parser.add_argument(
        "--url",
        type=str,
        default="https://api.example.com/upload",
        help="API 地址",
    )
    parser.add_argument(
        "--header-key",
        type=str,
        help="自定义请求头 key（如 Authorization）",
    )
    parser.add_argument(
        "--header-value",
        type=str,
        help="自定义请求头 value",
    )

    args = parser.parse_args()

    setup_logging()

    # 验证文件夹存在
    if not args.folder.is_dir():
        logging.error(f"Folder not found: {args.folder}")
        return

    # 获取 Excel 文件
    excel_files = get_excel_files(args.folder)
    if not excel_files:
        logging.warning(f"No Excel files found in: {args.folder}")
        return

    logging.info(f"Found {len(excel_files)} Excel file(s)")

    # 构建请求头
    headers = {}
    if args.header_key and args.header_value:
        headers[args.header_key] = args.header_value
        logging.info(f"Using custom header: {args.header_key}")

    # 遍历并调用
    for i, excel_path in enumerate(excel_files, 1):
        logging.info(f"[{i}/{len(excel_files)}] Calling API with file: {excel_path.name}")

        success = call_api(args.url, excel_path, headers)

        if success:
            logging.info(f"API call successful for: {excel_path.name}")
        else:
            logging.warning(f"API call failed for: {excel_path.name}")

        # 如果不是最后一个文件，等待间隔时间
        if i < len(excel_files):
            interval_seconds = args.interval * 60
            logging.info(f"Waiting {args.interval} minute(s) before next call...")
            time.sleep(interval_seconds)

    logging.info("All API calls completed")


if __name__ == "__main__":
    main()
