"""
日志服务模块
提供统一的日志输出接口
"""
from enum import Enum
from typing import Callable, Optional
from datetime import datetime


class LogLevel(Enum):
    """日志级别"""
    INFO = "INFO"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    WARNING = "WARNING"


class LoggerService:
    """日志服务"""

    def __init__(self, callback: Optional[Callable[[str], None]] = None):
        """
        初始化日志服务

        Args:
            callback: 日志输出回调函数
        """
        self.callback = callback
        self.logs: list[str] = []

    def set_callback(self, callback: Callable[[str], None]):
        """设置日志回调"""
        self.callback = callback

    def _format_log(self, level: LogLevel, message: str) -> str:
        """格式化日志"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        return f"[{timestamp}] [{level.value}] {message}"

    def info(self, message: str):
        """输出 INFO 日志"""
        log = self._format_log(LogLevel.INFO, message)
        self.logs.append(log)
        if self.callback:
            self.callback(log)

    def success(self, message: str):
        """输出 SUCCESS 日志"""
        log = self._format_log(LogLevel.SUCCESS, message)
        self.logs.append(log)
        if self.callback:
            self.callback(log)

    def error(self, message: str):
        """输出 ERROR 日志"""
        log = self._format_log(LogLevel.ERROR, message)
        self.logs.append(log)
        if self.callback:
            self.callback(log)

    def warning(self, message: str):
        """输出 WARNING 日志"""
        log = self._format_log(LogLevel.WARNING, message)
        self.logs.append(log)
        if self.callback:
            self.callback(log)

    def clear(self):
        """清空日志"""
        self.logs.clear()

    def get_logs(self) -> list[str]:
        """获取所有日志"""
        return self.logs.copy()
