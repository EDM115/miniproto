"""Optional native fast paths for selected generated TL constructors."""

from __future__ import annotations

from functools import lru_cache
from importlib import import_module
from typing import Any

from miniproto.tl.codec import (
    TLCodecError,
    UnknownConstructorError,
    _unknown_constructor,
    constructor_mismatch,
    decode_constructor_id,
    materialize,
)

_native_encode: Any | None = None
_native_decode: Any | None = None
try:
    _native = import_module("miniproto._native")
except Exception:
    _native = None
else:
    _native_encode = getattr(_native, "tl_fast_encode", None)
    _native_decode = getattr(_native, "tl_fast_decode", None)


# Direct construction is valid only while the matching tuple decoder is selected
_native_record = getattr(_native, "tl_fast_decode_record", None) if _native_decode is not None else None
_default_decoder = _native_decode
_new = object.__new__


def decode_record(
    cls: type[Any], data: bytes | memoryview, offset: int = 0, boxed: bool = True, complete: bool = True
) -> Any:
    """Decode a reviewed record directly into its frozen slots when possible.

    Args:
        cls: Generated class or an inheriting subclass.
        data: Serialized TL data.
        offset: Byte index of the first constructor or field.
        boxed: Whether to verify a constructor identifier.
        complete: Require exactly one boxed object and return it without an offset.
    """
    decoder = _native_decode
    if decoder is None and not complete:
        return cls._decode_fields(data, offset, boxed)
    slots = cls._tl_slots
    if complete and cls is not slots[0]:
        # A subclass may provide its own prefix decoder
        result = cls._deserialize(data)
    else:
        native = None
        try:
            if decoder is _default_decoder and _native_record is not None and type(data) is bytes and cls is slots[0]:
                if complete:
                    record = _native_record(cls.CONSTRUCTOR_ID, data, slots, _new)
                else:
                    record = _native_record(cls.CONSTRUCTOR_ID, data, slots, _new, offset, boxed, False)
                if record is not None:
                    return record
            elif decoder is not None and isinstance(data, bytes):
                # Respect custom decoders and older extensions that only expose field tuples
                native = decoder(cls.CONSTRUCTOR_ID & 0xFFFFFFFF, data, offset, boxed)
        except ValueError as exc:
            if str(exc).startswith("expected constructor "):
                raise constructor_mismatch(cls.CONSTRUCTOR_ID, decode_constructor_id(data, offset)[0]) from exc
            if str(exc) == "TL object payload has trailing bytes":
                raise TLCodecError(str(exc)) from exc
            raise
        if native is None:
            result = cls._decode_fields(data, offset, boxed)
        else:
            values, cursor = native
            result = materialize(cls, values), cursor
    if not complete:
        return result
    obj, cursor = result
    if cursor != len(data):
        raise TLCodecError("TL object payload has trailing bytes")
    return obj


def encode_fast(constructor_id: int, values: tuple[object, ...], *, boxed: bool = True) -> bytes | None:
    """Attempt native serialization for a generated TL constructor.

    Args:
        constructor_id: Unsigned 32-bit TL constructor identifier.
        values: Constructor field values in generated-field order.
        boxed: Whether the wire value includes its constructor identifier.

    Returns:
        Encoded bytes when the native fast path accepts the constructor, otherwise ``None``.
    """
    if _native_encode is None:
        return None
    return _native_encode(constructor_id & 0xFFFFFFFF, values, boxed)


def decode_fast(
    constructor_id: int, data: bytes | bytearray | memoryview, offset: int = 0, *, boxed: bool = True
) -> tuple[tuple[object, ...], int] | None:
    """Attempt native deserialization for a generated TL constructor.

    Args:
        constructor_id: Unsigned 32-bit TL constructor identifier.
        data: Wire bytes. Mutable buffers and memoryviews use the Python path.
        offset: Initial byte offset, defaulting to ``0``.
        boxed: Whether the input includes a constructor identifier.

    Returns:
        Decoded field values and next offset or ``None`` when no fast path applies.
    """
    if _native_decode is None or not isinstance(data, bytes):
        return None
    return _native_decode(constructor_id & 0xFFFFFFFF, data, offset, boxed)


@lru_cache(maxsize=64)
def _empty_class(constructor_id: int) -> type[Any]:
    """Resolve a data constructor for an empty token without creating a shared instance.

    Args:
        constructor_id: Normalized unsigned wire identifier.
    """
    from miniproto.raw import types

    cls = types.CONSTRUCTOR_ID_MAP.get(constructor_id)
    if cls is None:
        if _unknown_constructor(constructor_id):
            raise UnknownConstructorError(constructor_id)
        raise TLCodecError(f"expected an empty data constructor, got 0x{constructor_id:08x}")
    return cls


def materialize_empty_object(constructor_id: object, expected_type: str | None = None) -> object:
    """Resolve a native empty-object token to its generated TL instance.

    Args:
        constructor_id: Integer TL constructor identifier returned by native code.
        expected_type: Optional schema result type of the field.

    Returns:
        A newly constructed generated object with no TL fields.

    Raises:
        TLCodecError: If the token is unknown, has fields or returns the wrong schema type.
    """
    if not isinstance(constructor_id, int):
        raise TLCodecError("native TL empty-object token must be an integer constructor ID")
    cls = _empty_class(constructor_id & 0xFFFFFFFF)
    if expected_type is not None and expected_type != cls.RESULT_TYPE:
        raise TLCodecError(f"expected {expected_type}, got {cls.RESULT_TYPE}")
    if cls.TL_FIELDS or cls.TL_FLAG_GROUPS:
        raise TLCodecError(f"native TL empty-object token resolved to non-empty {cls.QUALNAME}")
    return cls()


def native_fast_paths_available() -> bool:
    """Report whether both native TL encode and decode fast paths were imported."""
    return _native_encode is not None and _native_decode is not None


__all__ = ["decode_fast", "encode_fast", "materialize_empty_object", "native_fast_paths_available"]
