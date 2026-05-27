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

def check_and_install_dependencies():
    """检查并安装缺失的依赖"""
    print("[2/4] 检查依赖...")
    missing = []

    try:
        import customtkinter
    except ImportError:
        missing.append("customtkinter")

    try:
        import psutil
    except ImportError:
        missing.append("psutil")

    if missing:
        print(f"[WARN] 缺少依赖: {', '.join(missing)}")
        print("\n[INFO] 正在安装缺失的依赖...")
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
                capture_output=True,
                text=True,
                encoding='utf-8',
            )
            if result.returncode == 0:
                print("[OK] 依赖安装成功")
                return True
            else:
                print(f"[ERROR] 依赖安装失败: {result.stderr}")
                return False
        except Exception as e:
            print(f"[ERROR] 安装异常: {e}")
            return False
    else:
        print("[OK] 依赖已安装")
        return True

def main():
    """快速启动脚本"""
    project_root = Path(__file__).parent

    print("=" * 50)
    print("Port Killer Tool - 快速启动")
    print("=" * 50)
    print()

    # 检查依赖
    print("[1/4] 检查依赖...")
    try:
        import customtkinter
        import psutil
        print("[OK] 依赖已安装")
    except ImportError as e:
        print(f"[ERROR] 缺少依赖: {e}")
        print("\n自动安装依赖...")
        print("=" * 50)
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True,
            encoding='utf-8',
        )
        if result.returncode == 0:
            print("[OK] 依赖安装成功")
            print("=" * 50)
            print()
        else:
            print(f"[ERROR] 自动安装失败: {result.stderr}")
            print("\n请手动执行:")
            print("  pip install -r requirements.txt")
            sys.exit(1)

    print()
    print("[3/4] 检查依赖...")
    missing = []
    try:
        import customtkinter
    except ImportError:
        missing.append("customtkinter")
    try:
        import psutil
    except ImportError:
        missing.append("psutil")

    if missing:
        print(f"[ERROR] 依赖仍然缺失: {', '.join(missing)}")
        print("\n请手动安装:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    print("[OK] 所有依赖已就绪")

    print()
    print("[4/4] 启动应用...")
    print()

    # 启动应用
    try:
        from ui.app import PortKillerApp
        app = PortKillerApp()
        app.mainloop()
    except Exception as e:
        print(f"启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
