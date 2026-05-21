"""
时间工具模块
提供时间相关的工具函数
"""
from datetime import datetime


def format_timestamp(timestamp: float) -> str:
    """
    格式化时间戳

    Args:
        timestamp: Unix 时间戳

    Returns:
        格式化后的时间字符串 (YYYY-MM-DD HH:MM:SS)
    """
    try:
        dt = datetime.fromtimestamp(timestamp)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except (ValueError, OSError):
        return "Unknown"
