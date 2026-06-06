@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion
cd /d "%~dp0"

echo ========================================
echo Port Killer Tool - 打包脚本
echo ========================================
echo.

REM ============================================
REM [1/7] 检查 Python 环境
REM ============================================
echo [1/7] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] 未找到 Python，请先安装 Python 3.8+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)
for /f "delims=" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] !PYTHON_VERSION!

REM ============================================
REM [2/7] 创建虚拟环境
REM ============================================
echo.
echo [2/7] 创建虚拟环境...
if not exist venv (
    echo [INFO] 正在创建虚拟环境...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] 创建虚拟环境失败
        pause
        exit /b 1
    )
    echo [OK] 虚拟环境创建成功
) else (
    echo [OK] 虚拟环境已存在，跳过创建
)

REM ============================================
REM [3/7] 激活虚拟环境
REM ============================================
echo.
echo [3/7] 激活虚拟环境...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] 激活虚拟环境失败
    pause
    exit /b 1
)
echo [OK] 虚拟环境已激活

REM ============================================
REM [4/7] 升级 pip 并安装依赖
REM ============================================
echo.
echo [4/7] 安装项目依赖...
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] 依赖安装失败
    pause
    exit /b 1
)
echo [OK] 依赖安装完成

REM ============================================
REM [5/7] 确认 PyInstaller 可用
REM ============================================
echo.
echo [5/7] 确认 PyInstaller...
python -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo [WARN] PyInstaller 未安装，正在安装...
    pip install pyinstaller
    if errorlevel 1 (
        echo [ERROR] PyInstaller 安装失败
        pause
        exit /b 1
    )
)
echo [OK] PyInstaller 就绪

REM ============================================
REM [6/7] 清理旧构建并打包
REM ============================================
echo.
echo [6/7] 开始打包...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist "Port Killer Tool.spec" del "Port Killer Tool.spec" 2>nul
echo [INFO] 清理完成，正在打包...

pyinstaller ^
    --onefile ^
    --windowed ^
    --icon "icon.ico" ^
    --name "Port Killer Tool" ^
    --add-data "requirements.txt;." ^
    --hidden-import psutil ^
    --hidden-import PIL ^
    --hidden-import PIL._imagingtk ^
    --hidden-import PIL.Image ^
    --hidden-import PIL._tkinter_finder ^
    --collect-all customtkinter ^
    --distpath "./dist" ^
    --workpath "./build" ^
    main.py

if errorlevel 1 (
    echo [ERROR] 打包过程出错
    pause
    exit /b 1
)

REM ============================================
REM [7/7] 检查打包结果
REM ============================================
echo.
echo [7/7] 检查打包结果...
if exist "dist\Port Killer Tool.exe" (
    for %%A in ("dist\Port Killer Tool.exe") do set SIZE=%%~zA
    set /a SIZE_MB=!SIZE! / 1048576
    echo ========================================
    echo 打包成功！
    echo 路径: dist\Port Killer Tool.exe
    echo 大小: !SIZE_MB! MB
    echo ========================================
) else (
    echo ========================================
    echo 打包失败：未找到生成的 exe 文件
    echo ========================================
)
echo.
pause
