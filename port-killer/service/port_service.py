"""
端口服务模块
负责端口查询、PID 提取和进程杀死逻辑
"""
import re
from typing import List, Set, Tuple
from utils.cmd_utils import CommandExecutor


class PortService:
    """端口管理服务"""

    def __init__(self):
        self.killed_pids: Set[int] = set()

    def parse_ports(self, port_input: str) -> List[int]:
        """
        解析端口输入字符串

        Args:
            port_input: 端口输入，可以是 "9001" 或 "9001,9002,9003"

        Returns:
            端口号列表
        """
        ports = []
        try:
            for port_str in port_input.split(','):
                port = int(port_str.strip())
                if 0 < port < 65536:
                    ports.append(port)
        except ValueError:
            pass
        return ports

    def query_port(self, port: int) -> Tuple[bool, str, int | None]:
        """
        查询端口占用情况

        Args:
            port: 端口号

        Returns:
            (是否占用, 输出信息, PID)
        """
        returncode, stdout, stderr = CommandExecutor.execute_netstat(port)

        if returncode != 0 or not stdout.strip():
            return False, stdout if stdout else stderr, None

        pid = self._extract_pid(stdout)
        return True, stdout, pid

    def _extract_pid(self, netstat_output: str) -> int | None:
        """
        从 netstat 输出中提取 PID

        Args:
            netstat_output: netstat 命令输出

        Returns:
            PID 或 None
        """
        lines = netstat_output.strip().split('\n')
        for line in lines:
            parts = line.split()
            if len(parts) >= 5:
                try:
                    pid = int(parts[-1])
                    return pid
                except ValueError:
                    continue
        return None

    def get_process_name(self, pid: int) -> str:
        """
        获取进程名称

        Args:
            pid: 进程 ID

        Returns:
            进程名称
        """
        try:
            import psutil
            process = psutil.Process(pid)
            return process.name()
        except:
            return "Unknown"

    def kill_process(self, pid: int) -> Tuple[bool, str]:
        """
        杀死进程

        Args:
            pid: 进程 ID

        Returns:
            (是否成功, 消息)
        """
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
