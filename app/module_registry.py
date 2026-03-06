from __future__ import annotations

from typing import List

from modules.base import ModuleSpec
from modules.demo.module import get_module_spec as get_demo_module
from modules.hello.module import get_module_spec as get_hello_module


def load_modules() -> List[ModuleSpec]:
    """Static module registry.

    Add new module spec here when introducing new module packages.
    """
    modules = [
        get_hello_module(),
        get_demo_module(),
    ]
    return sorted(modules, key=lambda item: item.order)
