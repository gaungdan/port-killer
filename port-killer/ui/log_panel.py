"""
日志面板组件
显示实时日志输出
"""
import customtkinter as ctk


class LogPanel(ctk.CTkFrame):
    """日志输出面板"""

    def __init__(self, master):
        super().__init__(master)
        self._create_widgets()

    def _create_widgets(self):
        """创建日志面板组件"""
        # 标题
        title_label = ctk.CTkLabel(
            self,
            text="执行日志:",
            font=("Helvetica", 16, "bold"),
            text_color="#E0E0E0",
        )
        title_label.pack(pady=(10, 5), padx=20, anchor="w")

        # 日志文本框
        self.log_text = ctk.CTkTextbox(
            self,
            font=("Courier New", 14),
            text_color="#E0E0E0",
            fg_color="#1E1E1E",
        )
        self.log_text.pack(pady=10, padx=20, fill="both", expand=True)

    def log(self, message: str):
        """添加日志消息"""
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")

    def clear(self):
        """清空日志"""
        self.log_text.delete("1.0", "end")
