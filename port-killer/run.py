#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Port Killer Tool - 快速启动脚本
用于开发环境快速测试
"""
import sys
import subprocess
from pathlib import Path
import os
import io

# 设置 UTF-8 编码
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

os.chdir(Path(__file__).parent)

def main():
    """快速启动脚本"""
    project_root = Path(__file__).parent

    print("=" * 50)
    print("Port Killer Tool - 快速启动")
    print("=" * 50)
    print()

    # 检查依赖
    print("[1/3] 检查依赖...")
    try:
        import customtkinter
        import psutil
        print("[OK] 依赖已安装")
    except ImportError as e:
        print(f"[ERROR] 缺少依赖: {e}")
        print("\n安装依赖:")
        print("  pip install -r requirements.txt")
        sys.exit(1)

    print()
    print("[2/3] 启动应用...")
    print()

    # 启动应用
    try:
        from ui.app import PortKillerApp
        app = PortKillerApp()
        app.mainloop()
    except Exception as e:
        print(f"✗ 启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
