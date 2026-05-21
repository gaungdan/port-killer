"""
进程工具模块
提供进程相关的工具函数
"""
import re
from typing import Optional


def extract_jar_name(cmdline: str) -> str:
    """
    从命令行中提取 JAR 文件名或主类名

    Args:
        cmdline: 进程命令行

    Returns:
        JAR 文件名或主类名，如果不存在返回空字符串
    """
    if not cmdline:
        return ""

    # 匹配 -jar 后面的 jar 文件名（处理带空格的路径）
    match = re.search(r'-jar\s+"?([^"\s]+\.jar)"?', cmdline, re.IGNORECASE)
    if match:
        jar_path = match.group(1)
        # 提取文件名（去掉路径）
        jar_name = jar_path.split('\\')[-1].split('/')[-1]
        return jar_name

    # 匹配主类名 (com.xxx.yyy.ZzzApplication 格式)
    match = re.search(r'(com\.[a-zA-Z0-9_.]+Application)\b', cmdline)
    if match:
        class_name = match.group(1)
        app_name = class_name.split('.')[-1]
        return app_name

    # 匹配主类名 (其他格式)
    match = re.search(r'(?:^|\s)([a-zA-Z_][a-zA-Z0-9_.]*Application)\s', cmdline)
    if match:
        return match.group(1).split('.')[-1]

    return ""


def is_java_process(process_name: str, cmdline: str) -> bool:
    """
    判断是否为 Java 进程

    Args:
        process_name: 进程名称
        cmdline: 进程命令行

    Returns:
        是否为 Java 进程
    """
    if process_name.lower() == "java.exe":
        return True

    if "java" in cmdline.lower():
        return True

    return False


def is_dev_server_process(process_name: str, cmdline: str) -> bool:
    """
    判断是否为开发服务器进程（Node.js, Python, Ruby 等）

    Args:
        process_name: 进程名称
        cmdline: 进程命令行

    Returns:
        是否为开发服务器进程
    """
    dev_processes = ["node.exe", "python.exe", "python", "ruby.exe", "go.exe"]

    if process_name.lower() in dev_processes:
        return True

    # 检查命令行中的开发服务器关键字
    keywords = ["ng serve", "npm start", "yarn start", "python -m", "rails server", "go run"]
    if any(keyword.lower() in cmdline.lower() for keyword in keywords):
        return True

    return False


def is_spring_boot_process(cmdline: str) -> bool:
    """
    判断是否为 Spring Boot 进程

    Args:
        cmdline: 进程命令行

    Returns:
        是否为 Spring Boot 进程
    """
    if not cmdline:
        return False

    keywords = ["spring", "spring-boot", "org.springframework.boot", ".jar", "Application"]
    return any(keyword.lower() in cmdline.lower() for keyword in keywords)


def is_excluded_process(process_name: str, cmdline: str) -> bool:
    """
    判断是否为需要排除的进程

    Args:
        process_name: 进程名称
        cmdline: 进程命令行

    Returns:
        是否需要排除
    """
    # IDE and build tool processes
    excluded_processes = [
        "idea64.exe", "idea.exe", "gradle.exe", "mvn.exe", "maven.exe",
        "vscode.exe", "code.exe", "eclipse.exe", "netbeans.exe"
    ]

    if process_name.lower() in excluded_processes:
        return True

    # Exclude gradle daemon and maven daemon processes
    if "gradle" in cmdline.lower() and "daemon" in cmdline.lower():
        return True

    if "maven" in cmdline.lower() and "daemon" in cmdline.lower():
        return True

    # Exclude Windows system services
    system_keywords = [
        "svchost.exe", "services.exe", "lsass.exe", "csrss.exe",
        "wininit.exe", "winlogon.exe", "spoolsv.exe", "rundll32.exe"
    ]

    if process_name.lower() in system_keywords:
        return True

    # Exclude processes that are clearly not user applications
    if any(keyword in cmdline.lower() for keyword in [
        "system32", "syswow64", "windows\\system", "windowsapps"
    ]):
        # But allow if it's a Java process with -jar (user application)
        if not ("-jar" in cmdline.lower() or "application" in cmdline.lower()):
            return True

    return False
