"""
Dynamic plugin discovery.

A plugin is any module inside the `plugins` package that exposes:
    NAME: str
    DESCRIPTION: str
    run() -> None
"""

from __future__ import annotations

import importlib
import pkgutil
from dataclasses import dataclass
from types import ModuleType
from typing import Callable

import plugins as plugins  # the plugin package — discovered, never enumerated by hand


@dataclass(frozen=True)
class Plugin:
    name: str
    description: str
    run: Callable[[], None]
    module_name: str


def _is_valid_plugin(module: ModuleType) -> bool:
    return (
        hasattr(module, "NAME")
        and hasattr(module, "DESCRIPTION")
        and callable(getattr(module, "run", None))
    )


def discover_plugins() -> dict[str, Plugin]:
    """Walk the plugins package and load every valid plugin module."""
    found: dict[str, Plugin] = {}
    for module_info in pkgutil.iter_modules(plugins.__path__, prefix="plugins."):
        if module_info.ispkg:
            continue
        module = importlib.import_module(module_info.name)
        if not _is_valid_plugin(module):
            continue
        plugin = Plugin(
            name=module.NAME,
            description=module.DESCRIPTION,
            run=module.run,
            module_name=module_info.name,
        )
        found[plugin.name.lower()] = plugin
    return found
