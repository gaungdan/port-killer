"""
表格视图组件
显示端口和进程信息的表格
"""
import customtkinter as ctk
from typing import List, Callable, Optional
from model.port_info import PortInfo


class TableView(ctk.CTkFrame):
    """端口信息表格视图"""

    def __init__(self, master, on_double_click: Optional[Callable[[PortInfo], None]] = None,
                 on_kill_click: Optional[Callable[[PortInfo], None]] = None):
        super().__init__(master)
        self.on_double_click = on_double_click
        self.on_kill_click = on_kill_click
        self.data: List[PortInfo] = []
        self._create_widgets()

    def _create_widgets(self):
        """创建表格组件"""
        # 表头框架
        header_frame = ctk.CTkFrame(self, fg_color="#2B2B2B")
        header_frame.pack(fill="x", padx=0, pady=0)

        headers = ["Port", "PID", "Process", "Jar", "Status", "Java", "SpringBoot", "Action"]
        widths = [80, 80, 120, 150, 100, 60, 80, 80]

        for header, width in zip(headers, widths):
            label = ctk.CTkLabel(
                header_frame,
                text=header,
                font=("Helvetica", 14, "bold"),
                text_color="#FFFFFF",
                width=width,
            )
            label.pack(side="left", padx=5, pady=8)

        # 分隔线
        separator = ctk.CTkFrame(self, fg_color="#404040", height=1)
        separator.pack(fill="x", padx=0, pady=0)

        # 数据框架（可滚动）
        self.data_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#1E1E1E",
            label_text="",
        )
        self.data_frame.pack(fill="both", expand=True, padx=0, pady=0)

    def update_data(self, data: List[PortInfo]):
        """更新表格数据"""
        self.data = data

        # 清空旧数据
        for widget in self.data_frame.winfo_children():
            widget.destroy()

        # 添加新数据
        for port_info in data:
            self._add_row(port_info)

    def _add_row(self, port_info: PortInfo):
        """添加一行数据"""
        row_frame = ctk.CTkFrame(self.data_frame, fg_color="#252525")
        row_frame.pack(fill="x", padx=5, pady=3)

        # 绑定双击事件
        row_frame.bind(
            "<Double-Button-1>",
            lambda e: self.on_double_click(port_info) if self.on_double_click else None,
        )

        data = [
            str(port_info.port),
            str(port_info.pid) if port_info.pid else "-",
            port_info.process_name,
            port_info.jar_name or "-",
            port_info.status,
            "Yes" if port_info.is_java else "No",
            "Yes" if port_info.is_spring_boot else "No",
        ]

        widths = [80, 80, 120, None, 100, 60, 80]

        for i, (text, width) in enumerate(zip(data, widths)):
            label = ctk.CTkLabel(
                row_frame,
                text=text,
                font=("Courier New", 13),
                text_color="#E0E0E0",
                width=width,
                anchor="w",
            )
            if width is None:
                label.pack(side="left", padx=5, pady=5, fill="x", expand=True)
            else:
                label.pack(side="left", padx=5, pady=5)

        kill_btn = ctk.CTkButton(
            row_frame,
            text="Kill",
            command=lambda: self.on_kill_click(port_info) if self.on_kill_click else None,
            font=("Helvetica", 12),
            width=60,
            height=28,
            fg_color="#FF6B6B",
            hover_color="#FF5252",
            text_color="#FFFFFF",
        )
        kill_btn.pack(side="left", padx=5, pady=5)

        if not port_info.pid:
            kill_btn.configure(state="disabled", fg_color="#666666")

    def clear(self):
        """清空表格"""
        self.data.clear()
        for widget in self.data_frame.winfo_children():
            widget.destroy()
