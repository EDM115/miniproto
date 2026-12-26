"""Rebuild one rejected raw request along a path derived from the pinned Telegram layer."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import TYPE_CHECKING, Any, cast

from miniproto.media.download import MediaDownloadError
from miniproto.raw import types
from miniproto.raw._file_references import OUTGOING
from miniproto.raw.base import TLObject, _GeneratedConstructor, _GeneratedRequest

if TYPE_CHECKING:
    from miniproto.media.references import FileReferenceCache, _Invoke, _Location, _Resolve

_MAX_DEPTH = 64
_MAX_NODES = 4096


@dataclass(slots=True)
class _ReferencePath:
    """Track a single bounded walk through immutable request fields.

    Attributes:
        steps: Enclosing objects, field names and vector positions in traversal order.
        remaining: Maximum additional objects to inspect during this repair.
    """

    steps: list[tuple[Any, str, int | None]] = field(default_factory=list)
    remaining: int = _MAX_NODES

    def locate(self, value: object, position: int | None) -> _Location | None:
        """Find the first eligible identity, applying numbered rejections to the outer vector.

        Args:
            value: Current method, input object or location.
            position: Unconsumed zero-based attachment index, or None for a plain rejection.
        """
        self.remaining -= 1
        if self.remaining < 0 or len(self.steps) > _MAX_DEPTH:
            return None
        cls = type(value)
        if cls.__bases__ != ((_GeneratedConstructor,) if self.steps else (_GeneratedRequest,)):
            return None
        fields = OUTGOING.get(cast(type[TLObject], cls).QUALNAME)
        if fields is None:
            return None
        if not fields:
            if position is None and isinstance(
                value,
                types.InputDocument | types.InputPhoto | types.InputDocumentFileLocation | types.InputPhotoFileLocation,
            ):
                return value
            return None
        for field_name, vector in fields:
            child = getattr(value, field_name)
            if child is None:
                continue
            if vector:
                # Do not consume iterators again or replay a mutable vector after a network await
                if type(child) is not tuple or len(child) > _MAX_NODES:
                    return None
                if position is not None:
                    if not 0 <= position < len(child):
                        return None
                    indices = range(position, position + 1)
                else:
                    indices = range(len(child))
                for item in indices:
                    self.steps.append((value, field_name, item))
                    found = self.locate(child[item], None)
                    if found is not None:
                        return found
                    self.steps.pop()
                    if position is not None or self.remaining <= 0:
                        return None
            else:
                self.steps.append((value, field_name, None))
                found = self.locate(child, position)
                if found is not None:
                    return found
                self.steps.pop()
        return None

    def rebuild(self, replacement: _Location) -> object:
        """Copy only the ancestors of the rejected location.

        Args:
            replacement: Fresh identity with the original file, variant and access hash.
        """
        value: object = replacement
        for parent, field_name, item in reversed(self.steps):
            if item is not None:
                siblings = getattr(parent, field_name)
                value = (*siblings[:item], value, *siblings[item + 1 :])
            value = replace(parent, **{field_name: value})
        return value


async def renew_request(
    request: object, index: int | None, cache: FileReferenceCache, invoke: _Invoke, resolve: _Resolve
) -> object:
    """Return a new request with one fresh reference, or the original object if renewal is unavailable.

    Args:
        request: Request explicitly rejected by Telegram in the current login.
        index: Attachment index from the error, or None to select the first reachable location.
        cache: Account-scoped origin and reference cache.
        invoke: Dispatcher for targeted source reads.
        resolve: Peer resolver bound to the same login.
    """
    if getattr(request, "allow_paid_stars", None) or getattr(request, "allow_paid_floodskip", False):
        return request
    path = _ReferencePath()
    location = path.locate(request, index)
    if location is None:
        return request
    try:
        renewed = await cache.renew_location(location, invoke, resolve)
    except MediaDownloadError:
        # A protected or edited source cannot authorize a different file
        return request
    if renewed is location or renewed.file_reference == location.file_reference:
        return request
    return path.rebuild(renewed)
