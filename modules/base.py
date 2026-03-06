from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from PySide6.QtWidgets import QWidget


@dataclass(frozen=True)
class ModuleSpec:
    """Metadata and page factory for a module."""

    module_id: str
    name: str
    icon: str
    order: int
    create_page: Callable[[], QWidget]
