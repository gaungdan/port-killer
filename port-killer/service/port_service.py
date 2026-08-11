"""
端口服务模块
负责端口查询、PID 提取和进程杀死逻辑
"""
from typing import List, Optional, Set, Tuple

import psutil

from model.port_info import PortInfo
from service.process_service import ProcessService
from utils.cmd_utils import CommandExecutor


class PortService:
    """端口管理服务"""

    def __init__(self):
        self.killed_pids: Set[int] = set()

    def parse_ports(self, port_input: str) -> List[int]:
        """解析端口输入字符串"""
        ports, _ = self.parse_port_input(port_input)
        return ports

    def parse_port_input(self, port_input: str) -> Tuple[List[int], List[str]]:
        """解析端口输入，返回合法端口和非法输入片段"""
        ports = []
        invalid_tokens = []
        seen_ports = set()

        for port_str in port_input.split(','):
            token = port_str.strip()
            if not token:
                continue

            try:
                port = int(token)
            except ValueError:
                invalid_tokens.append(token)
                continue

            if 0 < port < 65536:
                if port not in seen_ports:
                    ports.append(port)
                    seen_ports.add(port)
            else:
                invalid_tokens.append(token)

        return ports, invalid_tokens

    def query_port(self, port: int) -> PortInfo:
        """查询端口占用情况，返回 PortInfo 对象"""
        port_info = PortInfo(port=port)

        pid = self._find_listening_pid(port)

        if pid is None:
            port_info.occupied = False
            port_info.status = "UNOCCUPIED"
            return port_info

        port_info.pid = pid
        port_info.occupied = True
        port_info.status = "LISTENING"
        port_info.process_name = ProcessService.get_process_name(pid)
        port_info.cmdline = ProcessService.get_process_cmdline(pid)
        port_info.jar_name = self._extract_jar_name(port_info.cmdline)
        port_info.create_time = ProcessService.get_process_create_time(pid)
        port_info.is_java = ProcessService.is_java_process(pid)
        port_info.is_spring_boot = ProcessService.is_spring_boot_process(pid)

        return port_info

    def _find_listening_pid(self, port: int) -> Optional[int]:
        """查找精确监听指定本地端口的 PID"""
        try:
            connections = psutil.net_connections(kind="inet")
        except (psutil.AccessDenied, OSError):
            return None

        for conn in connections:
            if conn.status != psutil.CONN_LISTEN:
                continue

            if not conn.laddr or conn.laddr.port != port:
                continue

            if conn.pid is not None:
                return conn.pid

        return None

    def _extract_jar_name(self, cmdline: str) -> str:
        """从命令行中提取 JAR 文件名"""
        if not cmdline:
            return ""

        import re
        match = re.search(r'-jar\s+(?:.*[/\\])?([^\s]+\.jar)', cmdline, re.IGNORECASE)
        if match:
            return match.group(1)

        return ""

    def kill_process(self, pid: int) -> tuple[bool, str]:
        """杀死进程"""
        if pid in self.killed_pids:
            return False, f"PID {pid} 已处理过，跳过重复杀死"

        returncode, stdout, stderr = CommandExecutor.execute_taskkill(pid)

        if returncode == 0:
            self.killed_pids.add(pid)
            return True, f"成功: 已终止 PID 为 {pid} 的进程"
        else:
            error_msg = stderr if stderr else stdout
            return False, f"失败: {error_msg}"

    def reset_killed_pids(self):
        """重置已杀死的 PID 记录"""
        self.killed_pids.clear()
