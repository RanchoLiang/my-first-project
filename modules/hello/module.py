from __future__ import annotations

from modules.base import ModuleSpec

from .ui import HelloPage


def get_module_spec() -> ModuleSpec:
    return ModuleSpec(
        module_id="hello",
        name="首页",
        icon="🏠",
        order=0,
        create_page=HelloPage,
    )
