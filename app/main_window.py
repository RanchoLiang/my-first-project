from __future__ import annotations

import logging

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QHBoxLayout,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPlainTextEdit,
    QSplitter,
    QStackedWidget,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from modules.base import ModuleSpec


class MainWindow(QMainWindow):
    """Main shell window for hosting multiple independent modules."""

    def __init__(self, modules: list[ModuleSpec]) -> None:
        super().__init__()
        self._logger = logging.getLogger("toolbox.app")
        self._modules = modules

        self.setWindowTitle("多功能工具箱")
        self.resize(1200, 760)

        self._nav_list = QListWidget()
        self._nav_list.setObjectName("moduleNav")
        self._nav_list.setMinimumWidth(220)

        self._stack = QStackedWidget()
        self._log_output = QPlainTextEdit()
        self._log_output.setReadOnly(True)
        self._log_output.setPlaceholderText("运行日志输出区域")
        self._log_output.setMaximumBlockCount(1000)

        self._build_toolbar()
        self._build_layout()
        self._load_modules()

        self._nav_list.currentRowChanged.connect(self._stack.setCurrentIndex)

    def _build_toolbar(self) -> None:
        toolbar = QToolBar("main_toolbar")
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        clear_log_action = QAction("清空日志", self)
        clear_log_action.triggered.connect(self._log_output.clear)
        toolbar.addAction(clear_log_action)

    def _build_layout(self) -> None:
        main_splitter = QSplitter(Qt.Orientation.Horizontal)

        nav_container = QWidget()
        nav_layout = QVBoxLayout()
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.addWidget(self._nav_list)
        nav_container.setLayout(nav_layout)

        right_container = QWidget()
        right_layout = QVBoxLayout()
        right_layout.setContentsMargins(0, 0, 0, 0)

        content_splitter = QSplitter(Qt.Orientation.Vertical)
        content_splitter.addWidget(self._stack)
        content_splitter.addWidget(self._log_output)
        content_splitter.setStretchFactor(0, 4)
        content_splitter.setStretchFactor(1, 1)

        right_layout.addWidget(content_splitter)
        right_container.setLayout(right_layout)

        main_splitter.addWidget(nav_container)
        main_splitter.addWidget(right_container)
        main_splitter.setStretchFactor(0, 0)
        main_splitter.setStretchFactor(1, 1)

        root = QWidget()
        root_layout = QHBoxLayout()
        root_layout.setContentsMargins(8, 8, 8, 8)
        root_layout.addWidget(main_splitter)
        root.setLayout(root_layout)

        self.setCentralWidget(root)

    def _load_modules(self) -> None:
        for spec in self._modules:
            page = spec.create_page()
            self._stack.addWidget(page)
            item = QListWidgetItem(f"{spec.icon}  {spec.name}")
            item.setData(Qt.ItemDataRole.UserRole, spec.module_id)
            self._nav_list.addItem(item)
            self._logger.info("模块已注册: %s (%s)", spec.name, spec.module_id)

        if self._modules:
            self._nav_list.setCurrentRow(0)

    def append_log(self, text: str) -> None:
        self._log_output.appendPlainText(text)
