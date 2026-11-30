"""Generated raw Telegram API namespace."""

from importlib import import_module
from types import ModuleType
from typing import TYPE_CHECKING

from miniproto.raw.base import TLConstructor, TLField, TLFlagGroup, TLObject, TLRequest

if TYPE_CHECKING:
    from miniproto.raw import errors, functions, types

__all__ = ["TLConstructor", "TLField", "TLFlagGroup", "TLObject", "TLRequest", "errors", "functions", "types"]


def __getattr__(name: str) -> ModuleType:
    """Load a generated raw namespace when it is first used.

    Args:
        name: Requested attribute of the raw package.
    """
    if name in {"errors", "functions", "types"}:
        return import_module(f"miniproto.raw.{name}")
    raise AttributeError(name)


def __dir__() -> list[str]:
    """Include the available generated namespaces."""
    return sorted(set(globals()) | set(__all__))
