from __future__ import annotations

import logging
import sys
import traceback
from types import TracebackType
from typing import Type


def install_global_exception_handler(logger: logging.Logger) -> None:
    """Catch uncaught exceptions and write to unified log output."""

    def _handle_exception(
        exc_type: Type[BaseException],
        exc_value: BaseException,
        exc_traceback: TracebackType | None,
    ) -> None:
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_traceback)
            return

        traceback_text = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
        logger.error("Uncaught exception:\n%s", traceback_text)

    sys.excepthook = _handle_exception
