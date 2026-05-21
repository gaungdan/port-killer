@echo off
chcp 65001 >nul
echo ========================================
echo Port Killer Tool - 打包脚本
echo ========================================
echo.

echo [1/4] 检查 PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 未找到 PyInstaller，正在安装...
    pip install pyinstaller
)

echo [2/4] 清理旧的构建文件...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist *.spec del *.spec

echo [3/4] 开始打包...
pyinstaller --onefile --windowed ^
    --name "Port Killer Tool" ^
    --add-data "requirements.txt:." ^
    --distpath "./dist" ^
    --buildpath "./build" ^
    main.py

echo [4/4] 打包完成！
echo.
echo ========================================
echo EXE 文件位于: dist\Port Killer Tool.exe
echo ========================================
echo.
pause
