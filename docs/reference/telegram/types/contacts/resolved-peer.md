---
title: "contacts.resolvedPeer"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.resolvedPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
schema_source: "tdlib"
constructor_id: "0x7f077ad9"
---

# `contacts.resolvedPeer`

No description provided by the pinned schema.

## Signature

```tl
contacts.resolvedPeer#7f077ad9 peer:Peer chats:Vector<Chat> users:Vector<User> = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ContactsResolvedPeer
```

Public access: `miniproto.raw.types.ContactsResolvedPeer`.

## Class reference

```python
from miniproto.raw.types import ContactsResolvedPeer

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ContactsResolvedPeer
```

## Result family

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)

## Relationships

- Result family: [`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)
- Returned by: [`contacts.resolvePhone`](/reference/telegram/functions/contacts/resolve-phone/), [`contacts.resolveUsername`](/reference/telegram/functions/contacts/resolve-username/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
