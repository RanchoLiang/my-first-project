from __future__ import annotations

import logging

from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from .core import DemoService


class DemoPage(QWidget):
    """UI page for demo module."""

    def __init__(self) -> None:
        super().__init__()
        self._logger = logging.getLogger("toolbox.module.demo")
        self._service = DemoService()

        self._status_label = QLabel("点击按钮，触发 Demo 逻辑。")
        self._run_button = QPushButton("运行 Demo")
        self._run_button.clicked.connect(self._on_run_clicked)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Demo 模块"))
        layout.addWidget(self._status_label)
        layout.addWidget(self._run_button)
        layout.addStretch()
        self.setLayout(layout)

    def _on_run_clicked(self) -> None:
        message = self._service.build_status_message()
        self._status_label.setText(message)
        self._logger.info(message)
