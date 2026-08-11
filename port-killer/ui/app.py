"""
UI 应用模块
使用 customtkinter 构建现代化的桌面应用界面
"""
import customtkinter as ctk
import threading
from typing import Optional
from service.port_service import PortService
from service.process_service import ProcessService
from service.logger_service import LoggerService
from ui.table_view import TableView
from ui.log_panel import LogPanel
from model.port_info import PortInfo


class PortKillerApp(ctk.CTk):
    """Port Killer 应用主窗口"""

    WINDOW_WIDTH_RATIO = 0.5
    WINDOW_HEIGHT_RATIO = 0.7
    MIN_WINDOW_WIDTH_RATIO = 0.45
    MIN_WINDOW_HEIGHT_RATIO = 0.45

    def __init__(self):
        super().__init__()

        self.port_service = PortService()
        self.process_service = ProcessService()
        self.logger = LoggerService()
        self.is_processing = False
        self.auto_refresh_enabled = False
        self.auto_refresh_thread: Optional[threading.Thread] = None

        self._setup_window()
        self._create_widgets()
        self._setup_layout()

    def _setup_window(self):
        """配置窗口基本属性"""
        self.title("Port Killer Tool - 开发服务助手")
        self._set_responsive_window_size()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

    def _set_responsive_window_size(self):
        """按屏幕比例设置默认窗口尺寸并居中显示"""
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        width = int(screen_width * self.WINDOW_WIDTH_RATIO)
        height = int(screen_height * self.WINDOW_HEIGHT_RATIO)
        min_width = int(screen_width * self.MIN_WINDOW_WIDTH_RATIO)
        min_height = int(screen_height * self.MIN_WINDOW_HEIGHT_RATIO)

        x = max((screen_width - width) // 2, 0)
        y = max((screen_height - height) // 2, 0)

        self.geometry(f"{width}x{height}+{x}+{y}")
        self.minsize(min_width, min_height)

    def _create_widgets(self):
        """创建所有 UI 组件"""
        # 标题
        title_label = ctk.CTkLabel(
            self,
            text="Port Killer Tool - 开发服务助手",
            font=("Helvetica", 28, "bold"),
            text_color="#FFFFFF",
        )
        title_label.pack(pady=15, padx=20)

        # 输入框架
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(pady=10, padx=20, fill="x")

        port_label = ctk.CTkLabel(
            input_frame,
            text="端口号:",
            font=("Helvetica", 16),
            text_color="#E0E0E0",
        )
        port_label.pack(side="left", padx=5)

        self.port_input = ctk.CTkEntry(
            input_frame,
            placeholder_text="输入端口号 (如: 9001 或 9001,9002,9003)",
            font=("Helvetica", 16),
            height=40,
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
            text_color="#FFFFFF",
        )
        self.kill_btn.pack(side="left", padx=5)

        self.refresh_btn = ctk.CTkButton(
            button_frame,
            text="Refresh",
            command=self._on_refresh_clicked,
            font=("Helvetica", 16),
            height=40,
            text_color="#FFFFFF",
        )
        self.refresh_btn.pack(side="left", padx=5)

        self.scan_java_btn = ctk.CTkButton(
            button_frame,
            text="Scan Services",
            command=self._on_scan_java_clicked,
            font=("Helvetica", 16),
            height=40,
            fg_color="#4ECDC4",
            hover_color="#45B7AA",
            text_color="#FFFFFF",
        )
        self.scan_java_btn.pack(side="left", padx=5)

        self.kill_all_java_btn = ctk.CTkButton(
            button_frame,
            text="Kill All Services",
            command=self._on_kill_all_java_clicked,
            font=("Helvetica", 16),
            height=40,
            fg_color="#FF8C42",
            hover_color="#FF7A2A",
            text_color="#FFFFFF",
        )
        self.kill_all_java_btn.pack(side="left", padx=5)

        self.auto_refresh_switch = ctk.CTkSwitch(
            button_frame,
            text="Auto Refresh",
            command=self._on_auto_refresh_toggled,
            font=("Helvetica", 14),
        )
        self.auto_refresh_switch.pack(side="left", padx=15)

        self.clear_btn = ctk.CTkButton(
            button_frame,
            text="Clear",
            command=self._on_clear_clicked,
            font=("Helvetica", 16),
            height=40,
            fg_color="#666666",
            hover_color="#555555",
            text_color="#FFFFFF",
        )
        self.clear_btn.pack(side="left", padx=5)

        # 主内容框架
        content_frame = ctk.CTkFrame(self)
        content_frame.pack(pady=10, padx=20, fill="both", expand=True)

        # 表格视图
        self.table_view = TableView(
            content_frame,
            on_double_click=self._on_table_double_click,
            on_kill_click=self._on_table_kill_click,
        )
        self.table_view.pack(fill="both", expand=True, pady=(0, 10))

        # 日志面板
        self.log_panel = LogPanel(content_frame)
        self.log_panel.pack(fill="both", expand=True)

        # 设置日志回调
        self.logger.set_callback(
            lambda message: self.after(0, lambda: self.log_panel.log(message))
        )

    def _setup_layout(self):
        """配置布局权重"""
        pass

    def _configure_on_main(self, widget, **kwargs):
        """在主线程更新 Tk 控件状态"""
        self.after(0, lambda: widget.configure(**kwargs))

    def _on_kill_clicked(self):
        """Kill Port 按钮点击事件"""
        if self.is_processing:
            self.logger.warning("正在处理中，请稍候...")
            return

        port_input = self.port_input.get().strip()
        if not port_input:
            self.logger.error("请输入端口号")
            return

        self.is_processing = True
        self.kill_btn.configure(state="disabled")

        thread = threading.Thread(
            target=self._kill_ports_worker,
            args=(port_input,),
            daemon=True,
        )
        thread.start()

    def _kill_ports_worker(self, port_input: str):
        """后台线程：处理杀死端口"""
        try:
            ports, invalid_tokens = self.port_service.parse_port_input(port_input)

            if not ports:
                self.logger.error("无效的端口号")
                return

            if invalid_tokens:
                self.logger.warning(f"已跳过无效端口: {', '.join(invalid_tokens)}")

            for port in ports:
                self.logger.info(f"处理端口: {port}")

                port_info = self.port_service.query_port(port)

                if port_info.occupied and port_info.pid:
                    self.logger.info(f"发现 PID: {port_info.pid} ({port_info.process_name})")
                    self.logger.info(f"Jar: {port_info.jar_name}")

                    success, message = self.port_service.kill_process(port_info.pid)

                    if success:
                        self.logger.success(message)
                    else:
                        self.logger.error(message)
                else:
                    self.logger.info(f"端口 {port} 未被占用")

            self._refresh_table()

        except Exception as e:
            self.logger.error(f"异常: {str(e)}")
        finally:
            self.is_processing = False
            self._configure_on_main(self.kill_btn, state="normal")

    def _on_refresh_clicked(self):
        """Refresh 按钮点击事件"""
        if self.is_processing:
            self.logger.warning("正在处理中，请稍候...")
            return

        port_input = self.port_input.get().strip()
        if not port_input:
            self.logger.error("请输入端口号")
            return

        self.is_processing = True
        self.refresh_btn.configure(state="disabled")

        thread = threading.Thread(
            target=self._refresh_ports_worker,
            args=(port_input,),
            daemon=True,
        )
        thread.start()

    def _refresh_ports_worker(self, port_input: str):
        """后台线程：刷新端口状态"""
        try:
            ports, invalid_tokens = self.port_service.parse_port_input(port_input)

            if not ports:
                self.logger.error("无效的端口号")
                return

            if invalid_tokens:
                self.logger.warning(f"已跳过无效端口: {', '.join(invalid_tokens)}")

            self.logger.info("========== 端口状态刷新 ==========")

            port_infos = []
            for port in ports:
                self.logger.info(f"查询端口: {port}")
                port_info = self.port_service.query_port(port)
                port_infos.append(port_info)

                if port_info.occupied:
                    self.logger.info(
                        f"端口 {port} 被占用 - PID: {port_info.pid} ({port_info.process_name})"
                    )
                else:
                    self.logger.info(f"端口 {port} 未被占用")

            self.after(0, lambda: self.table_view.update_data(port_infos))
            self.logger.info("========== 刷新完成 ==========")

        except Exception as e:
            self.logger.error(f"异常: {str(e)}")
        finally:
            self.is_processing = False
            self._configure_on_main(self.refresh_btn, state="normal")

    def _on_scan_java_clicked(self):
        """Scan Java 按钮点击事件"""
        if self.is_processing:
            self.logger.warning("正在处理中，请稍候...")
            return

        self.is_processing = True
        self.scan_java_btn.configure(state="disabled")

        thread = threading.Thread(
            target=self._scan_java_worker,
            daemon=True,
        )
        thread.start()

    def _scan_java_worker(self):
        """后台线程：扫描开发服务"""
        try:
            self.logger.info("========== 扫描开发服务 ==========")
            services = self.process_service.scan_java_services()

            if not services:
                self.logger.info("未发现开发服务")
                return

            self.logger.info(f"发现 {len(services)} 个开发服务:")

            for service in services:
                jar_display = service.jar_name if service.jar_name else service.process_name
                self.logger.info(
                    f"Port: {service.port:5d} | PID: {service.pid:6d} | {jar_display}"
                )

            self.after(0, lambda: self.table_view.update_data(services))
            self.logger.info("========== 扫描完成 ==========")

        except Exception as e:
            self.logger.error(f"异常: {str(e)}")
        finally:
            self.is_processing = False
            self._configure_on_main(self.scan_java_btn, state="normal")

    def _on_kill_all_java_clicked(self):
        """Kill All Services 按钮点击事件"""
        if self.is_processing:
            self.logger.warning("正在处理中，请稍候...")
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("确认杀死所有服务")
        dialog.geometry("400x200")
        dialog.resizable(False, False)

        # 居中显示
        dialog.transient(self)
        dialog.grab_set()
        self.update_idletasks()
        x = self.winfo_x() + (self.winfo_width() - 400) // 2
        y = self.winfo_y() + (self.winfo_height() - 200) // 2
        dialog.geometry(f"+{x}+{y}")

        # 提示文本
        label = ctk.CTkLabel(
            dialog,
            text="确认要杀死所有开发服务吗？\n\n此操作将终止所有正在运行的 Java 和开发服务进程。",
            font=("Helvetica", 14),
            text_color="#E0E0E0",
        )
        label.pack(pady=20, padx=20)

        # 按钮框架
        button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        button_frame.pack(pady=20)

        def on_confirm():
            dialog.destroy()
            self.is_processing = True
            self.kill_all_java_btn.configure(state="disabled")

            thread = threading.Thread(
                target=self._kill_all_java_worker,
                daemon=True,
            )
            thread.start()

        def on_cancel():
            dialog.destroy()
            self.logger.info("已取消杀死所有服务")

        confirm_btn = ctk.CTkButton(
            button_frame,
            text="确认",
            command=on_confirm,
            font=("Helvetica", 14),
            width=100,
            height=40,
            fg_color="#FF6B6B",
            hover_color="#FF5252",
        )
        confirm_btn.pack(side="left", padx=10)

        cancel_btn = ctk.CTkButton(
            button_frame,
            text="取消",
            command=on_cancel,
            font=("Helvetica", 14),
            width=100,
            height=40,
            fg_color="#666666",
            hover_color="#555555",
        )
        cancel_btn.pack(side="left", padx=10)

    def _kill_all_java_worker(self):
        """后台线程：杀死所有开发服务"""
        try:
            self.logger.info("========== 杀死所有开发服务 ==========")
            success_count, fail_count = self.process_service.kill_all_java_services()

            self.logger.success(f"成功杀死 {success_count} 个进程")
            if fail_count > 0:
                self.logger.warning(f"失败 {fail_count} 个进程")

            self.logger.info("========== 完成 ==========")
            self._refresh_table()

        except Exception as e:
            self.logger.error(f"异常: {str(e)}")
        finally:
            self.is_processing = False
            self._configure_on_main(self.kill_all_java_btn, state="normal")

    def _on_auto_refresh_toggled(self):
        """自动刷新开关"""
        if self.auto_refresh_switch.get():
            self.auto_refresh_enabled = True
            self.logger.info("自动刷新已启用（每 5 秒）")
            self._start_auto_refresh()
        else:
            self.auto_refresh_enabled = False
            self.logger.info("自动刷新已禁用")

    def _start_auto_refresh(self):
        """启动自动刷新线程"""
        def auto_refresh_worker():
            import time

            while self.auto_refresh_enabled:
                try:
                    services = self.process_service.scan_java_services()
                    self.after(0, lambda s=services: self.table_view.update_data(s))
                    time.sleep(5)
                except Exception:
                    pass

        if self.auto_refresh_thread is None or not self.auto_refresh_thread.is_alive():
            self.auto_refresh_thread = threading.Thread(
                target=auto_refresh_worker,
                daemon=True,
            )
            self.auto_refresh_thread.start()

    def _on_table_double_click(self, port_info: PortInfo):
        """表格双击事件"""
        if port_info.pid:
            self.logger.info(f"双击杀死 PID: {port_info.pid}")
            self._on_table_kill_click(port_info)

    def _on_table_kill_click(self, port_info: PortInfo):
        """表格 Kill 按钮点击事件"""
        if not port_info.pid:
            self.logger.warning("无法杀死：进程 PID 为空")
            return

        if self.is_processing:
            self.logger.warning("正在处理中，请稍候...")
            return

        self.is_processing = True

        thread = threading.Thread(
            target=self._kill_single_process_worker,
            args=(port_info,),
            daemon=True,
        )
        thread.start()

    def _kill_single_process_worker(self, port_info: PortInfo):
        """后台线程：杀死单个进程"""
        try:
            self.logger.info(f"杀死进程 - Port: {port_info.port}, PID: {port_info.pid}")
            success, message = self.port_service.kill_process(port_info.pid)

            if success:
                self.logger.success(message)
            else:
                self.logger.error(message)

            self._refresh_table()

        except Exception as e:
            self.logger.error(f"异常: {str(e)}")
        finally:
            self.is_processing = False

    def _refresh_table(self):
        """刷新表格数据"""
        services = self.process_service.scan_java_services()
        self.after(0, lambda: self.table_view.update_data(services))

    def _on_clear_clicked(self):
        """Clear 按钮点击事件"""
        self.log_panel.clear()
        self.table_view.clear()
        self.port_service.reset_killed_pids()
        self.logger.info("已清空日志和表格")
