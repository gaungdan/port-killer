# Port Killer Tool

一个用于 Java/SpringBoot 开发过程中快速释放端口的 Windows 桌面工具。

## 功能特性

- ✅ 支持单个或多个端口查询
- ✅ 自动识别占用端口的进程 PID
- ✅ 显示进程名称（如 java.exe、node.exe）
- ✅ 一键杀死占用进程
- ✅ 实时日志输出
- ✅ 防止重复杀死同一 PID
- ✅ 现代化深色主题 UI
- ✅ 多线程后台执行，不卡 UI

## 技术栈

- Python 3.12+
- customtkinter 5.2.2（现代化 UI）
- psutil 5.9.8（进程管理）
- subprocess（系统命令执行）
- threading（多线程）

## 项目结构

```
port-killer/
├── main.py                 # 应用入口
├── requirements.txt        # 依赖配置
├── ui/
│   ├── __init__.py
│   └── app.py             # UI 主窗口
├── service/
│   ├── __init__.py
│   └── port_service.py    # 端口服务逻辑
└── utils/
    ├── __init__.py
    └── cmd_utils.py       # 命令执行工具
```

## 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python main.py
```

## 使用说明

### 基本操作

1. **输入端口号**
   - 单个端口：`9001`
   - 多个端口：`9001,9002,9003`

2. **Kill Port** - 查询并杀死占用端口的进程
3. **Refresh** - 仅查询端口状态，不杀死进程
4. **Clear Log** - 清空日志并重置已杀死 PID 记录

### 日志输出示例

```
[INFO] 处理端口: 9001
[INFO] 执行命令: netstat -ano | findstr :9001

[OUTPUT]
TCP    0.0.0.0:9001     0.0.0.0:0     LISTENING     12345

[INFO] 发现 PID: 12345 (java.exe)
[INFO] 执行: taskkill /PID 12345 /F

[SUCCESS]
成功: 已终止 PID 为 12345 的进程。
```

## 打包为 EXE

### 方法 1：使用 PyInstaller（推荐）

#### 1. 安装 PyInstaller

```bash
pip install pyinstaller
```

#### 2. 打包为单文件 EXE

```bash
pyinstaller --onefile --windowed --icon=icon.ico main.py
```

参数说明：
- `--onefile` - 打包为单个 EXE 文件

- `--windowed` - 隐藏控制台窗口

- `--icon=icon.ico` - 设置应用图标（可选）

```bash
pyinstaller --onefile --windowed --name "Port Killer Tool" --icon=icon.ico main.py
```

  

#### 3. 输出位置

打包完成后，EXE 文件位于：
```
dist/main.exe
```

#### 4. 完整打包脚本

创建 `build.bat` 文件：

```batch
@echo off
echo 清理旧的构建文件...
rmdir /s /q build dist *.spec 2>nul

echo 开始打包...
pyinstaller --onefile --windowed --name "Port Killer Tool" ^
    --add-data ".:." ^
    main.py

echo 打包完成！
echo EXE 文件位于: dist\Port Killer Tool.exe
pause
```

运行：
```bash
build.bat
```

### 方法 2：使用 cx_Freeze

#### 1. 安装 cx_Freeze

```bash
pip install cx_Freeze
```

#### 2. 创建 setup.py

```python
from cx_Freeze import setup, Executable

setup(
    name="Port Killer Tool",
    version="1.0",
    description="Windows 端口释放工具",
    executables=[Executable("main.py", base="Win32GUI")]
)
```

#### 3. 打包

```bash
python setup.py build
```

## 常见问题

### Q: 提示"没有权限"？
A: 需要以管理员身份运行应用。右键 EXE → 以管理员身份运行。

### Q: 如何添加应用图标？
A: 
1. 准备一个 `icon.ico` 文件（256x256 像素）
2. 放在项目根目录
3. 打包时使用 `--icon=icon.ico` 参数

### Q: 打包后 EXE 很大？
A: 这是正常的，包含了 Python 运行时。可以使用 UPX 压缩：

```bash
pyinstaller --onefile --windowed --upx-dir=path/to/upx main.py
```

### Q: 如何在后台运行？
A: 使用 `--windowed` 参数打包后，应用启动时不会显示控制台窗口。

## 代码特点

- **模块化设计** - 清晰的职责分离
- **类型注解** - 完整的类型提示
- **多线程** - 后台执行命令，UI 不卡顿
- **异常处理** - 完善的错误提示
- **防重复** - 自动防止重复杀死同一 PID

## 开发指南

### 添加新功能

1. **业务逻辑** - 在 `service/port_service.py` 中添加
2. **UI 组件** - 在 `ui/app.py` 中添加
3. **系统命令** - 在 `utils/cmd_utils.py` 中添加

### 修改 UI 主题

编辑 `ui/app.py` 中的 `_setup_window()` 方法：

```python
ctk.set_appearance_mode("dark")  # "light", "dark", "system"
ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"
```

## 许可证

MIT License

## 作者

Port Killer Tool - 开发者工具

---

**提示**：首次运行需要管理员权限才能成功杀死进程。
