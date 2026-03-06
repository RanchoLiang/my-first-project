from __future__ import annotations

from modules.base import ModuleSpec

from .ui import DemoPage


def get_module_spec() -> ModuleSpec:
    return ModuleSpec(
        module_id="demo",
        name="Demo",
        icon="🧪",
        order=10,
        create_page=DemoPage,
    )
