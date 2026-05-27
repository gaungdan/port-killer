# 安装与使用指南

## 前置要求

- Windows 10 或更高版本
- Python 3.12+ （如果从源码运行）
- 管理员权限（用于杀死进程）

## 方式一：直接运行 EXE（推荐）

1. 下载 `Port Killer Tool.exe`
2. 右键选择"以管理员身份运行"
3. 输入端口号，点击"Kill Port"

## 方式二：从源码运行

### 1. 安装 Python

从 [python.org](https://www.python.org/downloads/) 下载 Python 3.12+

### 2. 克隆或下载项目

```bash
git clone <repo-url>
cd port-killer
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行应用

```bash
python main.py
```

## 方式三：自己打包 EXE

### 前置条件

- 已安装 Python 3.12+
- 已安装项目依赖

### 打包步骤

#### Windows 用户（推荐）

双击运行 `build.bat` 脚本：

```bash
build.bat
```

脚本会自动：
1. 检查并安装 PyInstaller
2. 清理旧的构建文件
3. 打包为单文件 EXE
4. 输出到 `dist/Port Killer Tool.exe`

#### 手动打包

```bash
# 1. 安装 PyInstaller
pip install pyinstaller

# 2. 打包
pyinstaller --onefile --windowed ^
    --name "Port Killer Tool" ^
    main.py

# 3. EXE 文件在 dist 目录中
```

## 使用教程

### 基本操作

1. **启动应用**
   - 双击 EXE 或运行 `python main.py`

2. **输入端口号**
   - 单个：`9001`
   - 多个：`9001,9002,9003`

3. **选择操作**
   - **Kill Port** - 查询并杀死进程
   - **Refresh** - 仅查询状态
   - **Clear Log** - 清空日志

### 实际场景

#### 场景 1：释放 Spring Boot 端口

```
输入: 8080
点击: Kill Port
结果: 自动杀死占用 8080 的 java.exe 进程
```

#### 场景 2：批量释放多个端口

```
输入: 8080,8081,8082
点击: Kill Port
结果: 逐个处理三个端口
```

#### 场景 3：仅查询端口状态

```
输入: 9001
点击: Refresh
结果: 显示端口是否被占用，不杀死进程
```

## 常见问题

### Q1: 运行时提示"没有权限"

**原因**：杀死进程需要管理员权限

**解决**：
- 右键 EXE → "以管理员身份运行"
- 或在命令行中以管理员身份运行

### Q2: 打包后 EXE 无法运行

**原因**：可能缺少依赖或路径问题

**解决**：
```bash
# 重新打包，添加详细信息
pyinstaller --onefile --windowed --console main.py
# 查看控制台输出的错误信息
```

### Q3: 如何卸载应用

**方法**：
- 直接删除 EXE 文件
- 或删除整个项目文件夹

### Q4: 如何修改应用图标

**步骤**：
1. 准备 256x256 像素的 `.ico` 文件
2. 放在项目根目录，命名为 `icon.ico`
3. 重新打包：
   ```bash
   pyinstaller --onefile --windowed --icon=icon.ico main.py
   ```

### Q5: 打包后的 EXE 很大（100+ MB）

**原因**：包含了完整的 Python 运行时

**优化方案**：
- 使用 UPX 压缩（可减小 30-50%）
- 或使用 Nuitka 编译（更复杂但效果更好）

## 系统要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 |
| 内存 | 最少 512 MB |
| 磁盘 | 最少 50 MB（EXE 版本） |
| 权限 | 管理员 |

## 性能指标

- 启动时间：< 2 秒
- 查询端口：< 1 秒
- 杀死进程：< 1 秒
- 内存占用：< 100 MB

## 技术支持

如遇问题，请检查：

1. **Python 版本**
   ```bash
   python --version
   ```

2. **依赖安装**
   ```bash
   pip list | findstr customtkinter
   ```

3. **权限检查**
   - 以管理员身份运行

4. **日志信息**
   - 查看应用内的日志输出

## 更新日志

### v1.0 (2024-05-21)
- ✅ 初始版本发布
- ✅ 支持单/多端口查询
- ✅ 自动识别进程名称
- ✅ 防重复杀死
- ✅ 现代化 UI

---

**祝您使用愉快！** 🚀
