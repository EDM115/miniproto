"""TL primitive, vector and generated-object wire codec primitives."""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from functools import cache, lru_cache
from typing import Any, cast

from miniproto.crypto import native as _native

VECTOR_CONSTRUCTOR_ID = 0x1CB5C415
BOOL_FALSE_ID = 0xBC799737
BOOL_TRUE_ID = 0x997275B5
_PRIMITIVES = {"int", "#", "long", "int128", "int256", "double", "bytes", "string", "Bool", "bool", "true"}
_VECTOR_RE = re.compile(r"^[Vv]ector[< ](?P<inner>.+?)[>)]?$")
_constructor_class_cache: dict[int, type[Any]] = {}


class TLCodecError(ValueError):
    """Raised when TL wire data, types or generated metadata cannot be encoded or decoded."""

    pass


def encode_int(value: int) -> bytes:
    """Encode a signed TL ``int``.

    Args:
        value: Integer to encode.

    Returns:
        Four little-endian TL bytes.
    """
    return _native.tl_encode_int(value)


def decode_int(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode a signed TL ``int``.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded integer and first unread offset.
    """
    return _native.tl_decode_int(data, offset)


def encode_uint(value: int) -> bytes:
    """Encode an unsigned 32-bit TL value.

    Args:
        value: Unsigned integer to encode.

    Returns:
        Four little-endian bytes.
    """
    return _native.tl_encode_uint(value)


def decode_uint(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode an unsigned 32-bit TL value.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded unsigned integer and first unread offset.
    """
    return _native.tl_decode_uint(data, offset)


def encode_constructor_id(value: int) -> bytes:
    """Encode a TL constructor identifier as an unsigned 32-bit value.

    Args:
        value: Constructor ID; only its low 32 bits are encoded.

    Returns:
        Four little-endian constructor bytes.
    """
    return encode_uint(value & 0xFFFFFFFF)


def decode_constructor_id(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode an unsigned TL constructor identifier.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Constructor ID and first unread offset.
    """
    return decode_uint(data, offset)


def encode_long(value: int) -> bytes:
    """Encode a signed TL ``long``.

    Args:
        value: Integer to encode.

    Returns:
        Eight little-endian TL bytes.
    """
    return _native.tl_encode_long(value)


def decode_long(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode a signed TL ``long``.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded integer and first unread offset.
    """
    return _native.tl_decode_long(data, offset)


def encode_int128(value: int) -> bytes:
    """Encode an unsigned 128-bit TL integer.

    Args:
        value: Integer in the inclusive range ``0`` through ``2**128 - 1``.

    Returns:
        Sixteen little-endian bytes.
    """
    return _native.tl_encode_int128(value)


def decode_int128(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode an unsigned 128-bit TL integer.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded integer and first unread offset.
    """
    return _native.tl_decode_int128(data, offset)


def encode_int256(value: int) -> bytes:
    """Encode an unsigned 256-bit TL integer.

    Args:
        value: Integer in the inclusive range ``0`` through ``2**256 - 1``.

    Returns:
        Thirty-two little-endian bytes.
    """
    return _native.tl_encode_int256(value)


def decode_int256(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode an unsigned 256-bit TL integer.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded integer and first unread offset.
    """
    return _native.tl_decode_int256(data, offset)


def encode_double(value: float) -> bytes:
    """Encode a TL ``double``.

    Args:
        value: Floating-point value to encode.

    Returns:
        Eight little-endian IEEE-754 bytes.
    """
    return _native.tl_encode_double(value)


def decode_double(data: bytes | memoryview, offset: int = 0) -> tuple[float, int]:
    """Decode a TL ``double``.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded float and first unread offset.
    """
    return _native.tl_decode_double(data, offset)


def encode_bytes(value: bytes | bytearray | memoryview) -> bytes:
    """Encode TL's length-prefixed, padded byte-string value.

    Args:
        value: Raw byte value.

    Returns:
        TL byte-string encoding including its length and padding.
    """
    return _native.tl_encode_bytes(value)


def decode_bytes(data: bytes | memoryview, offset: int = 0) -> tuple[bytes, int]:
    """Decode a TL length-prefixed byte string.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded bytes and first unread offset.
    """
    return _native.tl_decode_bytes(data, offset)


def encode_string(value: str) -> bytes:
    """UTF-8 encode a string as a TL byte string.

    Args:
        value: Text to encode.

    Returns:
        Length-prefixed, padded TL string bytes.
    """
    return _native.tl_encode_string(value)


def decode_string(data: bytes | memoryview, offset: int = 0) -> tuple[str, int]:
    """Decode a UTF-8 TL string.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Decoded text and first unread offset.
    """
    return _native.tl_decode_string(data, offset)


def encode_bool(value: bool) -> bytes:
    """Encode a TL ``Bool`` constructor.

    Args:
        value: Boolean value.

    Returns:
        ``boolTrue`` or ``boolFalse`` constructor bytes.
    """
    return encode_constructor_id(BOOL_TRUE_ID if value else BOOL_FALSE_ID)


def decode_bool(data: bytes | memoryview, offset: int = 0) -> tuple[bool, int]:
    """Decode a TL ``Bool`` constructor.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Boolean value and first unread offset.

    Raises:
        TLCodecError: If the constructor is not a TL boolean.
    """
    constructor_id, offset = decode_constructor_id(data, offset)
    if constructor_id == BOOL_TRUE_ID:
        return True, offset
    if constructor_id == BOOL_FALSE_ID:
        return False, offset
    raise TLCodecError(f"expected Bool constructor, got 0x{constructor_id:08x}")


def encode_vector(values: Iterable[Any], item_type: str, *, boxed: bool = True) -> bytes:
    """Encode a TL vector whose elements consume wire bytes.

    Args:
        values: Items to serialize.
        item_type: Schema type of each item.
        boxed: Whether the vector includes its constructor ID.

    Returns:
        Vector constructor, item count and encoded items.

    Raises:
        TLCodecError: If the element type is zero-width ``true``, including an empty vector.
    """
    clean_item_type = _clean_type(item_type)
    if clean_item_type == "true":
        raise TLCodecError("zero-width true elements are not supported in TL vectors")
    items = tuple(values)
    if boxed and clean_item_type in {"int", "#"}:
        return _native.tl_encode_int_vector(int(item) for item in items)
    if boxed and clean_item_type == "long":
        return _native.tl_encode_long_vector(int(item) for item in items)
    output = bytearray(encode_constructor_id(VECTOR_CONSTRUCTOR_ID)) if boxed else bytearray()
    output.extend(encode_int(len(items)))
    for item in items:
        output.extend(encode_value(item_type, item))
    return bytes(output)


def decode_vector(
    data: bytes | memoryview, offset: int, item_type: str, *, boxed: bool = True
) -> tuple[tuple[Any, ...], int]:
    """Decode a TL vector whose elements consume wire bytes.

    Args:
        data: TL wire bytes.
        offset: Offset at the vector constructor.
        item_type: Schema type of each item.
        boxed: Whether the vector includes its constructor ID.

    Returns:
        Decoded immutable item tuple and first unread offset.

    Raises:
        TLCodecError: If the element type is zero-width ``true``, including an empty vector.
        ValueError: If the constructor, count or element bytes are invalid, including ``TLCodecError`` from the generic path.
    """
    clean_item_type = _clean_type(item_type)
    if clean_item_type == "true":
        raise TLCodecError("zero-width true elements are not supported in TL vectors")
    if boxed and clean_item_type in {"int", "#"}:
        return _native.tl_decode_int_vector(data, offset)
    if boxed and clean_item_type == "long":
        return _native.tl_decode_long_vector(data, offset)
    if boxed:
        constructor_id, offset = decode_constructor_id(data, offset)
        if constructor_id != VECTOR_CONSTRUCTOR_ID:
            raise TLCodecError(f"expected Vector constructor, got 0x{constructor_id:08x}")
    count, offset = decode_int(data, offset)
    if count < 0:
        raise TLCodecError("TL vector count cannot be negative")
    values: list[Any] = []
    for _ in range(count):
        value, offset = decode_value(item_type, data, offset)
        values.append(value)
    return tuple(values), offset


def serialize_object(obj: Any, *, boxed: bool = True) -> bytes:
    """Serialize a generated TL object using its generated or generic metadata path.

    Args:
        obj: Generated TL object instance.
        boxed: Include its constructor ID, defaulting to ``True``.

    Returns:
        TL wire representation of the object.

    Raises:
        TLCodecError: If ``obj`` does not expose generated TL metadata.
    """
    cls = type(obj)
    if not _looks_like_tl_class(cls):
        raise TLCodecError(f"expected TL object, got {type(obj).__name__}")
    generated_serialize = getattr(obj, "_serialize", None)
    if callable(generated_serialize):
        return cast(bytes, generated_serialize(boxed=boxed))
    output = bytearray()
    if boxed:
        output.extend(encode_constructor_id(int(cls.CONSTRUCTOR_ID)))
    output.extend(_serialize_fields(obj, cls))
    return bytes(output)


def deserialize_object[TLObjectT](
    cls: type[TLObjectT], data: bytes | memoryview, offset: int = 0, *, boxed: bool = True
) -> tuple[TLObjectT, int]:
    """Deserialize one generated TL object of an expected class.

    Args:
        cls: Generated class defining constructor and field metadata.
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.
        boxed: Whether input begins with a constructor ID.

    Returns:
        Object instance and first unread offset.

    Raises:
        TLCodecError: If class metadata is invalid.
        ValueError: If a boxed constructor or field encoding is invalid, including ``TLCodecError`` from the generic path.
    """
    if not _looks_like_tl_class(cls):
        raise TLCodecError(f"expected TL object class, got {cls!r}")
    generated_deserialize = getattr(cls, "_deserialize", None)
    if callable(generated_deserialize):
        return cast(tuple[TLObjectT, int], generated_deserialize(data, offset, boxed=boxed))
    if boxed:
        constructor_id, offset = decode_constructor_id(data, offset)
        expected = int(cast(Any, cls).CONSTRUCTOR_ID)
        if constructor_id != expected:
            raise TLCodecError(f"expected constructor 0x{expected:08x}, got 0x{constructor_id:08x}")
    values, offset = _deserialize_fields(cls, data, offset)
    return cls(**values), offset


def decode_object(data: bytes | memoryview, offset: int = 0, expected_type: str | None = None) -> tuple[Any, int]:
    """Decode a primitive or generated TL object selected by its constructor.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.
        expected_type: Optional schema type used for primitive dispatch.

    Returns:
        Decoded value and first unread offset.

    Raises:
        TLCodecError: If the constructor is unknown.
    """
    if expected_type is not None:
        expected_type = _clean_type(expected_type)
        if expected_type in _PRIMITIVES or _vector_item_type(expected_type) is not None:
            return decode_value(expected_type, data, offset)
    constructor_id, value_offset = decode_constructor_id(data, offset)
    if constructor_id in (BOOL_TRUE_ID, BOOL_FALSE_ID):
        if expected_type not in (None, "Object", "X", "Type"):
            raise TLCodecError(f"expected {expected_type}, got Bool")
        return constructor_id == BOOL_TRUE_ID, value_offset
    cls = _constructor_class_cache.get(constructor_id)
    if cls is None:
        cls = _constructor_maps().get(constructor_id)
        if cls is not None:
            _constructor_class_cache[constructor_id] = cls
    if cls is None:
        raise TLCodecError(f"unknown TL constructor 0x{constructor_id:08x}")
    if expected_type not in (None, "Object", "X", "Type", cls.RESULT_TYPE):
        raise TLCodecError(f"expected {expected_type}, got {cls.RESULT_TYPE}")
    generated_deserialize = getattr(cls, "_deserialize", None)
    if callable(generated_deserialize):
        return generated_deserialize(data, value_offset, boxed=False)
    values, new_offset = _deserialize_fields(cls, data, value_offset)
    return cls(**values), new_offset


def encode_value(type_name: str, value: Any) -> bytes:
    """Encode one value according to a TL schema type expression.

    Args:
        type_name: Primitive, vector, bare or object schema type.
        value: Value compatible with that type.

    Returns:
        TL wire bytes for the value.

    Raises:
        TLCodecError: If an object type has no supported serializer. Primitive and vector encoders propagate their own conversion and range errors.
    """
    clean = _clean_type(type_name)
    vector_item_type = _vector_item_type(clean)
    if vector_item_type is not None:
        return encode_vector(cast(Iterable[Any], value), vector_item_type, boxed=clean.startswith("V"))
    match clean:
        case "int" | "#":
            return encode_int(cast(int, value))
        case "long":
            return encode_long(cast(int, value))
        case "int128":
            return encode_int128(cast(int, value))
        case "int256":
            return encode_int256(cast(int, value))
        case "double":
            return encode_double(cast(float, value))
        case "bytes":
            return encode_bytes(cast(bytes, value))
        case "string":
            return encode_string(cast(str, value))
        case "Bool" | "bool":
            return encode_bool(cast(bool, value))
        case "true":
            return b""
        case _:
            if _looks_like_tl_object(value):
                return serialize_object(value, boxed=not _is_bare_type(type_name))
            raise TLCodecError(f"cannot serialize TL value of type {type_name!r}")


def decode_value(type_name: str, data: bytes | memoryview, offset: int) -> tuple[Any, int]:
    """Decode one value according to a TL schema type expression.

    Args:
        type_name: Primitive, vector, bare or object schema type.
        data: TL wire bytes.
        offset: Starting byte offset.

    Returns:
        Decoded value and first unread offset.

    Raises:
        TLCodecError: If a bare value lacks a concrete decoding class.
    """
    clean = _clean_type(type_name)
    vector_item_type = _vector_item_type(clean)
    if vector_item_type is not None:
        return decode_vector(data, offset, vector_item_type, boxed=clean.startswith("V"))
    match clean:
        case "int" | "#":
            return decode_int(data, offset)
        case "long":
            return decode_long(data, offset)
        case "int128":
            return decode_int128(data, offset)
        case "int256":
            return decode_int256(data, offset)
        case "double":
            return decode_double(data, offset)
        case "bytes":
            return decode_bytes(data, offset)
        case "string":
            return decode_string(data, offset)
        case "Bool" | "bool":
            return decode_bool(data, offset)
        case "true":
            return True, offset
        case _:
            if _is_bare_type(type_name):
                raise TLCodecError(f"cannot deserialize bare TL value {type_name!r} without a concrete class")
            return decode_object(data, offset, clean)


def _serialize_fields(obj: Any, cls: type[Any]) -> bytes:
    """Serialize generic generated fields, including optional-flag words.

    Args:
        obj: Generated object providing field values.
        cls: Generated class providing field and flag metadata.
    """
    fields = tuple(getattr(cls, "TL_FIELDS", ()))
    flag_groups = tuple(getattr(cls, "TL_FLAG_GROUPS", ()))
    flag_values = _flag_values(obj, fields)
    output = bytearray()
    groups_by_index = _flag_groups_by_index(flag_groups)
    for index, field in enumerate(fields):
        for group in groups_by_index.get(index, ()):
            output.extend(encode_uint(flag_values.get(group.name, 0)))
        if field.is_optional:
            value = getattr(obj, field.python_name)
            if field.is_true_flag or value is None:
                continue
        else:
            value = getattr(obj, field.python_name)
        output.extend(encode_value(field.type, value))
    for group in groups_by_index.get(len(fields), ()):
        output.extend(encode_uint(flag_values.get(group.name, 0)))
    return bytes(output)


def _deserialize_fields(cls: type[Any], data: bytes | memoryview, offset: int) -> tuple[dict[str, Any], int]:
    """Decode generic generated fields and reconstruct optional-flag values.

    Args:
        cls: Generated class providing field and flag metadata.
        data: TL wire bytes.
        offset: Starting byte offset.
    """
    fields = tuple(getattr(cls, "TL_FIELDS", ()))
    flag_groups = tuple(getattr(cls, "TL_FLAG_GROUPS", ()))
    flag_values: dict[str, int] = {}
    values: dict[str, Any] = {}
    groups_by_index = _flag_groups_by_index(flag_groups)
    for index, field in enumerate(fields):
        for group in groups_by_index.get(index, ()):
            flag_values[group.name], offset = decode_int(data, offset)
        if field.is_optional:
            present = bool(flag_values.get(field.flag or "", 0) & (1 << int(field.flag_index or 0)))
            if field.is_true_flag:
                values[field.python_name] = present
                continue
            if not present:
                values[field.python_name] = None
                continue
        values[field.python_name], offset = decode_value(field.type, data, offset)
    for group in groups_by_index.get(len(fields), ()):
        flag_values[group.name], offset = decode_int(data, offset)
    return values, offset


def _flag_values(obj: Any, fields: tuple[Any, ...]) -> dict[str, int]:
    """Compute serialized TL flags from optional generated fields.

    Args:
        obj: Generated object providing optional field values.
        fields: Generated field metadata.
    """
    values: dict[str, int] = {}
    for field in fields:
        if not field.is_optional or field.flag is None or field.flag_index is None:
            continue
        value = getattr(obj, field.python_name)
        present = bool(value) if field.is_true_flag else value is not None
        if present:
            values[field.flag] = values.get(field.flag, 0) | (1 << field.flag_index)
    return values


def _flag_groups_by_index(flag_groups: tuple[Any, ...]) -> dict[int, tuple[Any, ...]]:
    """Group generated flag metadata by the field position it precedes.

    Args:
        flag_groups: Generated optional-flag group metadata.
    """
    grouped: dict[int, list[Any]] = {}
    for group in flag_groups:
        grouped.setdefault(int(group.before_field_index), []).append(group)
    return {index: tuple(groups) for index, groups in grouped.items()}


@cache
def _constructor_maps() -> Mapping[int, type[Any]]:
    """Lazily import and cache the generated constructor registry."""
    from miniproto.raw._registry import CONSTRUCTORS

    return CONSTRUCTORS


def _looks_like_tl_object(value: Any) -> bool:
    """Return whether an instance exposes generated TL class metadata.

    Args:
        value: Candidate generated-object instance.
    """
    return _looks_like_tl_class(type(value))


def _looks_like_tl_class(cls: type[Any]) -> bool:
    """Return whether a class exposes the generated TL metadata contract.

    Args:
        cls: Candidate generated-object class.
    """
    return all(hasattr(cls, name) for name in ("CONSTRUCTOR_ID", "TL_FIELDS", "QUALNAME"))


@lru_cache(maxsize=512)
def _clean_type(type_name: str) -> str:
    """Normalize schema type syntax for primitive and vector dispatch.

    Args:
        type_name: Raw TL schema type expression.
    """
    clean = type_name.removeprefix("!").strip()
    while clean.startswith("(") and clean.endswith(")"):
        clean = clean[1:-1].strip()
    return clean


@lru_cache(maxsize=512)
def _is_bare_type(type_name: str) -> bool:
    """Return whether a schema type denotes a bare generated object.

    Args:
        type_name: Raw TL schema type expression.
    """
    clean = type_name.removeprefix("!").strip()
    if clean.startswith("%"):
        return True
    name = clean.rsplit(".", 1)[-1]
    return name[:1].islower() and clean not in _PRIMITIVES and _vector_item_type(clean) is None


@lru_cache(maxsize=512)
def _vector_item_type(type_name: str) -> str | None:
    """Return the item type from supported vector syntax, if present.

    Args:
        type_name: Normalized TL schema type expression.
    """
    match = _VECTOR_RE.match(type_name)
    if match is None:
        return None
    return match.group("inner").strip()
