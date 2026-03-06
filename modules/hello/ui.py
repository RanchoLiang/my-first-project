from __future__ import annotations

import logging

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from .core import HelloService


class HelloPage(QWidget):
    """Simple welcome page."""

    def __init__(self) -> None:
        super().__init__()
        self._logger = logging.getLogger("toolbox.module.hello")
        self._service = HelloService()

        layout = QVBoxLayout()
        layout.addWidget(QLabel("欢迎页面"))
        layout.addWidget(QLabel(self._service.welcome_message()))
        layout.addStretch()
        self.setLayout(layout)

        self._logger.info("Hello 模块已加载")
