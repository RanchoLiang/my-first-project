from __future__ import annotations

from datetime import datetime


class DemoService:
    """Business logic for the demo page."""

    def build_status_message(self) -> str:
        return f"Demo 模块运行正常，当前时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
