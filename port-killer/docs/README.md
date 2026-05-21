你现在是一名资深 Python 桌面应用开发工程师。

请帮我开发一个完整的 Windows 桌面工具，项目名称：

# Port Killer Tool

这是一个用于 Java / SpringBoot 开发过程中快速释放端口的小工具。

技术要求如下：

# 技术栈

必须使用：

* Python 3.12+
* customtkinter（现代化 UI）
* subprocess
* threading
* psutil（如果需要）

禁止：

* web 技术
* electron
* 浏览器方案

目标是：

* 原生 Windows 桌面工具
* 类似开发者工具风格
* 深色主题
* UI 类似 IDEA / Postman / Apifox

---

# 核心功能

实现以下功能：

## 1. 输入端口号

用户可以输入：

```text
9001
```

或者：

```text
9001,9002,9003
```

支持多个端口。

---

## 2. 查询端口占用

程序需要自动执行：

```cmd
netstat -ano | findstr :PORT
```

并实时展示：

* 执行的命令
* CMD 输出结果

在 GUI 日志区域中。

---

## 3. 自动识别 PID

从 netstat 输出中提取：

```text
LISTENING       9988
```

中的 PID。

---

## 4. Kill 进程

自动执行：

```cmd
taskkill /PID xxx /F
```

并在日志区域展示：

* 执行命令
* 执行结果

---

# GUI 要求

使用：

```python
import customtkinter as ctk
```

UI 风格要求：

* 深色主题
* 现代化
* 程序员工具风格
* 类似 JetBrains 系列工具

---

# 页面布局

顶部：

* 标题：
  Port Killer Tool

中间：

* Port 输入框
* Kill Port 按钮
* Refresh 按钮
* Clear Log 按钮

下方：

* 大型日志输出区域
* 支持自动滚动
* 支持多行
* 使用等宽字体

---

# 日志区域要求

日志区域必须实时输出：

例如：

```text
[INFO] 执行命令:
netstat -ano | findstr :9003

[OUTPUT]
TCP    0.0.0.0:9003     0.0.0.0:0     LISTENING     21212

[INFO] 发现 PID:
21212

[INFO] 执行:
taskkill /PID 21212 /F

[SUCCESS]
成功: 已终止 PID 为 21212 的进程。
```

---

# 多线程要求

必须使用：

```python
threading.Thread
```

避免：

* UI 卡死
* 按钮无响应

所有 CMD 执行都必须放到后台线程。

---

# 额外功能（必须实现）

## 1. 自动识别 java.exe

显示：

```text
java.exe
```

或者：

```text
node.exe
```

进程名称。

---

## 2. 支持批量 Kill

输入：

```text
9001,9002,9003
```

时：

逐个处理。

---

## 3. 防止重复 Kill

如果 PID 已处理：

不要重复 taskkill。

---

## 4. 异常处理

例如：

* 端口不存在
* 没有权限
* taskkill 失败
* 命令执行失败

都需要在日志区域清晰展示。

---

# 代码结构要求

必须拆分模块。

目录结构：

```text
port-killer/
│
├── main.py
│
├── ui/
│   └── app.py
│
├── service/
│   └── port_service.py
│
├── utils/
│   └── cmd_utils.py
│
└── requirements.txt
```

---

# 编码要求

必须：

* 使用类封装
* 添加类型注解
* 添加详细注释
* 结构清晰
* 可维护
* 符合工程化标准

---

# 输出要求

请直接输出：

1. 完整项目目录结构
2. 每个文件完整代码
3. requirements.txt
4. 如何运行
5. 如何打包 exe

---

# EXE 打包要求

必须提供：

```bash
pyinstaller --onefile --windowed main.py
```

相关完整说明。

---

# UI 细节要求

* 圆角按钮
* hover 效果
* 深色背景
* 合理间距
* 自适应窗口大小
* 最小窗口尺寸限制

---

# 高级增强（如果能实现）

如果方便，请额外实现：

## 自动刷新端口状态

每 5 秒刷新一次。

## 端口状态表格

显示：

* Port
* PID
* Process Name
* Status

## 一键 Kill All Java

自动 Kill：

```text
java.exe
```

相关端口。

---

# 最终目标

生成一个：

* 真正可运行
* 现代化
* 程序员风格
* 工程化
* 可直接开发运行

的 Python 桌面应用。

不要只给代码片段。

必须输出完整工程级实现。
