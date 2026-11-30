---
title: "contacts.exportNoPaidMessagesToken"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.exportNoPaidMessagesToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
schema_source: "tdlib"
constructor_id: "0x83c586ae"
---

# `contacts.exportNoPaidMessagesToken`

No description provided by the pinned schema.

## Signature

```tl
contacts.exportNoPaidMessagesToken#83c586ae flags:# revoke:flags.0?true temporary:flags.1?true = ExportedNoPaidMessagesToken;
```

## Result type

`ExportedNoPaidMessagesToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| revoke | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| temporary | flags.1?true | flags.1 | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoke | 0 | Controlled by `flags`; present when this bit is set. |
| temporary | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsExportNoPaidMessagesToken
```

Public access: `miniproto.raw.functions.ContactsExportNoPaidMessagesToken`.

## Class reference

```python
from miniproto.raw.functions import ContactsExportNoPaidMessagesToken

# Refer to the raw request class without constructing it or calling Telegram
request_type = ContactsExportNoPaidMessagesToken
```

## Result family

[`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)
Known selected constructors: [`exportedNoPaidMessagesToken`](/reference/telegram/types/base/exported-no-paid-messages-token/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
