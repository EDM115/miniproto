---
title: "exportedChatlistInvite"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedChatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x0c5181ac"
---

# `exportedChatlistInvite`

No description provided by the pinned schema.

## Signature

```tl
exportedChatlistInvite#0c5181ac flags:# title:string url:string peers:Vector<Peer> = ExportedChatlistInvite;
```

## Result type

`ExportedChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| title | string | — | — | No description provided by the pinned schema. |
| url | string | — | — | No description provided by the pinned schema. |
| peers | Vector<Peer> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ExportedChatlistInvite
```

Public access: `miniproto.raw.types.ExportedChatlistInvite`.

## Class reference

```python
from miniproto.raw.types import ExportedChatlistInvite

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ExportedChatlistInvite
```

## Result family

[`ExportedChatlistInvite`](/reference/telegram/types/results/exported-chatlist-invite/)

## Relationships

- Result family: [`ExportedChatlistInvite`](/reference/telegram/types/results/exported-chatlist-invite/)
- Accepted by: [`chatlists.exportedChatlistInvite`](/reference/telegram/types/chatlists/exported-chatlist-invite/), [`chatlists.exportedInvites`](/reference/telegram/types/chatlists/exported-invites/)
- Returned by: [`chatlists.editExportedInvite`](/reference/telegram/functions/chatlists/edit-exported-invite/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
