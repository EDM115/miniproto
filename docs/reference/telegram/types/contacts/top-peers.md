---
title: "contacts.topPeers"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.topPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
schema_source: "tdlib"
constructor_id: "0x70b772a8"
---

# `contacts.topPeers`

No description provided by the pinned schema.

## Signature

```tl
contacts.topPeers#70b772a8 categories:Vector<TopPeerCategoryPeers> chats:Vector<Chat> users:Vector<User> = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| categories | Vector<TopPeerCategoryPeers> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ContactsTopPeers
```

Public access: `miniproto.raw.types.ContactsTopPeers`.

## Class reference

```python
from miniproto.raw.types import ContactsTopPeers

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ContactsTopPeers
```

## Result family

[`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)

## Relationships

- Result family: [`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)
- Related constructors: [`contacts.topPeersDisabled`](/reference/telegram/types/contacts/top-peers-disabled/), [`contacts.topPeersNotModified`](/reference/telegram/types/contacts/top-peers-not-modified/)
- Returned by: [`contacts.getTopPeers`](/reference/telegram/functions/contacts/get-top-peers/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
