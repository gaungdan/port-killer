# Scan Java 功能优化计划

## 目标
优化 "Scan Java" 功能，使其只显示本地实际启动的 Java 进程占用的端口，过滤掉附加的服务名称和干扰信息。

## 当前问题
- `scan_java_services()` 显示所有 Java 进程占用的端口，包括附加的服务名称
- 用户本地启动了 5 个端口：9999, 8090, 8081, 8082, 8083（Java）+ 4200（Angular 前端）
- 扫描结果中包含过多的附加信息，不够清晰

## 优化方案

### 1. 改进进程过滤逻辑
**文件**: `utils/process_utils.py`

- 增强 `is_excluded_process()` 函数，排除更多系统进程和附加服务
- 添加白名单机制，只保留直接启动的 Java 应用（通过 JAR 文件或主类名识别）
- 排除 Windows 系统服务、守护进程等

### 2. 优化 JAR 名称提取
**文件**: `utils/process_utils.py` - `extract_jar_name()`

- 改进正则表达式，更准确地提取 JAR 文件名
- 处理路径中的特殊字符和空格
- 如果无法提取 JAR 名称，使用主类名作为备选

### 3. 改进扫描结果展示
**文件**: `service/process_service.py` - `scan_java_services()`

- 按端口号排序结果，便于查看
- 去重处理：同一 PID 的多个端口只显示一次（如果有）
- 添加进程启动时间过滤：只显示最近启动的进程（可选）

### 4. UI 优化
**文件**: `ui/app.py` - `_scan_java_worker()`

- 在日志中清晰显示扫描结果数量
- 按端口号排序显示
- 简化日志输出，只显示关键信息：Port, PID, JAR Name

## 实现步骤

### Step 1: 增强进程过滤
```python
# 在 is_excluded_process() 中添加更多排除条件
- 排除 Windows 系统进程（svchost.exe, services.exe 等）
- 排除开发工具进程（gradle daemon, maven daemon）
- 排除 IDE 进程及其子进程
```

### Step 2: 改进 JAR 名称提取
```python
# 优化 extract_jar_name() 的正则表达式
- 处理带空格的路径
- 处理 Windows 路径分隔符
- 提取更准确的应用名称
```

### Step 3: 优化扫描逻辑
```python
# 在 scan_java_services() 中
- 按端口号排序
- 去重处理
- 添加结果验证
```

### Step 4: 更新 UI 显示
```python
# 在 _scan_java_worker() 中
- 显示扫描到的进程总数
- 按端口号排序显示
- 简化日志输出格式
```

## 预期效果
- 扫描结果只显示 5 个 Java 进程：9999, 8090, 8081, 8082, 8083
- 清晰显示每个进程的 Port, PID, JAR Name
- 去除附加的服务名称和干扰信息
- 结果按端口号排序，便于查看

## 相关文件
- `utils/process_utils.py` - 进程工具函数
- `service/process_service.py` - 进程服务
- `ui/app.py` - UI 应用
- `model/port_info.py` - 端口信息模型

## 优先级
1. 增强进程过滤逻辑（高）
2. 改进 JAR 名称提取（中）
3. 优化扫描结果展示（中）
4. UI 优化（低）
