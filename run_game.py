#!/usr/bin/env python3
"""
全方位シューティングゲーム起動スクリプト
"""
import sys
import os

# src ディレクトリをPythonパスに追加
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# ゲーム開始
if __name__ == '__main__':
    from main import main
    main()
