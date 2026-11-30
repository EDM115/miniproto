---
title: "username"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "username"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xb4073647"
---

# `username`

No description provided by the pinned schema.

## Signature

```tl
username#b4073647 flags:# editable:flags.0?true active:flags.1?true deletable:flags.2?true expired:flags.3?true username:string = Username;
```

## Result type

`Username`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| editable | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| active | flags.1?true | flags.1 | — | No description provided by the pinned schema. |
| deletable | flags.2?true | flags.2 | — | No description provided by the pinned schema. |
| expired | flags.3?true | flags.3 | — | No description provided by the pinned schema. |
| username | string | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| editable | 0 | Controlled by `flags`; present when this bit is set. |
| active | 1 | Controlled by `flags`; present when this bit is set. |
| deletable | 2 | Controlled by `flags`; present when this bit is set. |
| expired | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Username
```

Public access: `miniproto.raw.types.Username`.

## Class reference

```python
from miniproto.raw.types import Username

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = Username
```

## Result family

[`Username`](/reference/telegram/types/results/username/)

## Relationships

- Result family: [`Username`](/reference/telegram/types/results/username/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`updateUserName`](/reference/telegram/types/base/update-user-name/), [`user`](/reference/telegram/types/base/user/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
