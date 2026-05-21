"""
UI 应用模块
使用 customtkinter 构建现代化的桌面应用界面
"""
import customtkinter as ctk
import threading
from typing import Callable
from service.port_service import PortService


class PortKillerApp(ctk.CTk):
    """Port Killer 应用主窗口"""

    def __init__(self):
        super().__init__()

        self.port_service = PortService()
        self.is_processing = False

        self._setup_window()
        self._create_widgets()
        self._setup_layout()

    def _setup_window(self):
        """配置窗口基本属性"""
        self.title("Port Killer Tool")
        self.geometry("900x700")
        self.minsize(800, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

    def _create_widgets(self):
        """创建所有 UI 组件"""
        # 标题
        title_label = ctk.CTkLabel(
            self,
            text="Port Killer Tool",
            font=("Helvetica", 28, "bold"),
            text_color="#FFFFFF"
        )
        title_label.pack(pady=15, padx=20)

        # 输入框架
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(pady=10, padx=20, fill="x")

        port_label = ctk.CTkLabel(
            input_frame,
            text="端口号:",
            font=("Helvetica", 16),
            text_color="#E0E0E0"
        )
        port_label.pack(side="left", padx=5)

        self.port_input = ctk.CTkEntry(
            input_frame,
            placeholder_text="输入端口号 (如: 9001 或 9001,9002,9003)",
            font=("Helvetica", 16),
            height=40
        )
        self.port_input.pack(side="left", fill="x", expand=True, padx=5)

        # 按钮框架
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=10, padx=20, fill="x")

        self.kill_btn = ctk.CTkButton(
            button_frame,
            text="Kill Port",
            command=self._on_kill_clicked,
            font=("Helvetica", 16),
            height=40,
            fg_color="#FF6B6B",
            hover_color="#FF5252",
            text_color="#FFFFFF"
        )
        self.kill_btn.pack(side="left", padx=5)

        self.refresh_btn = ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self._on_refresh_clicked,
            font=("Helvetica", 16),
            height=40,
            text_color="#FFFFFF"
        )
        self.refresh_btn.pack(side="left", padx=5)

        self.clear_btn = ctk.CTkButton(
            button_frame,
            text="Clear Log",
            command=self._on_clear_clicked,
            font=("Helvetica", 16),
            height=40,
            fg_color="#4ECDC4",
            hover_color="#45B7AA",
            text_color="#FFFFFF"
        )
        self.clear_btn.pack(side="left", padx=5)

        # 日志区域
        log_label = ctk.CTkLabel(
            self,
            text="执行日志:",
            font=("Helvetica", 16, "bold"),
            text_color="#E0E0E0"
        )
        log_label.pack(pady=(15, 5), padx=20, anchor="w")

        self.log_text = ctk.CTkTextbox(
            self,
            font=("Courier New", 16),
            text_color="#E0E0E0",
            fg_color="#1E1E1E"
        )
        self.log_text.pack(pady=10, padx=20, fill="both", expand=True)

    def _setup_layout(self):
        """配置布局权重"""
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=1)

    def _log(self, message: str):
        """
        添加日志消息

        Args:
            message: 日志消息
        """
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")

    def _on_kill_clicked(self):
        """Kill Port 按钮点击事件"""
        if self.is_processing:
            self._log("[WARN] 正在处理中，请稍候...")
            return

        port_input = self.port_input.get().strip()
        if not port_input:
            self._log("[ERROR] 请输入端口号")
            return

        self.is_processing = True
        self.kill_btn.configure(state="disabled")

        thread = threading.Thread(
            target=self._kill_ports_worker,
            args=(port_input,),
            daemon=True
        )
        thread.start()

    def _kill_ports_worker(self, port_input: str):
        """
        后台线程：处理杀死端口

        Args:
            port_input: 端口输入字符串
        """
        try:
            ports = self.port_service.parse_ports(port_input)

            if not ports:
                self._log("[ERROR] 无效的端口号")
                return

            for port in ports:
                self._log(f"\n[INFO] 处理端口: {port}")
                self._log(f"[INFO] 执行命令: netstat -ano | findstr :{port}")

                is_occupied, output, pid = self.port_service.query_port(port)

                if is_occupied and pid:
                    self._log(f"[OUTPUT]\n{output}")

                    process_name = self.port_service.get_process_name(pid)
                    self._log(f"[INFO] 发现 PID: {pid} ({process_name})")
                    self._log(f"[INFO] 执行: taskkill /PID {pid} /F")

                    success, message = self.port_service.kill_process(pid)

                    if success:
                        self._log(f"[SUCCESS]\n{message}")
                    else:
                        self._log(f"[ERROR]\n{message}")
                else:
                    self._log(f"[INFO] 端口 {port} 未被占用")
                    if output:
                        self._log(f"[OUTPUT]\n{output}")

        except Exception as e:
            self._log(f"[ERROR] 异常: {str(e)}")
        finally:
            self.is_processing = False
            self.kill_btn.configure(state="normal")

    def _on_refresh_clicked(self):
        """Refresh 按钮点击事件"""
        if self.is_processing:
            self._log("[WARN] 正在处理中，请稍候...")
            return

        port_input = self.port_input.get().strip()
        if not port_input:
            self._log("[ERROR] 请输入端口号")
            return

        self.is_processing = True
        self.refresh_btn.configure(state="disabled")

        thread = threading.Thread(
            target=self._refresh_ports_worker,
            args=(port_input,),
            daemon=True
        )
        thread.start()

    def _refresh_ports_worker(self, port_input: str):
        """
        后台线程：刷新端口状态

        Args:
            port_input: 端口输入字符串
        """
        try:
            ports = self.port_service.parse_ports(port_input)

            if not ports:
                self._log("[ERROR] 无效的端口号")
                return

            self._log("\n[INFO] ========== 端口状态刷新 ==========")

            for port in ports:
                self._log(f"\n[INFO] 查询端口: {port}")
                self._log(f"[INFO] 执行命令: netstat -ano | findstr :{port}")

                is_occupied, output, pid = self.port_service.query_port(port)

                if is_occupied and pid:
                    process_name = self.port_service.get_process_name(pid)
                    self._log(f"[OUTPUT]\n{output}")
                    self._log(f"[STATUS] 端口 {port} 被占用 - PID: {pid} ({process_name})")
                else:
                    self._log(f"[STATUS] 端口 {port} 未被占用")

            self._log("\n[INFO] ========== 刷新完成 ==========")

        except Exception as e:
            self._log(f"[ERROR] 异常: {str(e)}")
        finally:
            self.is_processing = False
            self.refresh_btn.configure(state="normal")

    def _on_clear_clicked(self):
        """Clear Log 按钮点击事件"""
        self.log_text.delete("1.0", "end")
        self.port_service.reset_killed_pids()
        self._log("[INFO] 日志已清空，已杀死 PID 记录已重置")
