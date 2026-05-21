"""
进程服务模块
负责进程相关的高级操作
"""
import psutil
from typing import List, Optional
from model.port_info import PortInfo
from utils.process_utils import (
    extract_jar_name,
    is_java_process,
    is_spring_boot_process,
    is_excluded_process,
)
from utils.time_utils import format_timestamp
from utils.cmd_utils import CommandExecutor


class ProcessService:
    """进程服务"""

    @staticmethod
    def get_process_cmdline(pid: int) -> str:
        """
        获取进程命令行

        Args:
            pid: 进程 ID

        Returns:
            命令行字符串
        """
        try:
            process = psutil.Process(pid)
            cmdline = process.cmdline()
            return " ".join(cmdline) if cmdline else ""
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return ""

    @staticmethod
    def get_process_create_time(pid: int) -> str:
        """
        获取进程启动时间

        Args:
            pid: 进程 ID

        Returns:
            格式化的启动时间
        """
        try:
            process = psutil.Process(pid)
            return format_timestamp(process.create_time())
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return "Unknown"

    @staticmethod
    def get_process_name(pid: int) -> str:
        """
        获取进程名称

        Args:
            pid: 进程 ID

        Returns:
            进程名称
        """
        try:
            process = psutil.Process(pid)
            return process.name()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return "Unknown"

    @staticmethod
    def is_java_process(pid: int) -> bool:
        """
        判断是否为 Java 进程

        Args:
            pid: 进程 ID

        Returns:
            是否为 Java 进程
        """
        try:
            process = psutil.Process(pid)
            process_name = process.name()
            cmdline = " ".join(process.cmdline()) if process.cmdline() else ""
            return is_java_process(process_name, cmdline)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return False

    @staticmethod
    def is_spring_boot_process(pid: int) -> bool:
        """
        判断是否为 Spring Boot 进程

        Args:
            pid: 进程 ID

        Returns:
            是否为 Spring Boot 进程
        """
        try:
            process = psutil.Process(pid)
            cmdline = " ".join(process.cmdline()) if process.cmdline() else ""
            return is_spring_boot_process(cmdline)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return False

    @staticmethod
    def scan_java_services() -> List[PortInfo]:
        """
        扫描所有 Java 服务

        Returns:
            Java 服务列表
        """
        services = []
        try:
            connections = psutil.net_connections()
            processed_pids = {}
            seen_pid_ports = set()

            for conn in connections:
                if conn.status != "LISTEN":
                    continue

                pid = conn.pid
                port = conn.laddr.port

                if pid is None:
                    continue

                # 跳过重复的 (PID, Port) 组合（忽略 IPv4/IPv6 差异）
                if (pid, port) in seen_pid_ports:
                    continue
                seen_pid_ports.add((pid, port))

                try:
                    if pid not in processed_pids:
                        process = psutil.Process(pid)
                        process_name = process.name()
                        cmdline = " ".join(process.cmdline()) if process.cmdline() else ""

                        if not is_java_process(process_name, cmdline):
                            processed_pids[pid] = None
                            continue

                        if is_excluded_process(process_name, cmdline):
                            processed_pids[pid] = None
                            continue

                        jar_name = extract_jar_name(cmdline)
                        is_sb = is_spring_boot_process(cmdline)
                        create_time = format_timestamp(process.create_time())

                        processed_pids[pid] = {
                            "process_name": process_name,
                            "jar_name": jar_name,
                            "is_spring_boot": is_sb,
                            "cmdline": cmdline,
                            "create_time": create_time,
                        }

                    if processed_pids[pid] is None:
                        continue

                    proc_info = processed_pids[pid]

                    port_info = PortInfo(
                        port=port,
                        pid=pid,
                        occupied=True,
                        process_name=proc_info["process_name"],
                        jar_name=proc_info["jar_name"],
                        status="LISTENING",
                        cmdline=proc_info["cmdline"],
                        create_time=proc_info["create_time"],
                        is_java=True,
                        is_spring_boot=proc_info["is_spring_boot"],
                    )
                    services.append(port_info)

                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    processed_pids[pid] = None
                    continue

        except Exception:
            pass

        return services

    @staticmethod
    def kill_all_java_services() -> tuple[int, int]:
        """
        杀死所有 Java 服务

        Returns:
            (成功数, 失败数)
        """
        services = ProcessService.scan_java_services()
        success_count = 0
        fail_count = 0

        for service in services:
            if service.pid:
                returncode, _, _ = CommandExecutor.execute_taskkill(service.pid)
                if returncode == 0:
                    success_count += 1
                else:
                    fail_count += 1

        return success_count, fail_count
