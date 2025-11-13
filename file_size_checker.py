#!/usr/bin/env python3
"""
ファイルサイズチェッカー
指定されたファイルやディレクトリのサイズを確認するプログラム
"""

import os
import sys
from pathlib import Path


def format_size(size_bytes):
    """
    バイトサイズを人間が読みやすい形式に変換

    Args:
        size_bytes (int): バイト単位のサイズ

    Returns:
        str: フォーマットされたサイズ文字列
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} PB"


def get_file_size(file_path):
    """
    ファイルサイズを取得

    Args:
        file_path (str): ファイルパス

    Returns:
        int: ファイルサイズ（バイト）
    """
    return os.path.getsize(file_path)


def get_directory_size(directory_path):
    """
    ディレクトリ内の全ファイルの合計サイズを取得

    Args:
        directory_path (str): ディレクトリパス

    Returns:
        int: 合計サイズ（バイト）
    """
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(directory_path):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            try:
                total_size += os.path.getsize(file_path)
            except OSError as e:
                print(f"警告: {file_path} のサイズ取得に失敗しました: {e}", file=sys.stderr)
    return total_size


def check_size(path):
    """
    指定されたパスのサイズを確認して表示

    Args:
        path (str): 確認するファイルまたはディレクトリのパス
    """
    path_obj = Path(path)

    if not path_obj.exists():
        print(f"エラー: '{path}' が見つかりません", file=sys.stderr)
        return

    if path_obj.is_file():
        size = get_file_size(path)
        print(f"ファイル: {path}")
        print(f"  サイズ: {format_size(size)} ({size:,} bytes)")
    elif path_obj.is_dir():
        size = get_directory_size(path)
        print(f"ディレクトリ: {path}")
        print(f"  合計サイズ: {format_size(size)} ({size:,} bytes)")
    else:
        print(f"エラー: '{path}' は通常のファイルまたはディレクトリではありません", file=sys.stderr)


def main():
    """メイン関数"""
    if len(sys.argv) < 2:
        print("使用方法: python file_size_checker.py <ファイルまたはディレクトリのパス> [...]")
        print("\n例:")
        print("  python file_size_checker.py file.txt")
        print("  python file_size_checker.py /path/to/directory")
        print("  python file_size_checker.py file1.txt file2.txt directory/")
        sys.exit(1)

    # コマンドライン引数で指定された各パスをチェック
    for path in sys.argv[1:]:
        check_size(path)
        if len(sys.argv) > 2:
            print()  # 複数のパスがある場合は空行で区切る


if __name__ == "__main__":
    main()
