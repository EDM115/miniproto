"""Static TL schema pinning, parsing and Python/Rust artifact generation kept outside the runtime import path."""

GENERATOR_VERSION = "6"
GENERATED_FILE_MANIFEST = (
    "src/miniproto/raw/base.py",
    "src/miniproto/raw/types.py",
    "src/miniproto/raw/types.pyi",
    "src/miniproto/raw/functions.py",
    "src/miniproto/raw/functions.pyi",
    "src/miniproto/raw/_registry.py",
    "src/miniproto/raw/_file_references.py",
    "src/miniproto/raw/_types_shards/*.py",
    "src/miniproto/raw/_function_shards/*.py",
    "src/miniproto/raw/errors.py",
    "src/miniproto/raw/_error_index.py",
    "tools/schema/telegram-bindings.json",
    "src/miniproto/tl/fast_metadata.py",
    "rust/miniproto/src/generated_tl.rs",
)
