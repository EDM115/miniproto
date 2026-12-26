"""Verify deterministic schema generation, ownership and freshness behavior."""

from __future__ import annotations

import ast
import hashlib
import json
import keyword
import pickle
import shutil
import struct
import subprocess
import sys
from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
from pathlib import Path
from types import ModuleType
from typing import Any, TypeGuard, get_type_hints

import pytest
from tools.schema import generate, rust_fast
from tools.schema.generate import GeneratedOutputs, render_outputs, stale_outputs, write_outputs
from tools.schema.parser import (
    TLSchema,
    TLSchemaParseError,
    iter_public_params,
    parse_schema,
    parse_schema_file,
    parse_schema_json,
)
from tools.schema.rust_fast import FastEntry, load_fast_entries, render_rust

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "tools" / "schema" / "schema.tl"
ERRORS = ROOT / "tools" / "schema" / "rpc-errors.json"
METADATA = ROOT / "tools" / "schema" / "schema-metadata.json"
BINDINGS = ROOT / "tools" / "schema" / "telegram-bindings.json"
FIXTURE = ROOT / "tests" / "fixtures" / "schema" / "layer223-slice.tl"
FIXTURE_LAYER = 223
TDLIB_FIXTURE_LAYER = 228


def _fixture_metadata_path(tmp_path: Path, *, layer: int = FIXTURE_LAYER) -> Path:
    """Create stable metadata owned by a schema fixture rather than the live Telegram snapshot."""
    path = tmp_path / "schema-metadata.json"
    if not path.exists():
        path.write_text(json.dumps({"layer": layer, "schema_layer": layer}), encoding="utf-8")
    return path


def test_generation_requires_schema_layer_metadata(tmp_path: Path) -> None:
    """Reject generation when no upstream layer accompanies the supplied schema."""
    with pytest.raises(ValueError, match="schema metadata must define schema_layer or layer"):
        render_outputs(FIXTURE, tmp_path / "schema-metadata.json", ERRORS, tmp_path / "raw")


def _render_fixture(schema: Path, metadata: Path, errors: Path, raw: Path) -> GeneratedOutputs:
    """Exercise schema generation independently of external formatter processes."""
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(generate, "_format_python", lambda _path, source: source)
        return render_outputs(schema, metadata, errors, raw)


@pytest.fixture(scope="module")
def rendered_slice(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, GeneratedOutputs]:
    root = tmp_path_factory.mktemp("schema-slice")
    errors = root / "errors.json"
    errors.write_text(json.dumps({"errors": {"420": {"FLOOD_WAIT_%d": []}}}), encoding="utf-8")
    return root, _render_fixture(FIXTURE, _fixture_metadata_path(root), errors, root / "raw")


@pytest.fixture
def outputs(tmp_path: Path, rendered_slice: tuple[Path, GeneratedOutputs]) -> GeneratedOutputs:
    """Give each test independent destinations for the shared rendered source."""
    root, generated = rendered_slice
    return GeneratedOutputs(
        {tmp_path / path.relative_to(root): content for path, content in generated.files.items()},
        tuple(tmp_path / path.relative_to(root) for path in generated.owned_directories),
    )


def _is_constructor_registry(value: object) -> TypeGuard[dict[int, str]]:
    """Recognize the generated constructor-ID registry mapping shape.

    Args:
        value: Namespace value produced by executing generated registry source.
    """
    return isinstance(value, dict) and all(
        isinstance(constructor_id, int) and isinstance(name, str) for constructor_id, name in value.items()
    )


def test_constructor_bucket_assignment_depends_only_on_id() -> None:
    """Pin deterministic power-of-two shard selection for representative IDs."""
    assert generate._bucket_for_constructor_id(0x997275B5, 64) == 0x35
    assert generate._bucket_for_constructor_id(0x997275B5, 32) == 0x15
    assert generate._bucket_for_constructor_id(0xFFFFFFFF, 64) == 0x3F


def _load_shard(content: str, monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    """Run a controlled generated shard in its own module for dataclass and lazy lookup checks.

    Args:
        content: Generated Python from a trusted schema fixture.
        monkeypatch: Scoped registration in the interpreter's module table.
    """
    module = ModuleType("_fixture_shard")
    monkeypatch.setitem(sys.modules, module.__name__, module)
    exec(compile(content, "<fixture-shard>", "exec"), module.__dict__)  # noqa: S102 - controlled generated fixture
    return module


def test_generation_emits_compact_registry_and_valid_python_shards(
    tmp_path: Path, outputs: GeneratedOutputs, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Produce executable lazy registry metadata and syntactically valid shards.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
        outputs: Generated artifacts for a known schema slice.
        monkeypatch: Temporary registration for generated modules.
    """

    registry = outputs.files[tmp_path / "raw" / "_registry.py"]
    namespace: dict[str, object] = {}
    exec(  # noqa: S102 - validates generated registry source in an isolated namespace.
        compile(registry, str(tmp_path / "raw" / "_registry.py"), "exec"), namespace
    )
    for kind in ("type", "function"):
        specs = namespace[kind.upper() + "_SPECS"]
        assert isinstance(specs, dict) and specs
        folder = "_types_shards" if kind == "type" else "_function_shards"
        actual: dict[str, int] = {}
        for path, content in outputs.files.items():
            if path.parent.name == folder:
                bucket = int(path.stem.removeprefix("bucket_"))
                module = _load_shard(content, monkeypatch)
                classes = getattr(module, f"ALL_{kind.upper()}S")
                for cls in classes:
                    assert cls is getattr(module, cls.__name__)
                    assert cls is module.CONSTRUCTOR_ID_MAP[cls.CONSTRUCTOR_ID] is module.NAME_MAP[cls.QUALNAME]
                    assert cls.__module__ == f"miniproto.raw.{kind}s"
                    assert cls.__qualname__ == cls.__name__
                    actual[cls.__name__] = bucket
        assert specs == actual


def test_generated_shard_builds_only_requested_classes(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep unrelated classes cold even when several constructors share a shard.

    Args:
        monkeypatch: Temporary registration for the generated module.
    """
    schema = parse_schema("group.first#00000001 id:int = Group;\ngroup.second#00000041 body:bytes = Group;\n")
    shard = _load_shard(
        generate._render_entries_module(schema.entries, module_kind="types", fast_directions={}), monkeypatch
    )
    assert {"GroupFirst", "GroupSecond", "group", "ALL_TYPES"} <= set(dir(shard))
    assert "GroupFirst" not in vars(shard) and "GroupSecond" not in vars(shard)
    first = shard.GroupFirst
    assert first(id=-5).serialize() == bytes.fromhex("01000000 fbffffff")
    assert "GroupSecond" not in vars(shard)
    assert shard.group.First is first
    assert shard.group.Second is shard.GroupSecond
    assert pickle.loads(pickle.dumps(shard.group)) is shard.group  # noqa: S301 - generated local namespace
    assert (first, shard.GroupSecond) == shard.ALL_TYPES
    with pytest.raises(AttributeError):
        _ = shard.Unknown


def test_raw_data_construction_defers_codec_imports_until_first_use() -> None:
    """Keep construction backend-free and ensure concurrent first calls install working codecs."""
    subprocess.run(
        [
            sys.executable,
            "-c",
            """
import sys
from concurrent.futures import ThreadPoolExecutor
from miniproto.raw import functions, types

value = functions.MessagesSendMessage(peer=types.InputPeerSelf(), message="Hello", random_id=7)
assert "miniproto.tl.codec" not in sys.modules
assert "miniproto.crypto.native" not in sys.modules
with ThreadPoolExecutor(max_workers=4) as executor:
    encoded = tuple(executor.map(lambda _: value.serialize(), range(16)))
assert len(set(encoded)) == 1
assert functions.MessagesSendMessage.deserialize(encoded[0]) == value
""",
        ],
        check=True,
    )


def test_generated_wide_classes_keep_frozen_fields_and_subclass_initializers() -> None:
    """Round-trip a wide pinned class through frozen slots while preserving subclass behavior."""
    from miniproto.raw import types

    cls: Any = types.User
    value = cls(id=83, first_name="Ada", contact=True, phone="private", bot=True, bot_info_version=19)
    wire = value.serialize()
    decoded = cls.deserialize(wire)
    assert decoded == value and decoded is not value
    assert is_dataclass(value)
    assert [field.name for field in fields(value)] == [field.python_name for field in cls.TL_FIELDS]
    assert "private" not in repr(decoded)
    assert replace(decoded, id=85).id == 85
    with pytest.raises(FrozenInstanceError):
        decoded.id = 84
    with pytest.raises(TypeError):
        cls(83)
    with pytest.raises(ValueError, match="requires bot_info_version"):
        replace(decoded, bot_info_version=None).serialize()

    class CustomUser(cls):
        """Transform the decoded identifier to prove the subclass initializer ran."""

        def __init__(self, **kwargs: Any) -> None:
            """Record a new identifier while forwarding all other decoded fields.

            Args:
                **kwargs: Decoded field values supplied to this subclass.
            """
            super().__init__(**{**kwargs, "id": kwargs["id"] + 1})

    custom = CustomUser.deserialize(wire)
    assert type(custom) is CustomUser
    assert custom.id == 84 and custom.first_name == "Ada"


def test_generated_small_decoders_preserve_subclass_initializers_and_wire_overrides() -> None:
    """Keep subclass behavior in both fast and Python decoders and in nested serialization."""
    from miniproto.raw import types
    from miniproto.tl import encode_vector

    class CustomHash(types.FileHash):
        """Adjust the offset when the dataclass initializer runs."""

        def __init__(self, *, offset: int, limit: int, hash: bytes) -> None:
            """Record a shifted file offset.

            Args:
                offset: Original file offset.
                limit: File range length.
                hash: Digest bytes for this range.
            """
            super().__init__(offset=offset + 7, limit=limit, hash=hash)

    class CustomUser(types.InputUser):
        """Require the containing encoder to pass the boxing flag explicitly."""

        def _serialize(self, *, boxed: bool) -> bytes:
            """Serialize a substituted user identifier.

            Args:
                boxed: Whether to include the constructor identifier.
            """
            assert boxed
            return types.InputUser(user_id=self.user_id + 1, access_hash=self.access_hash).serialize()

    wire = types.FileHash(offset=11, limit=32, hash=b"sample").serialize()
    for data in (wire, memoryview(wire)):
        value = CustomHash.deserialize(data)
        assert type(value) is CustomHash
        assert (value.offset, value.limit, value.hash) == (18, 32, b"sample")
    user = CustomUser(user_id=5, access_hash=-2)
    expected = types.InputUser(user_id=6, access_hash=-2)
    assert encode_vector((user,) * 5, "InputUser") == encode_vector((expected,) * 5, "InputUser")


def test_pinned_classes_and_unbound_methods_stay_importable() -> None:
    """Resolve the complete pinned surface and round-trip public methods independently of instances."""
    from miniproto.raw import functions, types

    schema = parse_schema_file(ROOT / "tools" / "schema" / "schema.json")
    for entries, facade, classes in (
        (schema.constructors, types, types.ALL_TYPES),
        (schema.functions, functions, functions.ALL_FUNCTIONS),
    ):
        by_name = {entry.python_class_name: entry for entry in entries}
        assert {cls.__name__ for cls in classes} == by_name.keys()
        for cls in classes:
            entry = by_name[cls.__name__]
            assert cls is getattr(facade, entry.python_class_name) is facade.NAME_MAP[entry.name]
            assert cls.__module__ == facade.__name__
            assert is_dataclass(cls)
            assert tuple(f.name for f in fields(cls)) == tuple(f.python_name for f in iter_public_params(entry.params))
            assert pickle.loads(pickle.dumps(cls.serialize)) is cls.serialize  # noqa: S301 - generated local method
    assert get_type_hints(types.User)["id"] is int
    assert get_type_hints(functions.MessagesSendMessage)["peer"] is Any


def test_fixed_scalar_subclass_can_delegate_to_the_public_serializer() -> None:
    """Keep the internal boxed wire path independent from an overridden public method."""
    from miniproto.raw import types
    from miniproto.tl import serialize_object

    class WrappedPeer(types.InputPeerUser):
        """Forward a public override through generic TL dispatch."""

        def serialize(self) -> bytes:
            """Use the same generic serializer as a custom TL class."""
            return serialize_object(self)

    peer = WrappedPeer(user_id=-3, access_hash=17)
    assert peer.serialize() == struct.pack("<Iqq", peer.CONSTRUCTOR_ID, -3, 17)
    assert serialize_object(peer, boxed=False) == struct.pack("<qq", -3, 17)


def test_fixed_scalar_runs_keep_offsets_boundaries_and_errors(monkeypatch: pytest.MonkeyPatch) -> None:
    """Check mixed fixed-width runs on both sides of optional values and flag markers.

    Args:
        monkeypatch: Temporary registration for the generated module.
    """
    cls = _generated_flag_class(
        _parse_flag_schema(
            [
                ("a", "int"),
                ("b", "long"),
                ("flags", "#"),
                ("c", "double"),
                ("d", "int"),
                ("extra", "flags.1?long"),
                ("e", "long"),
                ("f", "double"),
            ],
            json_input=False,
        ),
        monkeypatch,
    )
    for extra in (None, -19):
        value = cls(a=-42, b=2**53, c=0.25, d=-17, extra=extra, e=-(2**60), f=7.5)
        wire = struct.pack("<IiqIdi", 0x10203040, -42, 2**53, 0 if extra is None else 2, 0.25, -17)
        if extra is not None:
            wire += struct.pack("<q", extra)
        wire += struct.pack("<qd", -(2**60), 7.5)
        assert value.serialize() == wire
        assert value._serialize(boxed=False) == wire[4:]
        assert cls._deserialize(memoryview(b"head" + wire + b"tail"), 4) == (value, len(wire) + 4)
        assert cls._deserialize(wire, 4, boxed=False) == (value, len(wire))
        for end in range(len(wire)):
            with pytest.raises(ValueError):
                cls.deserialize(wire[:end])
        for offset in (-1, 2**80):
            with pytest.raises(ValueError):
                cls._deserialize(wire, offset, boxed=False)


@pytest.mark.parametrize("trailing_flags", [True, False])
def test_generated_byte_tail_preserves_padding_and_trailing_markers(
    monkeypatch: pytest.MonkeyPatch, trailing_flags: bool
) -> None:
    """Ensure a final byte field and a byte field before a marker retain distinct wire layouts.

    Args:
        monkeypatch: Temporary registration for the generated module.
        trailing_flags: Whether the last wire word is an otherwise unused flags marker.
    """
    params = [("id", "long"), ("payload", "bytes")]
    if trailing_flags:
        params.append(("flags", "#"))
    cls = _generated_flag_class(_parse_flag_schema(params, json_input=True), monkeypatch)
    for length in (0, 1, 253, 254, 255, 256, 4096):
        payload = b"x" * length
        header = bytes([length]) if length < 254 else b"\xfe" + length.to_bytes(3, "little")
        body = header + payload
        wire = struct.pack("<Iq", 0x10203040, -2) + body + bytes(-len(body) % 4) + (bytes(4) if trailing_flags else b"")
        value = cls(id=-2, payload=memoryview(b"xx" * length)[::2])
        assert value.serialize() == wire
        assert cls.deserialize(wire) == value


def test_generation_emits_sorted_source_owned_telegram_binding_manifest(
    tmp_path: Path, outputs: GeneratedOutputs
) -> None:
    """Emit exact public Python bindings beside the generated raw surface.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    bindings_path = tmp_path / "telegram-bindings.json"

    assert bindings_path in outputs.files
    manifest = json.loads(outputs.files[bindings_path])
    assert manifest["schema_version"] == 1
    assert manifest["layer"] == FIXTURE_LAYER
    assert manifest["declarations"] == sorted(
        manifest["declarations"],
        key=lambda record: (record["kind"], record["qualified_name"], record["constructor_id"]),
    )
    assert {
        "kind": "function",
        "qualified_name": "help.getConfig",
        "constructor_id": "0xc4f9186b",
        "python_module": "miniproto.raw.functions",
        "python_name": "HelpGetConfig",
        "python_import": "from miniproto.raw.functions import HelpGetConfig",
        "public_access": "miniproto.raw.functions.HelpGetConfig",
    } in manifest["declarations"]
    assert {
        "code": 420,
        "name": "FLOOD_WAIT_%d",
        "python_module": "miniproto.errors",
        "python_name": "FloodWaitError",
        "python_import": "from miniproto.errors import FloodWaitError",
        "public_access": "miniproto.errors.FloodWaitError",
    } in manifest["errors"]


def test_generation_does_not_own_handwritten_raw_api_docs(tmp_path: Path, outputs: GeneratedOutputs) -> None:
    """Exclude handwritten raw API Markdown from generated outputs.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """

    assert all(path.name != "raw-api.md" for path in outputs.files)


def test_stale_generation_ignores_legacy_handwritten_docs_manifest_entry(
    tmp_path: Path, outputs: GeneratedOutputs
) -> None:
    """Treat only the retired handwritten-doc manifest entry as migration-compatible.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    metadata_path = tmp_path / "schema-metadata.json"
    write_outputs(outputs)
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    metadata["generated_file_manifest"].append("docs/raw-api.md")
    metadata_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    assert metadata_path not in stale_outputs(outputs)


def test_generation_emits_public_type_stubs_and_manifest_entries(tmp_path: Path, outputs: GeneratedOutputs) -> None:
    """Emit public type stubs and retain their generated manifest entries.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """

    generated_types = outputs.files[tmp_path / "raw" / "types.pyi"]
    generated_functions = outputs.files[tmp_path / "raw" / "functions.pyi"]
    metadata = json.loads(outputs.files[tmp_path / "schema-metadata.json"])
    assert "class BoolTrue(TLConstructor):" in generated_types
    assert "def __init__(self) -> None: ..." in generated_types
    assert "self_: bool = ..." in generated_types
    assert "first_name: str | None = ..." in generated_types
    assert "class MessagesSendMessage(TLRequest):" in generated_functions
    assert "entities: tuple[Any, ...] | None = ..." in generated_functions
    assert "class help:" in generated_functions
    assert "GetConfig = HelpGetConfig" in generated_functions
    assert "src/miniproto/raw/types.pyi" in metadata["generated_file_manifest"]
    assert "src/miniproto/raw/functions.pyi" in metadata["generated_file_manifest"]


def test_generation_reports_and_removes_only_owned_stale_shards(tmp_path: Path, outputs: GeneratedOutputs) -> None:
    """Remove header-marked obsolete shards while preserving handwritten neighbors.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    write_outputs(outputs)
    stale_shard = tmp_path / "raw" / "_types_shards" / "bucket_00.py"
    stale_shard.write_text("# Generated by tools/schema/generate.py; do not edit by hand.\n", encoding="utf-8")
    unowned_file = tmp_path / "raw" / "_types_shards" / "notes.py"
    unowned_file.write_text("# maintained by hand\n", encoding="utf-8")

    assert stale_shard in stale_outputs(outputs)
    assert unowned_file not in stale_outputs(outputs)
    write_outputs(outputs)
    assert not stale_shard.exists()
    assert unowned_file.exists()


def test_generation_is_deterministic_for_real_schema_slice(rendered_slice: tuple[Path, GeneratedOutputs]) -> None:
    root, first = rendered_slice
    second = _render_fixture(FIXTURE, _fixture_metadata_path(root), root / "errors.json", root / "raw")
    assert first == second


def test_generation_refreshes_rust_fast_path_schema_pins_without_changing_reviewed_selection(tmp_path: Path) -> None:
    """Refresh derived manifest pins while preserving the reviewed fast-path selection.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    schema_path = ROOT / "tools" / "schema" / "schema.json"
    metadata = json.loads(METADATA.read_text(encoding="utf-8"))
    reviewed_manifest = json.loads((ROOT / "tools" / "schema" / "rust-fast-paths.json").read_text(encoding="utf-8"))
    stale_manifest = dict(reviewed_manifest)
    stale_manifest["schema_layer"] = 0
    stale_manifest["schema_json_sha256"] = "0" * 64
    manifest_path = tmp_path / "rust-fast-paths.json"
    manifest_path.write_text(json.dumps(stale_manifest, indent=2) + "\n", encoding="utf-8")

    refreshed_manifest = json.loads(
        rust_fast.render_fast_manifest(manifest_path, schema_path, metadata["schema_layer"])
    )
    assert refreshed_manifest["schema_layer"] == metadata["schema_layer"]
    assert refreshed_manifest["schema_json_sha256"] == hashlib.sha256(schema_path.read_bytes()).hexdigest()
    assert refreshed_manifest["api"] == reviewed_manifest["api"]
    assert refreshed_manifest["mtproto"] == reviewed_manifest["mtproto"]


def test_published_bindings_cover_every_pinned_declaration_and_error() -> None:
    """Cross-check the published API inventory against its independent TL and error inputs."""
    schema = parse_schema_file(SCHEMA)
    errors = json.loads(ERRORS.read_text(encoding="utf-8"))["errors"]
    bindings = json.loads(BINDINGS.read_text(encoding="utf-8"))
    assert sorted(
        (row["kind"], row["qualified_name"], int(row["constructor_id"], 16)) for row in bindings["declarations"]
    ) == sorted(
        (kind, entry.name, entry.constructor_id)
        for kind, entries in (("type", schema.constructors), ("function", schema.functions))
        for entry in entries
    )
    assert sorted((row["code"], row["name"]) for row in bindings["errors"]) == sorted(
        (int(code), name) for code, names in errors.items() for name in names
    )


def test_generation_preserves_tdlib_prefix_aliases_in_bindings_and_decodes_to_canonical_function(
    tmp_path: Path,
) -> None:
    """Preserve TDLib prefix aliases while decoding by canonical constructor ID.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    outputs = _render_fixture(
        ROOT / "tests" / "fixtures" / "schema" / "tdlib-layer228-slice.tl",
        _fixture_metadata_path(tmp_path, layer=TDLIB_FIXTURE_LAYER),
        ERRORS,
        tmp_path / "raw",
    )
    namespace: dict[str, object] = {}
    exec(  # noqa: S102 - validates generated registry source in an isolated namespace.
        compile(outputs.files[tmp_path / "raw" / "_registry.py"], str(tmp_path / "raw" / "_registry.py"), "exec"),
        namespace,
    )

    function_specs = namespace["FUNCTION_SPECS"]
    function_constructors = namespace["FUNCTION_CONSTRUCTORS"]

    assert isinstance(function_specs, dict)
    assert _is_constructor_registry(function_constructors)
    assert "InvokeWithReCaptchaPrefix" in function_specs
    assert "InvokeWithReCaptcha" in function_specs
    assert function_constructors[0xADBB0F94] == "InvokeWithReCaptcha"
    entries = parse_schema_file(ROOT / "tests" / "fixtures" / "schema" / "tdlib-layer228-slice.tl").functions
    assert generate._constructor_names(tuple(reversed(entries))) == function_constructors
    bindings_path = tmp_path / "telegram-bindings.json"
    assert bindings_path in outputs.files
    declarations = json.loads(outputs.files[bindings_path])["declarations"]
    aliases = [
        item
        for item in declarations
        if item["constructor_id"] == "0xadbb0f94"
        and item["qualified_name"] in {"invokeWithReCaptchaPrefix", "invokeWithReCaptcha"}
    ]
    assert aliases == [
        {
            "kind": "function",
            "qualified_name": "invokeWithReCaptcha",
            "constructor_id": "0xadbb0f94",
            "python_module": "miniproto.raw.functions",
            "python_name": "InvokeWithReCaptcha",
            "python_import": "from miniproto.raw.functions import InvokeWithReCaptcha",
            "public_access": "miniproto.raw.functions.InvokeWithReCaptcha",
        },
        {
            "kind": "function",
            "qualified_name": "invokeWithReCaptchaPrefix",
            "constructor_id": "0xadbb0f94",
            "python_module": "miniproto.raw.functions",
            "python_name": "InvokeWithReCaptchaPrefix",
            "python_import": "from miniproto.raw.functions import InvokeWithReCaptchaPrefix",
            "public_access": "miniproto.raw.functions.InvokeWithReCaptchaPrefix",
        },
    ]


def test_stale_generation_detection_reports_modified_output(tmp_path: Path, outputs: GeneratedOutputs) -> None:
    """Report a manually modified generated output as stale.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    write_outputs(outputs)
    types_path = tmp_path / "raw" / "types.py"
    types_path.write_text(types_path.read_text(encoding="utf-8") + "\n# stale\n", encoding="utf-8")
    assert types_path in stale_outputs(outputs)


def test_generation_accepts_json_schema_and_preserves_upstream_layer_metadata(tmp_path: Path) -> None:
    """Preserve pinned provenance when rendering an equivalent JSON schema.

    Args:
        tmp_path: Isolated filesystem root supplied by pytest.
    """
    schema_path = tmp_path / "schema.json"
    schema_path.write_text(
        """{
  "constructors": [
    {"id": "-1720552011", "predicate": "boolTrue", "params": [], "type": "Bool"}
  ],
  "methods": [
    {"id": "3304659051", "method": "help.getConfig", "params": [], "type": "Config"}
  ]
}
""",
        encoding="utf-8",
    )
    errors_path = tmp_path / "rpc-errors.json"
    errors_path.write_text(
        """{
  "errors": {"420": {"FLOOD_WAIT_%d": []}},
  "descriptions": {"FLOOD_WAIT_%d": "Please wait %d seconds before repeating the action."},
  "layer": 227
}
""",
        encoding="utf-8",
    )
    metadata_path = tmp_path / "schema-metadata.json"
    metadata_path.write_text(
        """{
  "canonical_source": "tdlib",
  "changelog_latest_layer": 225,
  "documentation_merge_precedence": ["tdlib", "tdesktop", "core_json"],
  "fetch_date": "2026-07-08",
  "layer_source_url": "https://raw.githubusercontent.com/telegramdesktop/tdesktop/refs/heads/dev/Telegram/SourceFiles/mtproto/scheme/api.tl",
  "schema_layer": 223,
  "schema_source_url": "https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl",
  "schema_tl_sha256": "tl-sha",
  "schema_tl_source_kind": "tdlib_verbatim",
  "source_note": "TDLib is canonical; Telegram Desktop supplies the validated layer.",
  "source_url": "https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl",
  "source_comparison_summary": {
    "tdlib_vs_tdesktop": {
      "changed_count": 0,
      "overlap_count": 2,
      "tdesktop_only": ["null"],
      "tdlib_only": ["invokeWithReCaptchaPrefix"]
    },
    "tdlib_vs_core": {
      "changed_count": 1,
      "core_only_count": 1,
      "overlap_count": 1,
      "tdlib_only_count": 1
    }
  },
  "sources": {"tdlib": {"declaration_count": 2}}
}
""",
        encoding="utf-8",
    )

    input_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    input_errors = json.loads(errors_path.read_text(encoding="utf-8"))
    outputs = _render_fixture(schema_path, metadata_path, errors_path, tmp_path / "raw")
    metadata = json.loads(outputs.files[metadata_path])

    assert metadata["layer"] == input_metadata["schema_layer"]
    assert metadata["schema_layer"] == input_metadata["schema_layer"]
    assert metadata["schema_format"] == "json"
    assert metadata["canonical_source"] == "tdlib"
    assert metadata["source_url"].endswith("td/generate/scheme/telegram_api.tl")
    assert metadata["layer_source_url"].endswith("Telegram/SourceFiles/mtproto/scheme/api.tl")
    assert metadata["documentation_merge_precedence"] == ["tdlib", "tdesktop", "core_json"]
    assert metadata["sources"] == {"tdlib": {"declaration_count": 2}}
    assert metadata["rpc_error_layer"] == input_errors["layer"]
    assert metadata["rpc_error_download_url"] == "https://core.telegram.org/api/errors.json"
    assert metadata["changelog_latest_layer"] == input_metadata["changelog_latest_layer"]
    assert metadata["schema_tl_source_kind"] == "tdlib_verbatim"
    assert metadata["source_comparison_summary"]["tdlib_vs_tdesktop"]["tdesktop_only"] == ["null"]


def _named_schema_data(name: str, *, method: bool = False) -> dict[str, object]:
    return {
        "methods" if method else "constructors": [
            {"id": "1", "method" if method else "predicate": name, "params": [], "type": "Object"}
        ]
    }


@pytest.mark.parametrize("method", [False, True])
@pytest.mark.parametrize("formatter_available", [False, True])
@pytest.mark.parametrize("name", ["Payload[T:Any(0)]", "scope\nprint(0)\nalias.item"])
def test_cli_rejects_names_before_rendering_or_writing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str, method: bool, formatter_available: bool
) -> None:
    schema_path = tmp_path / "schema.json"
    schema_path.write_text(json.dumps(_named_schema_data(name, method=method)), encoding="utf-8")
    existing_path = tmp_path / "raw" / "_types_shards" / "bucket_00.py"
    existing_path.parent.mkdir(parents=True)
    existing_path.write_text(
        "# Generated by tools/schema/generate.py\n# Preserve this existing output\n", encoding="utf-8"
    )
    original_files = {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()}

    def format_python(_path: Path, content: str) -> str:
        if not formatter_available:
            return content
        pytest.fail("Invalid schema names reached the formatter")

    monkeypatch.setattr(generate, "_format_python", format_python)
    with pytest.raises(TLSchemaParseError, match="invalid declaration name"):
        generate.main(
            [
                "--schema",
                str(schema_path),
                "--metadata",
                str(tmp_path / "metadata.json"),
                "--errors",
                str(tmp_path / "errors.json"),
                "--raw-dir",
                str(tmp_path / "raw"),
                "--telegram-bindings",
                str(tmp_path / "bindings.json"),
                "--rust-fast-manifest",
                str(tmp_path / "fast.json"),
                "--generated-rust",
                str(tmp_path / "generated.rs"),
                "--fast-metadata",
                str(tmp_path / "fast.py"),
            ]
        )

    assert {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()} == original_files


def test_valid_names_keep_text_json_bindings_and_safe_ast_without_ruff(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    data = {
        "constructors": [
            {
                "id": "1",
                "predicate": "custom.deep.item_name",
                "params": [{"name": "from", "type": "int"}, {"name": "self", "type": "int"}],
                "type": "Object",
            },
            {"id": "2", "predicate": "true", "params": [], "type": "Bool"},
            {"id": "3", "predicate": "custom.deep.true", "params": [], "type": "Bool"},
        ],
        "methods": [{"id": "4", "method": "custom.deep.getHTTP2", "params": [], "type": "Object"}],
    }
    text = "custom.deep.item_name#00000001 from:int self:int = Object;\ntrue#00000002 = Bool;\ncustom.deep.true#00000003 = Bool;\n---functions---\ncustom.deep.getHTTP2#00000004 = Object;\n"
    json_schema = parse_schema_json(data)
    text_schema = parse_schema(text)
    expected_classes = ["CustomDeepItemName", "TrueValue", "CustomDeepTrue", "CustomDeepGetHTTP2"]
    assert [entry.python_class_name for entry in json_schema.entries] == expected_classes
    assert [entry.python_class_name for entry in text_schema.entries] == expected_classes
    assert [field.python_name for field in json_schema.entries[0].params] == ["from_", "self_"]
    assert [field.python_name for field in text_schema.entries[0].params] == ["from_", "self_"]

    def unavailable_ruff(*_args: object, **_kwargs: object) -> None:
        raise FileNotFoundError("Ruff is unavailable")

    monkeypatch.setattr(generate.subprocess, "run", unavailable_ruff)
    schema_path = tmp_path / "schema.json"
    schema_path.write_text(json.dumps(data), encoding="utf-8")
    metadata_path = tmp_path / "metadata.json"
    metadata_path.write_text('{"layer": 1}', encoding="utf-8")
    raw_dir = tmp_path / "raw"
    outputs = generate.render_outputs(schema_path, metadata_path, ROOT / "tools/schema/rpc-errors.json", raw_dir)
    collection_names: set[str] = set()
    for path, content in outputs.files.items():
        if path.suffix not in {".py", ".pyi"}:
            continue
        tree = ast.parse(content, filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                assert node.name.isidentifier() and not keyword.iskeyword(node.name)
                assert node.type_params == []
        if path.parent.name in {"_types_shards", "_function_shards"}:
            shard = _load_shard(content, monkeypatch)
            classes = shard.ALL_TYPES if path.parent.name == "_types_shards" else shard.ALL_FUNCTIONS
            collection_names.update(cls.__name__ for cls in classes)
    assert collection_names == set(expected_classes)
    facade = ast.parse(outputs.files[raw_dir / "types.py"])
    namespace_assignment = next(node for node in facade.body if isinstance(node, ast.Assign))
    assert [target.id for target in namespace_assignment.targets if isinstance(target, ast.Name)] == ["custom_deep"]
    stub = ast.parse(outputs.files[raw_dir / "types.pyi"])
    namespace_class = next(node for node in stub.body if isinstance(node, ast.ClassDef) and node.name == "custom_deep")
    aliases = {
        node.targets[0].id: node.value.id
        for node in namespace_class.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and isinstance(node.value, ast.Name)
    }
    assert aliases == {"ItemName": "CustomDeepItemName", "TrueValue": "CustomDeepTrue"}
    generate.write_outputs(outputs)
    assert generate.stale_outputs(outputs) == ()


@pytest.mark.parametrize("suffix", [".py", ".pyi"])
def test_writer_compiles_all_python_before_any_changes(tmp_path: Path, suffix: str) -> None:
    stale_path = tmp_path / "shards" / "old.py"
    stale_path.parent.mkdir()
    stale_source = "# Generated by tools/schema/generate.py\n# Keep until every replacement passes validation\n"
    stale_path.write_text(stale_source, encoding="utf-8")
    new_path = tmp_path / "first.py"
    invalid_path = tmp_path / f"invalid{suffix}"
    outputs = generate.GeneratedOutputs(
        files={new_path: "value = 1\n", invalid_path: "return 1\n"}, owned_directories=(stale_path.parent,)
    )

    with pytest.raises(SyntaxError):
        generate.write_outputs(outputs)

    assert not new_path.exists()
    assert not invalid_path.exists()
    assert stale_path.read_text(encoding="utf-8") == stale_source


def _flag_schema_data(params: list[tuple[str, str]], *, method: bool = False) -> dict[str, object]:
    return {
        "methods" if method else "constructors": [
            {
                "id": str(0x10203040),
                "method" if method else "predicate": "sample",
                "params": [{"name": name, "type": type_name} for name, type_name in params],
                "type": "Sample",
            }
        ]
    }


def _parse_flag_schema(params: list[tuple[str, str]], *, json_input: bool, method: bool = False) -> TLSchema:
    if json_input:
        return parse_schema_json(_flag_schema_data(params, method=method))
    declaration = "sample#10203040 " + " ".join(f"{name}:{type_name}" for name, type_name in params) + " = Sample;\n"
    return parse_schema(("---functions---\n" if method else "") + declaration)


@pytest.mark.parametrize("true_flag", [False, True])
def test_python_renderer_revalidates_tampered_models_before_mask_construction(true_flag: bool) -> None:
    schema = _parse_flag_schema(
        [("flags", "#"), ("value", f"flags.0?{'true' if true_flag else 'int'}")], json_input=False
    )
    field = schema.entries[0].params[1]
    object.__setattr__(field, "flag_index", 32)
    with pytest.raises(TLSchemaParseError, match=r"flag index.*0 through 31"):
        generate._render_entries_module(schema.entries, module_kind="types", fast_directions={})
    with pytest.raises(TLSchemaParseError, match=r"flag index.*0 through 31"):
        generate._codec_methods((field,), (), fast_directions=frozenset())
    with pytest.raises(TLSchemaParseError, match=r"flag index.*0 through 31"):
        rust_fast._api_fields(schema.entries[0])


def test_native_renderer_revalidates_tampered_field_descriptors() -> None:
    field = rust_fast.FastField("value", "value", "true", "true", 0, flag_group=0, flag_index=0)
    object.__setattr__(field, "flag_index", 32)
    entry = rust_fast.FastEntry(
        "api", "type", "sample", "Sample", 0x10203040, frozenset({"encode", "decode"}), (field,)
    )
    with pytest.raises(TLSchemaParseError, match=r"flag index.*0 through 31"):
        rust_fast.render_rust((entry,), 1, "0" * 64)


@pytest.mark.parametrize("json_input", [False, True])
def test_generation_rejects_invalid_schema_before_formatting_or_writing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, json_input: bool
) -> None:
    schema_path = tmp_path / ("schema.json" if json_input else "schema.tl")
    params = [("flags", "#"), ("value", "flags.1000000000?true")]
    content = (
        json.dumps(_flag_schema_data(params))
        if json_input
        else "sample#10203040 flags:# value:flags.1000000000?true = Sample;\n"
    )
    schema_path.write_text(content, encoding="utf-8")
    existing_path = tmp_path / "raw" / "_types_shards" / "bucket_00.py"
    existing_path.parent.mkdir(parents=True)
    existing_path.write_text("# Existing output\n", encoding="utf-8")
    before = {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()}

    def unexpected_render(*_args: object, **_kwargs: object) -> None:
        pytest.fail("Invalid flag index reached output rendering")

    monkeypatch.setattr(generate, "_render_shards", unexpected_render)
    monkeypatch.setattr(generate, "_format_python", unexpected_render)
    with pytest.raises(TLSchemaParseError, match=r"flag index.*0 through 31"):
        generate.render_outputs(schema_path, tmp_path / "metadata.json", tmp_path / "errors.json", tmp_path / "raw")
    assert {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()} == before


def _generated_flag_class(schema: TLSchema, monkeypatch: pytest.MonkeyPatch) -> Any:
    content = generate._render_entries_module(schema.entries, module_kind="types", fast_directions={})
    return _load_shard(content, monkeypatch).Sample


@pytest.mark.parametrize("json_input", [False, True])
@pytest.mark.parametrize("index,word", [(0, "01000000"), (30, "00000040"), (31, "00000080")])
@pytest.mark.parametrize("true_flag", [False, True])
def test_generated_boundary_bits_match_independent_wire_bytes(
    monkeypatch: pytest.MonkeyPatch, json_input: bool, index: int, word: str, true_flag: bool
) -> None:
    schema = _parse_flag_schema(
        [("flags", "#"), ("value", f"flags.{index}?{'true' if true_flag else 'int'}")], json_input=json_input
    )
    cls = _generated_flag_class(schema, monkeypatch)
    present = cls(value=True if true_flag else -9)
    expected = bytes.fromhex("40302010" + word + ("" if true_flag else "f7ffffff"))
    assert present.serialize() == expected
    assert cls.deserialize(expected) == present
    absent = cls(value=False if true_flag else None)
    assert absent.serialize() == bytes.fromhex("4030201000000000")
    assert cls.deserialize(bytes.fromhex("4030201000000000")) == absent


def test_multiple_flags_words_keep_independent_bit31_values(monkeypatch: pytest.MonkeyPatch) -> None:
    schema = _parse_flag_schema(
        [
            ("flags", "#"),
            ("low", "flags.0?int"),
            ("high", "flags.31?true"),
            ("flags2", "#"),
            ("upper", "flags2.31?int"),
        ],
        json_input=True,
    )
    cls = _generated_flag_class(schema, monkeypatch)
    expected = bytes.fromhex("40302010 01000080 07000000 00000080 f7ffffff")
    value = cls(low=7, high=True, upper=-9)
    assert value.serialize() == expected
    assert cls.deserialize(expected) == value
    upper_absent = bytes.fromhex("40302010 01000080 07000000 00000000")
    assert replace(value, upper=None).serialize() == upper_absent
    assert cls.deserialize(upper_absent) == replace(value, upper=None)


INJECTION = 'probe", encode: false, decode: false, value_count: 99, fields: &[] }, FastConstructorSpec { constructor_id: 999, name: "extra'


def _manifest_fixture(tmp_path: Path) -> tuple[Path, Path, dict[str, Any]]:
    schema_path = tmp_path / "schema.json"
    schema_path.write_text('{"constructors": [], "methods": []}', encoding="utf-8")
    manifest = {
        "version": 1,
        "schema_layer": 1,
        "schema_json_sha256": hashlib.sha256(schema_path.read_bytes()).hexdigest(),
        "mtproto": [
            {
                "name": f"service_{index}",
                "constructor_id": hex(0x12340000 + index),
                "python_type": f"Service{index}",
                "fields": [{"name": f"value_{field}", "type": "int"} for field in range(index % 3)],
                "directions": [["encode"], ["decode"], ["encode", "decode"]][index % 3],
            }
            for index in range(30)
        ],
    }
    return schema_path, tmp_path / "fast.json", manifest


@pytest.mark.parametrize(
    "name",
    [
        None,
        17,
        True,
        "",
        'service"',
        "service'",
        "service\\",
        "service\n",
        "service\r",
        "service\x00",
        "caf\u00e9",
        "\ud800",
        ".service",
        "service.",
        "scope..service",
        "7service",
        INJECTION,
    ],
)
def test_manifest_rejects_invalid_service_names(tmp_path: Path, name: object) -> None:
    schema_path, manifest_path, manifest = _manifest_fixture(tmp_path)
    manifest["mtproto"][-1]["name"] = name
    with pytest.raises(ValueError, match="invalid Rust TL fast-path service name"):
        load_fast_entries(
            manifest_path, schema_path, 1, parse_schema_file(schema_path), manifest_text=json.dumps(manifest)
        )


@pytest.mark.parametrize("formatter_available", [False, True])
def test_cli_rejects_injection_before_formatting_or_writing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, formatter_available: bool
) -> None:
    schema_path, manifest_path, manifest = _manifest_fixture(tmp_path)
    manifest["mtproto"][-1]["name"] = INJECTION
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    metadata_path = tmp_path / "metadata.json"
    metadata_path.write_text('{"schema_layer": 1}', encoding="utf-8")
    (tmp_path / "errors.json").write_text('{"errors": {}}', encoding="utf-8")
    output_path = tmp_path / "generated.rs"
    output_path.write_text("// Keep existing output\n", encoding="utf-8")
    original_files = {path: path.read_bytes() for path in tmp_path.iterdir()}

    def format_rust(_path: Path, content: str) -> str:
        if not formatter_available:
            return content
        pytest.fail("Invalid service names reached the Rust formatter")

    monkeypatch.setattr(generate, "_format_rust", format_rust)
    monkeypatch.setattr(generate, "_format_python", lambda _path, content: content)
    with pytest.raises(ValueError, match="invalid Rust TL fast-path service name"):
        generate.main(
            [
                "--schema",
                str(schema_path),
                "--metadata",
                str(metadata_path),
                "--errors",
                str(tmp_path / "errors.json"),
                "--raw-dir",
                str(tmp_path / "raw"),
                "--telegram-bindings",
                str(tmp_path / "bindings.json"),
                "--rust-fast-manifest",
                str(manifest_path),
                "--generated-rust",
                str(output_path),
                "--fast-metadata",
                str(tmp_path / "fast.py"),
            ]
        )
    assert {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()} == original_files


def test_supported_service_names_and_reviewed_manifest_remain_accepted(tmp_path: Path) -> None:
    schema_path, manifest_path, manifest = _manifest_fixture(tmp_path)
    manifest["mtproto"][-1]["name"] = "custom.deep._Service9"
    entries = load_fast_entries(
        manifest_path, schema_path, 1, parse_schema_file(schema_path), manifest_text=json.dumps(manifest)
    )
    assert entries[-1].name == "custom.deep._Service9"
    schema_path = ROOT / "tools/schema/schema.json"
    manifest_path = ROOT / "tools/schema/rust-fast-paths.json"
    reviewed = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = load_fast_entries(manifest_path, schema_path, reviewed["schema_layer"], parse_schema_file(schema_path))
    assert [entry.name for entry in entries] == [item["name"] for item in reviewed["api"] + reviewed["mtproto"]]


def _compile_descriptor_assertions(tmp_path: Path, rustc: str, source: str, entries: tuple[FastEntry, ...]) -> None:
    """Ask Rust to compare actual descriptor values with independent UTF-8 byte arrays."""
    declarations = """
#![allow(dead_code)]
mod tl {
    pub(crate) enum FastWireType { Int }
    pub(crate) enum FastFieldSpec { Value { value: usize, wire_type: FastWireType } }
    pub(crate) struct FastConstructorSpec {
        pub(crate) constructor_id: u32,
        pub(crate) name: &'static str,
        pub(crate) encode: bool,
        pub(crate) decode: bool,
        pub(crate) value_count: usize,
        pub(crate) fields: &'static [FastFieldSpec],
    }
}
mod generated_tl {
"""
    assertions = [f"assert!(generated_tl::FAST_CONSTRUCTORS.len() == {len(entries)});"]
    for index, entry in enumerate(entries):
        expected_bytes = ", ".join(str(byte) for byte in entry.name.encode("utf-8"))
        assertions.extend(
            [
                f"let spec = &generated_tl::FAST_CONSTRUCTORS[{index}];",
                f"assert!(spec.constructor_id == {entry.constructor_id});",
                f"assert!(spec.encode == {str('encode' in entry.directions).lower()});",
                f"assert!(spec.decode == {str('decode' in entry.directions).lower()});",
                f"assert!(spec.value_count == {index % 3});",
                f"assert!(spec.fields.len() == {index % 3});",
                f"let expected: &[u8] = &[{expected_bytes}];",
                "let actual = spec.name.as_bytes();",
                "assert!(actual.len() == expected.len());",
                "let mut byte = 0;",
                "while byte < expected.len() { assert!(actual[byte] == expected[byte]); byte += 1; }",
            ]
        )
    source_path = tmp_path / "literal_check.rs"
    source_path.write_text(
        declarations + source + "}\nconst _: () = {\n" + "\n".join(assertions) + "\n};\n", encoding="utf-8"
    )
    result = subprocess.run(  # noqa: S603 - compile only the isolated fixture and harmless descriptor text
        [
            rustc,
            "--edition",
            "2024",
            "--crate-type",
            "lib",
            "--emit",
            "metadata",
            str(source_path),
            "-o",
            str(tmp_path / "literal_check.rmeta"),
        ],
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("formatter_available", [False, True])
@pytest.mark.parametrize("escape_characters", [False, True])
def test_rust_compiler_preserves_literal_values_and_descriptor_shape(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, formatter_available: bool, escape_characters: bool
) -> None:
    rustc = shutil.which("rustc")
    if rustc is None:
        pytest.skip("Rust compiler is unavailable")
    rustfmt = shutil.which("rustfmt")
    if formatter_available and rustfmt is None:
        pytest.skip("Rust formatter is unavailable")
    schema_path, manifest_path, manifest = _manifest_fixture(tmp_path)
    entries = load_fast_entries(
        manifest_path, schema_path, 1, parse_schema_file(schema_path), manifest_text=json.dumps(manifest)
    )
    names = [
        "",
        "apostrophe'",
        'double"quote',
        "both'\"\\n\\u{41}\\",
        "control\n\r\t\x00\x08\x0c\x1f\x7f",
        "unicode\u0085\u00e9\u2028\ud7ff\ue000\U0001f680\U0010ffff",
    ]
    if escape_characters:
        entries = tuple(
            replace(entry, name=names[index]) if index < len(names) else entry for index, entry in enumerate(entries)
        )
    entries = (*entries[:-1], replace(entries[-1], name=INJECTION))
    source = render_rust(entries, 1, "0" * 64)
    if formatter_available:
        assert rustfmt is not None
        formatted = subprocess.run(  # noqa: S603 - format the isolated harmless generated fixture
            [rustfmt, "--emit", "stdout", "--edition", "2024"],
            input=source,
            capture_output=True,
            text=True,
            check=False,
            timeout=30,
        )
        assert formatted.returncode == 0, formatted.stderr
        source = formatted.stdout
    else:
        monkeypatch.setattr(generate.shutil, "which", lambda _name: None)
        source = generate._format_rust(tmp_path / "generated.rs", source)
    _compile_descriptor_assertions(tmp_path, rustc, source, entries)


@pytest.mark.parametrize("surrogate", ["\ud800", "\udfff"])
def test_renderer_rejects_non_scalar_unicode(tmp_path: Path, surrogate: str) -> None:
    schema_path, manifest_path, manifest = _manifest_fixture(tmp_path)
    entries = load_fast_entries(
        manifest_path, schema_path, 1, parse_schema_file(schema_path), manifest_text=json.dumps(manifest)
    )
    with pytest.raises(ValueError, match="surrogate"):
        render_rust((replace(entries[0], name=surrogate),), 1, "0" * 64)
