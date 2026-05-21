"""
端口服务模块
负责端口查询、PID 提取和进程杀死逻辑
"""
from typing import List, Set, Optional
from model.port_info import PortInfo
from service.process_service import ProcessService
from utils.cmd_utils import CommandExecutor


class PortService:
    """端口管理服务"""

    def __init__(self):
        self.killed_pids: Set[int] = set()

    def parse_ports(self, port_input: str) -> List[int]:
        """解析端口输入字符串"""
        ports = []
        try:
            for port_str in port_input.split(','):
                port = int(port_str.strip())
                if 0 < port < 65536:
                    ports.append(port)
        except ValueError:
            pass
        return ports

    def query_port(self, port: int) -> PortInfo:
        """查询端口占用情况，返回 PortInfo 对象"""
        returncode, stdout, stderr = CommandExecutor.execute_netstat(port)

        port_info = PortInfo(port=port)

        if returncode != 0 or not stdout.strip():
            port_info.occupied = False
            port_info.status = "UNOCCUPIED"
            return port_info

        pid = self._extract_pid(stdout)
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

    def _extract_pid(self, netstat_output: str) -> Optional[int]:
        """从 netstat 输出中提取 PID，只处理 LISTENING 状态"""
        lines = netstat_output.strip().split('\n')
        for line in lines:
            if "LISTENING" not in line:
                continue

            parts = line.split()
            if len(parts) >= 5:
                try:
                    pid = int(parts[-1])
                    return pid
                except ValueError:
                    continue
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
