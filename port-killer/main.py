"""
Port Killer Tool - 主入口
用于 Java/SpringBoot 开发过程中快速释放端口的小工具
"""
from ui.app import PortKillerApp


def main():
    """应用主函数"""
    app = PortKillerApp()
    app.mainloop()


if __name__ == "__main__":
    main()
