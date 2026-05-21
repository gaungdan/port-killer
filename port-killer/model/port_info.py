"""
端口信息数据模型
使用 dataclass 定义端口和进程的完整信息
"""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class PortInfo:
    """端口信息数据类"""

    port: int
    pid: Optional[int] = None
    occupied: bool = False
    process_name: str = ""
    jar_name: str = ""
    status: str = "UNKNOWN"
    cmdline: str = ""
    create_time: str = ""
    is_java: bool = False
    is_spring_boot: bool = False

    def __str__(self) -> str:
        """字符串表示"""
        return (
            f"PortInfo(port={self.port}, pid={self.pid}, "
            f"process={self.process_name}, jar={self.jar_name}, "
            f"status={self.status})"
        )

    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "port": self.port,
            "pid": self.pid,
            "occupied": self.occupied,
            "process_name": self.process_name,
            "jar_name": self.jar_name,
            "status": self.status,
            "cmdline": self.cmdline,
            "create_time": self.create_time,
            "is_java": self.is_java,
            "is_spring_boot": self.is_spring_boot,
        }
