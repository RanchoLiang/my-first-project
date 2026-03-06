from __future__ import annotations

import logging
from typing import Callable, Optional


class QtSignalLogHandler(logging.Handler):
    """Send formatted log records to UI callback."""

    def __init__(self, append_callback: Callable[[str], None]) -> None:
        super().__init__()
        self._append_callback = append_callback

    def emit(self, record: logging.LogRecord) -> None:
        msg = self.format(record)
        self._append_callback(msg)


def setup_logging(ui_callback: Optional[Callable[[str], None]] = None) -> logging.Logger:
    """Configure global logger used by app and modules."""
    logger = logging.getLogger("toolbox")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers when app restarts in development.
    if logger.handlers:
        for handler in list(logger.handlers):
            logger.removeHandler(handler)

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    if ui_callback is not None:
        qt_handler = QtSignalLogHandler(ui_callback)
        qt_handler.setFormatter(formatter)
        logger.addHandler(qt_handler)

    logger.propagate = False
    return logger
