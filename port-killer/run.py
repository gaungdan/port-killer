#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Port Killer Tool - 快速启动脚本
用于开发环境快速启动应用。
"""
import io
import os
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
REQUIREMENTS_FILE = PROJECT_ROOT / "requirements.txt"
REQUIRED_MODULES = ("customtkinter", "psutil")


if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")


def get_missing_dependencies() -> list[str]:
    """返回当前环境缺失的运行依赖。"""
    missing = []
    for module_name in REQUIRED_MODULES:
        try:
            __import__(module_name)
        except ImportError:
            missing.append(module_name)
    return missing


def install_dependencies() -> bool:
    """安装 requirements.txt 中声明的依赖。"""
    print("[INFO] 正在安装项目依赖...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(REQUIREMENTS_FILE)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=PROJECT_ROOT,
        )
    except Exception as exc:
        print(f"[ERROR] 安装异常: {exc}")
        return False

    if result.returncode == 0:
        print("[OK] 依赖安装成功")
        return True

    print(f"[ERROR] 依赖安装失败: {result.stderr}")
    return False


def ensure_dependencies() -> bool:
    """检查运行依赖，缺失时尝试自动安装。"""
    print("[1/2] 检查依赖...")
    missing = get_missing_dependencies()
    if not missing:
        print("[OK] 依赖已安装")
        return True

    print(f"[WARN] 缺少依赖: {', '.join(missing)}")
    if not install_dependencies():
        print("\n请手动执行:")
        print(f"  {sys.executable} -m pip install -r {REQUIREMENTS_FILE}")
        return False

    missing = get_missing_dependencies()
    if missing:
        print(f"[ERROR] 依赖仍然缺失: {', '.join(missing)}")
        return False

    print("[OK] 所有依赖已就绪")
    return True


def main():
    """快速启动应用。"""
    os.chdir(PROJECT_ROOT)

    print("=" * 50)
    print("Port Killer Tool - 快速启动")
    print("=" * 50)
    print()

    if not ensure_dependencies():
        sys.exit(1)

    print()
    print("[2/2] 启动应用...")
    print()

    try:
        from ui.app import PortKillerApp

        app = PortKillerApp()
        app.mainloop()
    except Exception as exc:
        print(f"启动失败: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
