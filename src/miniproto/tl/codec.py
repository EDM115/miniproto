"""TL primitive, vector and generated-object wire codec primitives."""

from __future__ import annotations

import struct
from collections.abc import Callable, Iterable, Mapping
from functools import cache, lru_cache
from typing import Any, cast

from miniproto._native_fallback import _tl_encode_bytes_after, _tl_encode_fixed_vector, _tl_vector_struct
from miniproto.crypto import native as _native
from miniproto.raw.base import TLRequest, _GeneratedConstructor

VECTOR_CONSTRUCTOR_ID = 0x1CB5C415
BOOL_FALSE_ID = 0xBC799737
BOOL_TRUE_ID = 0x997275B5
_BOOL_FALSE_WIRE = BOOL_FALSE_ID.to_bytes(4, "little")
_BOOL_TRUE_WIRE = BOOL_TRUE_ID.to_bytes(4, "little")
_BOOL_VALUES = {BOOL_TRUE_ID: True, BOOL_FALSE_ID: False}
_BOOL_LAYOUT = struct.Struct("<I")
_VECTOR_WIRE = VECTOR_CONSTRUCTOR_ID.to_bytes(4, "little")
_FIXED_VECTOR_ITEMS = {"int": ("i", 4), "#": ("I", 4), "long": ("q", 8), "double": ("d", 8)}
_PRIMITIVES = {"int", "#", "long", "int128", "int256", "double", "bytes", "string", "Bool", "bool", "true"}
# CRC32 of the four built-in pseudo-declarations from Telegram's TL serialization specification
_BOXED_PRIMITIVES = {"Int": 0xA8509BDA, "Long": 0x22076CBA, "Double": 0x2210C154, "String": 0xB5286E24}
_PRIMITIVE_CONSTRUCTORS = {identifier: name for name, identifier in _BOXED_PRIMITIVES.items()}
# The sole direct base distinguishes generated data classes from requests and user subclasses
_GENERATED_DATA_BASES = (_GeneratedConstructor,)
_constructor_class_cache: dict[int, type[Any]] = {}


class TLCodecError(ValueError):
    """Raised when TL wire data, types or generated metadata cannot be encoded or decoded."""

    pass


class UnknownConstructorError(TLCodecError):
    """The wire constructor is absent from the pinned layer and built-in TL types.

    Attributes:
        constructor_id: Unrecognized unsigned 32-bit identifier from the wire.
    """

    def __init__(self, constructor_id: int, *, expected: int | None = None) -> None:
        """Record an unknown identifier, optionally with a concrete class's expected identifier.

        Args:
            constructor_id: Unrecognized unsigned wire identifier.
            expected: Constructor required by a concrete class, if any.
        """
        self.constructor_id = constructor_id
        message = f"unknown TL constructor 0x{constructor_id:08x}"
        if expected is not None:
            message = f"expected constructor 0x{expected:08x}, got {message}"
        super().__init__(message)


def constructor_mismatch(expected: int, actual: int) -> TLCodecError:
    """Distinguish a known constructor of the wrong type from an unknown wire identifier.

    Args:
        expected: Constructor required by a concrete class.
        actual: Identifier read from the wire.
    """
    if _unknown_constructor(actual):
        return UnknownConstructorError(actual, expected=expected)
    return TLCodecError(f"expected constructor 0x{expected:08x}, got 0x{actual:08x}")


def _unknown_constructor(constructor_id: int) -> bool:
    """Check built-ins and the generated registry without importing unrelated shards.

    Args:
        constructor_id: Unsigned wire identifier read from a boxed TL value.
    """
    from miniproto.raw._registry import FUNCTION_CONSTRUCTORS, TYPE_CONSTRUCTORS

    return (
        constructor_id not in _PRIMITIVE_CONSTRUCTORS
        and constructor_id not in TYPE_CONSTRUCTORS
        and constructor_id not in FUNCTION_CONSTRUCTORS
    )


def unpack_fields(layout: struct.Struct, data: bytes | memoryview, offset: int) -> tuple[Any, ...]:
    """Decode adjacent fixed-width fields with a single bounds check.

    Args:
        layout: Generated little-endian struct for this run of fields.
        data: TL wire bytes.
        offset: Byte position of the first field.
    """
    if offset < 0:
        raise ValueError("TL data ended before the requested value could be decoded")
    try:
        return layout.unpack_from(data, offset)
    except (struct.error, OverflowError) as exc:
        raise ValueError("TL data ended before the requested value could be decoded") from exc


def materialize(cls: type[Any], values: tuple[Any, ...]) -> Any:
    """Populate an exact generated dataclass from decoded fields, preserving subclass initializers.

    Args:
        cls: Generated class with fields or a subclass that inherited its decoder.
        values: Wire values in the generated owner's field order.
    """
    owner, setters = cls._tl_slots
    if cls is not owner:
        names = (field.python_name for field in owner.TL_FIELDS)
        return cls(**dict(zip(names, values, strict=True)))
    count = len(setters)
    if count != len(values):
        raise TLCodecError(f"expected {count} fields for {cls.QUALNAME}, got {len(values)}")
    obj = object.__new__(cls)
    # Building a zip iterator costs more than the slot writes on small records
    if count <= 5:
        setters[0](obj, values[0])
        if count > 1:
            setters[1](obj, values[1])
        if count > 2:
            setters[2](obj, values[2])
        if count > 3:
            setters[3](obj, values[3])
        if count > 4:
            setters[4](obj, values[4])
        return obj
    for put, value in zip(setters, values, strict=True):
        put(obj, value)
    return obj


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
    return _native.tl_encode_uint(value & 0xFFFFFFFF)


def decode_constructor_id(data: bytes | memoryview, offset: int = 0) -> tuple[int, int]:
    """Decode an unsigned TL constructor identifier.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.

    Returns:
        Constructor ID and first unread offset.
    """
    return _native.tl_decode_uint(data, offset)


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


def encode_bytes_after(prefix: bytes | bytearray, value: bytes | bytearray | memoryview) -> bytes:
    """Finish a generated constructor with one copy of its final TL byte string.

    Args:
        prefix: Already encoded constructor and fields.
        value: Raw payload to prefix and pad.
    """
    return _tl_encode_bytes_after(prefix, value)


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
    if value is True:
        return _BOOL_TRUE_WIRE
    if value is False:
        return _BOOL_FALSE_WIRE
    raise TLCodecError(f"expected Bool, got {type(value).__name__}")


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
    raise _unexpected_bool(constructor_id)


def _unexpected_bool(constructor_id: int) -> TLCodecError:
    """Distinguish an unknown identifier from the wrong known Boolean constructor.

    Args:
        constructor_id: Invalid Boolean identifier encountered on the wire.
    """
    if _unknown_constructor(constructor_id):
        return UnknownConstructorError(constructor_id)
    return TLCodecError(f"expected Bool constructor, got 0x{constructor_id:08x}")


_VECTOR_ENCODERS: dict[str, Callable[[Any], bytes]] = {
    "Bool": encode_bool,
    "bool": encode_bool,
    "int128": _native.tl_encode_int128,
    "int256": _native.tl_encode_int256,
    "string": _native.tl_encode_string,
    "bytes": _native.tl_encode_bytes,
}
_VECTOR_DECODERS: dict[str, Callable[[bytes | memoryview, int], tuple[Any, int]]] = {
    "int128": _native.tl_decode_int128,
    "int256": _native.tl_decode_int256,
    "string": _native.tl_decode_string,
    "bytes": _native.tl_decode_bytes,
}


def encode_vector(values: Iterable[Any], item_type: str, *, boxed: bool = True) -> bytes:
    """Encode a TL vector whose elements consume wire bytes.

    Args:
        values: Items to serialize.
        item_type: Schema type of each item.
        boxed: Whether the vector includes its constructor ID.

    Returns:
        Vector constructor, item count and encoded items.

    Raises:
        TLCodecError: If the element type has zero width, including an empty vector.
    """
    clean_item_type = _checked_vector_item(item_type)
    if boxed and clean_item_type == "int":
        return _native.tl_encode_int_vector(values)
    if boxed and clean_item_type == "long":
        return _native.tl_encode_long_vector(values)
    items = tuple(values)
    if (fixed := _FIXED_VECTOR_ITEMS.get(clean_item_type)) is not None:
        return _tl_encode_fixed_vector(items, fixed[0], boxed)
    output = bytearray(_VECTOR_WIRE) if boxed else bytearray()
    output.extend(_native.tl_encode_int(len(items)))
    if not items:
        return bytes(output)
    if (encode := _VECTOR_ENCODERS.get(clean_item_type)) is not None:
        for item in items:
            output.extend(encode(item))
        return bytes(output)
    encode_item = (
        encode_value
        if _vector_item_type(clean_item_type) is not None
        or _is_bare_type(clean_item_type)
        or clean_item_type in _BOXED_PRIMITIVES
        else encode_object
    )
    for item in items:
        output.extend(encode_item(clean_item_type, item))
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
        TLCodecError: If the element type has zero width, including an empty vector.
        ValueError: If the constructor, count or element bytes are invalid, including ``TLCodecError`` from the generic path.
    """
    clean_item_type = _checked_vector_item(item_type)
    if isinstance(data, memoryview) and (data.ndim != 1 or data.itemsize != 1):
        data = data.cast("B") if data.c_contiguous else data.tobytes()
    if boxed and clean_item_type in ("int", "long"):
        try:
            if clean_item_type == "int":
                return _native.tl_decode_int_vector(data, offset)
            return _native.tl_decode_long_vector(data, offset)
        except ValueError as exc:
            if 0 <= offset <= len(data) - 8:
                constructor_id = int.from_bytes(data[offset : offset + 4], "little")
                if constructor_id != VECTOR_CONSTRUCTOR_ID and _unknown_constructor(constructor_id):
                    raise UnknownConstructorError(constructor_id) from exc
            raise
    if isinstance(data, memoryview) and not data.c_contiguous:
        data = data.tobytes()
    if boxed:
        constructor_id, offset = decode_constructor_id(data, offset)
        if constructor_id != VECTOR_CONSTRUCTOR_ID:
            if _unknown_constructor(constructor_id):
                raise UnknownConstructorError(constructor_id)
            raise TLCodecError(f"expected Vector constructor, got 0x{constructor_id:08x}")
    count, offset = decode_int(data, offset)
    if count < 0:
        raise TLCodecError("TL vector count cannot be negative")
    if count > (len(data) - offset) // 4:
        raise TLCodecError("vector count exceeds remaining payload")
    if not count:
        return (), offset
    if (fixed := _FIXED_VECTOR_ITEMS.get(clean_item_type)) is not None:
        code, width = fixed
        if count > (len(data) - offset) // width:
            raise TLCodecError("vector count exceeds remaining payload")
        return _tl_vector_struct(count, code).unpack_from(data, offset), offset + count * width
    if clean_item_type in ("Bool", "bool"):
        end = offset + count * 4
        words = _BOOL_LAYOUT.iter_unpack(memoryview(data)[offset:end])
        try:
            return tuple(_BOOL_VALUES[word] for (word,) in words), end
        except KeyError as exc:
            raise _unexpected_bool(exc.args[0]) from exc
    values: list[Any] = []
    if (decode := _VECTOR_DECODERS.get(clean_item_type)) is not None:
        for _ in range(count):
            value, offset = decode(data, offset)
            values.append(value)
    elif _vector_item_type(clean_item_type) is not None or _is_bare_type(clean_item_type):
        for _ in range(count):
            value, offset = decode_value(clean_item_type, data, offset)
            values.append(value)
    else:
        if count >= 4:
            # Validate the first item's actual constructor and result type before batching its peers
            value, offset = decode_boxed_object(data, offset, clean_item_type)
            values.append(value)
            offset = _decode_fixed_prefix(data, offset, count - 1, type(value), values)
        for _ in range(count - len(values)):
            value, offset = decode_boxed_object(data, offset, clean_item_type)
            values.append(value)
    return tuple(values), offset


@lru_cache(maxsize=128)
def _fixed_object_layout(cls: type[Any]) -> struct.Struct | None:
    """Resolve the boxed layout of a generated data constructor with only mandatory fixed-width fields.

    Args:
        cls: Class of the first decoded item in a typed object vector.
    """
    if cls.__bases__ != _GENERATED_DATA_BASES or cls.TL_FLAG_GROUPS:
        return None
    if any(field.type not in _FIXED_VECTOR_ITEMS for field in cls.TL_FIELDS):
        return None
    return struct.Struct("<I" + "".join(_FIXED_VECTOR_ITEMS[field.type][0] for field in cls.TL_FIELDS))


def _decode_fixed_prefix(data: bytes | memoryview, offset: int, count: int, cls: type[Any], values: list[Any]) -> int:
    """Decode consecutive matching records, leaving the first different constructor for ordinary dispatch.

    Args:
        data: Contiguous wire input containing the vector and possibly later fields.
        offset: Byte position immediately after the validated first item.
        count: Number of remaining items before examining their constructors.
        cls: Generated class or primitive type already resolved for the first item.
        values: Output list to receive new instances in wire order.
    """
    layout = _fixed_object_layout(cls)
    if layout is None:
        return offset
    end = offset + count * layout.size
    if end > len(data):
        # A later item can be shorter, so let normal dispatch diagnose any actual truncation
        return offset
    constructor_id = cls.CONSTRUCTOR_ID
    has_fields = bool(cls.TL_FIELDS)
    for row in layout.iter_unpack(memoryview(data)[offset:end]):
        if row[0] != constructor_id:
            break
        values.append(materialize(cls, row[1:]) if has_fields else cls())
        offset += layout.size
    return offset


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
    return _serialize_checked(obj, cls, boxed)


def _serialize_checked(obj: Any, cls: type[Any], boxed: bool) -> bytes:
    """Dispatch an object after its metadata and any enclosing field have been validated.

    Args:
        obj: Object to serialize.
        cls: Validated class of the object.
        boxed: Whether to include the constructor identifier.
    """
    generated_serialize = getattr(obj, "_serialize", None)
    if callable(generated_serialize):
        return generated_serialize(boxed=boxed)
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
    if not boxed and not 0 <= offset <= len(data):
        raise TLCodecError("bare TL object offset is outside the input")
    generated_deserialize = getattr(cls, "_deserialize", None)
    if callable(generated_deserialize):
        return cast(tuple[TLObjectT, int], generated_deserialize(data, offset, boxed=boxed))
    if boxed:
        constructor_id, offset = decode_constructor_id(data, offset)
        expected = int(cast(Any, cls).CONSTRUCTOR_ID)
        if constructor_id != expected:
            raise constructor_mismatch(expected, constructor_id)
    values, offset = _deserialize_fields(cls, data, offset)
    return cls(**values), offset


def decode_object(data: bytes | memoryview, offset: int = 0, expected_type: str | None = None) -> tuple[Any, int]:
    """Decode a primitive or generated TL object selected by its constructor.

    Args:
        data: TL wire bytes.
        offset: Starting byte offset, defaulting to ``0``.
        expected_type: Optional schema type for dispatch and validation. Only ``!X`` admits nested RPC requests.

    Returns:
        Decoded value and first unread offset.

    Raises:
        TLCodecError: If the constructor is unknown, untyped or incompatible with the expected type.
    """
    if expected_type is not None:
        expected_type = _clean_type(expected_type)
        if expected_type in _PRIMITIVES or _vector_item_type(expected_type) is not None or _is_bare_type(expected_type):
            return decode_value(expected_type, data, offset)
    return decode_boxed_object(data, offset, expected_type)


def decode_boxed_object(data: bytes | memoryview, offset: int, expected_type: str | None) -> tuple[Any, int]:
    """Resolve and validate a boxed constructor for a normalized schema type.

    Args:
        data: TL wire bytes.
        offset: Byte position of the constructor identifier.
        expected_type: Already normalized boxed type name or None for dynamic dispatch.
    """
    constructor_id, value_offset = _native.tl_decode_uint(data, offset)
    cls = _constructor_class_cache.get(constructor_id)
    if cls is None:
        if constructor_id in (BOOL_TRUE_ID, BOOL_FALSE_ID):
            if expected_type not in (None, "Object", "X"):
                raise TLCodecError(f"expected {expected_type}, got Bool")
            return constructor_id == BOOL_TRUE_ID, value_offset
        if constructor_id == VECTOR_CONSTRUCTOR_ID:
            raise TLCodecError("Vector needs an item type, use decode_vector")
        if (primitive := _PRIMITIVE_CONSTRUCTORS.get(constructor_id)) is not None:
            if expected_type not in (None, "Object", "X", primitive):
                raise TLCodecError(f"expected {expected_type}, got {primitive}")
            return decode_value(primitive.lower(), data, value_offset)
        cls = _constructor_maps().get(constructor_id)
        if cls is None:
            raise UnknownConstructorError(constructor_id)
        _constructor_class_cache[constructor_id] = cls
    if expected_type is not None:
        if cls.__bases__ == _GENERATED_DATA_BASES and expected_type == cls.RESULT_TYPE and expected_type != "!X":
            return cls._deserialize(data, value_offset, boxed=False)
        _check_object_type(expected_type, cls)
    generated_deserialize = getattr(cls, "_deserialize", None)
    if callable(generated_deserialize):
        return generated_deserialize(data, value_offset, boxed=False)
    values, new_offset = _deserialize_fields(cls, data, value_offset)
    return cls(**values), new_offset


def encode_object(type_name: str, value: Any) -> bytes:
    """Validate and serialize a boxed field with a normalized schema type.

    Args:
        type_name: Already normalized boxed type required by the containing field.
        value: Data constructor, functional request or dynamically typed boolean.
    """
    cls = type(value)
    if cls.__bases__ == _GENERATED_DATA_BASES and type_name == cls.RESULT_TYPE and type_name != "!X":
        return value._serialize()
    if cls is bool and type_name in ("Object", "X"):
        return encode_bool(value)
    if not _looks_like_tl_class(cls):
        raise TLCodecError(f"cannot serialize TL value of type {type_name!r}")
    _check_object_type(type_name, cls)
    return _serialize_checked(value, cls, True)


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
        case "int":
            return encode_int(cast(int, value))
        case "#":
            return encode_uint(cast(int, value))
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
            if value is not True:
                raise TLCodecError("bare true requires True")
            return b""
        case _:
            if clean in _BOXED_PRIMITIVES:
                return encode_constructor_id(_BOXED_PRIMITIVES[clean]) + encode_value(clean.lower(), value)
            if _is_bare_type(clean):
                cls = _bare_class(clean)
                if type(value) is not cls:
                    raise TLCodecError(f"expected {clean}, got {type(value).__name__}")
                return serialize_object(value, boxed=False)
            return encode_object(clean, value)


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
        case "int":
            return decode_int(data, offset)
        case "#":
            return decode_uint(data, offset)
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
            if not 0 <= offset <= len(data):
                raise TLCodecError("bare true offset is outside the input")
            return True, offset
        case _:
            if _is_bare_type(clean):
                return deserialize_object(_bare_class(clean), data, offset, boxed=False)
            return decode_boxed_object(data, offset, clean)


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
            if field.is_true_flag:
                continue
            if value is None:
                if flag_values.get(field.flag, 0) & (1 << field.flag_index):
                    raise TLCodecError(f"{field.flag}.{field.flag_index} requires {field.python_name}")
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
            flag_values[group.name], offset = decode_uint(data, offset)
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
        flag_values[group.name], offset = decode_uint(data, offset)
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


def _check_object_type(expected: str, cls: type[Any]) -> None:
    """Keep RPC requests in functional parameters and check data constructors against their declared result type.

    Args:
        expected: TL type required by the containing field.
        cls: Resolved constructor or request class supplied by the value.
    """
    if expected == "!X":
        if not issubclass(cls, TLRequest):
            raise TLCodecError(f"expected !X request, got {cls.__name__}")
    elif issubclass(cls, TLRequest):
        raise TLCodecError(f"expected {expected}, got request {cls.__name__}")
    elif expected != getattr(cls, "RESULT_TYPE", None) and expected not in ("Object", "X"):
        raise TLCodecError(f"expected {expected}, got {getattr(cls, 'RESULT_TYPE', cls.__name__)}")


@lru_cache(maxsize=512)
def _bare_class(type_name: str) -> type[Any]:
    """Resolve a bare constructor by its name or by an unambiguous ``%ResultType`` alias.

    Args:
        type_name: Schema type spelling to resolve or validate.
    """
    from miniproto.raw._registry import TYPE_QUALNAMES, TYPE_SINGLE_CONSTRUCTORS, resolve_class

    name = type_name.removeprefix("%")
    class_name = TYPE_QUALNAMES.get(name) or TYPE_SINGLE_CONSTRUCTORS.get(name)
    if class_name is None:
        raise TLCodecError(f"bare TL type {type_name!r} needs a single concrete constructor")
    return resolve_class("types", class_name)


@lru_cache(maxsize=512)
def _checked_vector_item(type_name: str) -> str:
    """Reject zero-width elements before consuming input or trusting a count from the wire.

    Args:
        type_name: Schema type spelling to resolve or validate.
    """
    clean = item = _clean_type(type_name)
    while (inner := _vector_item_type(item)) is not None:
        item = _clean_type(inner)
    if item == "true":
        raise TLCodecError("zero-width true elements are not supported in TL vectors")
    if _is_bare_type(item):
        cls = _bare_class(item)
        if not cls.TL_FIELDS and not cls.TL_FLAG_GROUPS:
            raise TLCodecError(f"zero-width {item} elements are not supported in TL vectors")
    return clean


def _looks_like_tl_class(cls: type[Any]) -> bool:
    """Return whether a class exposes the generated TL metadata contract.

    Args:
        cls: Candidate generated-object class.
    """
    return hasattr(cls, "CONSTRUCTOR_ID") and hasattr(cls, "TL_FIELDS") and hasattr(cls, "QUALNAME")


@lru_cache(maxsize=512)
def _clean_type(type_name: str) -> str:
    """Normalize schema type syntax for primitive and vector dispatch.

    Args:
        type_name: Raw TL schema type expression.
    """
    clean = type_name.strip()
    functional = bare = False
    while clean:
        if clean.startswith("(") and clean.endswith(")"):
            clean = clean[1:-1].strip()
        elif clean.startswith("!"):
            functional = True
            clean = clean[1:].strip()
        elif clean.startswith("%"):
            bare = True
            clean = clean[1:].strip()
        else:
            break
    if functional and clean == "X":
        return "!X"
    if bare:
        if clean in _BOXED_PRIMITIVES or clean == "True":
            return clean.lower()
        if clean.startswith(("Vector<", "Vector ", "vector<", "vector ")):
            return "v" + clean[1:]
        if clean not in _PRIMITIVES or clean in ("Bool", "bool"):
            return "%" + clean
    return clean


@lru_cache(maxsize=512)
def _is_bare_type(type_name: str) -> bool:
    """Return whether a schema type denotes a bare generated object.

    Args:
        type_name: Raw TL schema type expression.
    """
    if type_name.startswith("%"):
        return True
    name = type_name.rsplit(".", 1)[-1]
    return name[:1].islower() and type_name not in _PRIMITIVES and _vector_item_type(type_name) is None


@lru_cache(maxsize=512)
def _vector_item_type(type_name: str) -> str | None:
    """Return the item type from supported vector syntax, if present.

    Args:
        type_name: Normalized TL schema type expression.
    """
    if type_name.startswith(("Vector<", "vector<")) and type_name.endswith(">"):
        inner = type_name[7:-1].strip()
    elif type_name.startswith(("Vector ", "vector ")):
        inner = type_name[7:].strip()
    else:
        return None
    if not inner:
        raise TLCodecError("Vector needs an item type")
    return inner
