import argparse
from pathlib import Path

import openpyxl


def split_excel(input_path: str, rows_per_file: int = 5):
    """按行数分割 Excel 文件为多个小文件，每个包含表头"""
    wb = openpyxl.load_workbook(input_path)
    ws = wb.active

    # 提取表头（第一行）和数据（剩余行）
    headers = [cell for cell in ws[1]]
    all_data = list(ws.iter_rows(min_row=2, values_only=True))

    # 计算分割后的文件数量
    total_files = (len(all_data) + rows_per_file - 1) // rows_per_file

    # 生成输出文件名：原名_序号.xlsx
    input_file = Path(input_path)
    stem = input_file.stem
    suffix = input_file.suffix

    for i in range(total_files):
        # 创建新工作簿
        new_wb = openpyxl.Workbook()
        new_ws = new_wb.active

        # 写入表头
        new_ws.append([cell.value for cell in headers])

        # 写入对应数据块
        start_idx = i * rows_per_file
        end_idx = start_idx + rows_per_file
        for row in all_data[start_idx:end_idx]:
            new_ws.append(row)

        # 保存文件
        output_path = input_file.parent / f"{stem}_{i + 1}{suffix}"
        new_wb.save(output_path)

    print(f"分割完成，共生成 {total_files} 个文件")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="按行数分割 Excel 文件")
    parser.add_argument("input", help="输入 Excel 文件路径")
    parser.add_argument("--rows", type=int, default=5, help="每个文件的行数（默认5）")
    args = parser.parse_args()

    split_excel(args.input, args.rows)
