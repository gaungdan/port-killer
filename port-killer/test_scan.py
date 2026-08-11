"""
测试脚本：验证 scan_java_services 是否能正确扫描所有 Java 端口
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from service.process_service import ProcessService

print("=" * 60)
print("扫描所有 Java 服务...")
print("=" * 60)

services = ProcessService.scan_java_services()

if not services:
    print("未发现任何 Java 服务")
else:
    print(f"\n发现 {len(services)} 个 Java 服务:\n")
    print(f"{'Port':<8} {'PID':<10} {'Process':<15} {'Jar':<30} {'SpringBoot':<12}")
    print("-" * 80)

    for service in services:
        jar = service.jar_name if service.jar_name else "-"
        sb = "Yes" if service.is_spring_boot else "No"
        print(f"{service.port:<8} {service.pid:<10} {service.process_name:<15} {jar:<30} {sb:<12}")

print("\n" + "=" * 60)
