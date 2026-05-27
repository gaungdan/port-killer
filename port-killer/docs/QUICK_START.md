# Port Killer Tool - 快速参考

## 📦 项目完成清单

- ✅ 完整的项目结构（模块化设计）
- ✅ 现代化 UI（customtkinter 深色主题）
- ✅ 端口查询功能（netstat 集成）
- ✅ 进程杀死功能（taskkill 集成）
- ✅ 端口状态表格展示
- ✅ 多线程处理（UI 不卡顿）
- ✅ 实时日志输出（等宽字体）
- ✅ 异常处理（完善的错误提示）
- ✅ 防重复处理（已杀死 PID 记录）
- ✅ 打包脚本（build.bat）
- ✅ 完整文档（README、docs/）

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 运行应用
```bash
python main.py
# 或
python run.py
```

### 3. 打包为 EXE
```bash
build.bat
```

## 📁 文件结构

```
port-killer/
├── main.py                 # 入口
├── run.py                  # 快速启动脚本
├── build.bat              # 打包脚本
├── requirements.txt       # 依赖
├── README.md              # 项目说明
│
├── ui/
│   ├── __init__.py
│   ├── app.py             # UI 主窗口
│   ├── table_view.py      # 端口表格视图
│   └── log_panel.py       # 日志面板
│
├── service/
│   ├── __init__.py
│   ├── port_service.py    # 端口业务逻辑
│   ├── process_service.py # 进程管理服务
│   └── logger_service.py   # 日志服务
│
├── model/
│   ├── __init__.py
│   └── port_info.py       # 端口数据模型
│
└── utils/
    ├── __init__.py
    ├── cmd_utils.py       # 命令执行工具
    ├── process_utils.py   # 进程解析工具
    └── time_utils.py      # 时间格式化工具
```

## 💡 使用示例

### 释放单个端口
```
输入: 8080
点击: Kill Port
```

### 释放多个端口
```
输入: 8080,8081,8082
点击: Kill Port
```

### 仅查询状态
```
输入: 9001
点击: Refresh
```

## 🔧 核心功能

| 功能 | 说明 |
|------|------|
| Kill Port | 查询并杀死占用端口的进程 |
| Refresh | 仅查询端口状态，不杀死 |
| Clear Log | 清空日志并重置记录 |

## 📋 日志格式

```
[INFO] 处理端口: 8080
[INFO] 执行命令: netstat -ano | findstr :8080

[OUTPUT]
TCP    0.0.0.0:8080     0.0.0.0:0     LISTENING     12345

[INFO] 发现 PID: 12345 (java.exe)
[INFO] 执行: taskkill /PID 12345 /F

[SUCCESS]
成功: 已终止 PID 为 12345 的进程。
```

## ⚙️ 系统要求

- Windows 10/11
- Python 3.12+
- 管理员权限（用于杀死进程）

## 🎨 UI 特点

- 深色主题（类似 IDEA/Postman）
- 端口状态表格（Port/PID/Process/Status）
- 圆角按钮，hover 效果
- 实时日志输出
- 自适应窗口大小
- 等宽字体日志

## 📝 代码特点

- 模块化分层设计（ui/service/model/utils）
- 完整的类型注解
- 异常处理完善
- 多线程安全
- 扁平化架构

## 🔐 权限说明

- **查询端口**：普通用户
- **杀死进程**：需要管理员权限
  - 右键 EXE → "以管理员身份运行"

## 📚 文档

- [README.md](README.md) - 项目说明
- [docs/INSTALL.md](docs/INSTALL.md) - 详细安装指南
- [docs/PROJECT_SUMMARY.md](docs/PROJECT_SUMMARY.md) - 项目总结

## 🚀 后续扩展

1. 自动刷新端口状态（每 5 秒）
2. 一键 Kill All Java
3. 历史记录保存
4. 常用端口配置
5. 系统托盘最小化

---

**项目已完成！可以直接运行或打包为 EXE。** 🎉