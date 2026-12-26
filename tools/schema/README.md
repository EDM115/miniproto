# Schema Tooling

Miniproto supports Telegram layer 238. TDLib supplies the declarations and layer at the same immutable revision. Telegram Desktop currently reports layer 237, and the core RPC error catalog reports layer 227.

## Pinned Inputs

- `tools/schema/schema.tl` is the verbatim TDLib schema. The updater resolves the last change to [telegram_api.tl](https://github.com/tdlib/td/blob/master/td/generate/scheme/telegram_api.tl) on master and reads both the schema and [Version.h](https://github.com/tdlib/td/blob/master/td/telegram/Version.h) at that revision. The header defines the canonical `MTPROTO_LAYER`.
- `tools/schema/schema.json` is the deterministic normalized model derived from the canonical TDLib TL declarations. Generated Python code and later schema consumers read this model.
- `tools/schema/schema-tdesktop.tl` is the verbatim Telegram Desktop schema fetched from <https://raw.githubusercontent.com/telegramdesktop/tdesktop/refs/heads/dev/Telegram/SourceFiles/mtproto/scheme/api.tl>. Its strict final `// LAYER N` comment identifies the independent comparison layer.
- `tools/schema/schema-core.json` is the verbatim core schema JSON fetched from <https://core.telegram.org/schema/json>.
- `tools/schema/schema-core.tl` is the TL block extracted from <https://core.telegram.org/schema> or a deterministic JSON-derived mirror when the page exposes no valid raw block.
- `tools/schema/rpc-errors.json` is the verbatim error database fetched from <https://core.telegram.org/api/errors.json>.
- `tools/schema/schema-source-diff.json` is the deterministic declaration-level TDLib/Desktop/core comparison.
- `tools/schema/schema-metadata.json` records the validated layer, canonical and supporting roles, documentation precedence, every source URL/hash/byte and declaration count, normalized-output hashes, generator version, generated manifest, RPC error provenance and a compact source-comparison summary.

Core schema inputs enrich missing descriptions and expose drift; they never replace TDLib constructor IDs, flags, parameters, result types or declarations. Descriptions merge by qualified declaration and parameter name in this order: TDLib comments, Telegram Desktop comments, then core JSON descriptions. RPC error definitions and method mappings continue to come from the independently versioned core error database.

## Safety Rules

The updater fetches every allowlisted source into memory, decodes, parses, compares and validates the complete snapshot before replacing any pin. Telegram Desktop must contain exactly one positive `// LAYER N` marker at end of file. When both layers agree, overlapping declarations must have the same kind, constructor ID, result, parameters, flags and generic structure. When the layers differ, each difference is recorded for review and TDLib still determines the wire format and advertised layer. Unknown constructor-ID-free declarations, malformed structured comments, unexpected duplicate IDs and partial/invalid sources abort before pinned files change.

Core schema and layer HTML end with a server-render timing comment whose value changes on every request. Source metadata removes only that exact trailing `<!-- page generated in …ms -->` comment before computing the recorded byte count and SHA-256; the extracted TL block, changelog layer values and all other page bytes remain strict. This prevents timing noise from masquerading as schema drift.

TDLib intentionally contains four prefix/canonical function pairs that share constructor IDs. Only those exact official pairs are accepted; constructor-ID decoding resolves to the canonical function while both named request classes remain available.

## Check Upstream Without Updating Pins

```pwsh
uv run poe schema-update --check-upstream --report .tmp/schema-upstream-report.json
```

This network-dependent command fetches and validates every upstream source, writes a machine-readable comparison artifact outside the pinned input directory, reports each stale pin and exits non-zero without modifying pinned schema files. `.github/workflows/schema-upstream.yml` runs it on a schedule and through manual dispatch. Pull-request CI deliberately remains offline.

## Update And Review Sequence

```pwsh
uv run poe schema-update --report .tmp/schema-upstream-report.json
uv run poe schema-generate
uv run poe schema-generate --check
uv run pytest tests/tooling/test_schema_parser.py tests/tooling/test_schema_update.py tests/tooling/test_schema_generation.py tests/test_tl_codec.py tests/test_invoke.py
```

Review `tools/schema/schema-source-diff.json`, `tools/schema/schema-metadata.json`, the generated raw API code diff and the focused test results before accepting an update. Layer 238 adds 35 constructors and 28 methods over the previous pin. The three changed declarations shared with Telegram Desktop layer 237 are `authorization`, `updateChannelTooLong` and `walletStakingInfo`. No Desktop-only declarations are added to the generated API.

## Generate

```pwsh
uv run poe schema-generate
```

This rewrites `src/miniproto/raw/base.py`, lazy type/function facades and stubs, registry and implementation shards, RPC error mappings and generator-owned metadata from the pinned inputs. It also removes stale generator-owned shards. Run `uv run poe docs` to regenerate the Telegram reference and its schema provenance from those inputs.

## Deterministic Offline Stale Check

```pwsh
uv run poe schema-generate --check
```

The command performs no network access and exits non-zero when generated files, owned shard membership or metadata do not match the pinned inputs and generator. Normal CI uses this command so pull requests remain reproducible even when Telegram or GitHub is unavailable.

## Current Scope

Generated classes expose constructor IDs, result types, field metadata, namespace aliases, RPC error mappings and binary TL serialization/deserialization for generated objects.  
`src/miniproto/raw/_file_references.py` is generated separately so normal imports do not load file-repair metadata. Start at the four supported non-legacy document and photo identities. Follow containing input constructors to a fixed point, then record the method arguments, vector markers and field order leading to those identities. On each layer refresh, compare the result with [Telegram's outgoing traversal map](https://core.telegram.org/api/file-references#outgoing-traversers). The schema-based TL test rebuilds requests along acyclic paths and checks every other byte.
