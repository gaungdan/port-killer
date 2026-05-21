"""
命令执行工具模块
负责执行系统命令并返回结果
"""
import subprocess
from typing import Tuple


class CommandExecutor:
    """系统命令执行器"""

    @staticmethod
    def execute(command: str) -> Tuple[int, str, str]:
        """
        执行系统命令

        Args:
            command: 要执行的命令字符串

        Returns:
            (返回码, 标准输出, 标准错误)
        """
        try:
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                encoding='gbk'
            )
            stdout, stderr = process.communicate()
            return process.returncode, stdout, stderr
        except Exception as e:
            return -1, "", str(e)

    @staticmethod
    def execute_netstat(port: int) -> Tuple[int, str, str]:
        """
        执行 netstat 命令查询端口占用

        Args:
            port: 端口号

        Returns:
            (返回码, 标准输出, 标准错误)
        """
        command = f"netstat -ano | findstr :{port}"
        return CommandExecutor.execute(command)

    @staticmethod
    def execute_taskkill(pid: int) -> Tuple[int, str, str]:
        """
        执行 taskkill 命令杀死进程

        Args:
            pid: 进程 ID

        Returns:
            (返回码, 标准输出, 标准错误)
        """
        command = f"taskkill /PID {pid} /F"
        return CommandExecutor.execute(command)
