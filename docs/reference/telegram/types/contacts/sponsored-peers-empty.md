---
title: "contacts.sponsoredPeersEmpty"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.sponsoredPeersEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
schema_source: "tdlib"
constructor_id: "0xea32b4b1"
---

# `contacts.sponsoredPeersEmpty`

No description provided by the pinned schema.

## Signature

```tl
contacts.sponsoredPeersEmpty#ea32b4b1 = contacts.SponsoredPeers;
```

## Result type

`contacts.SponsoredPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ContactsSponsoredPeersEmpty
```

Public access: `miniproto.raw.types.ContactsSponsoredPeersEmpty`.

## Class reference

```python
from miniproto.raw.types import ContactsSponsoredPeersEmpty

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ContactsSponsoredPeersEmpty
```

## Result family

[`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)

## Relationships

- Result family: [`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)
- Related constructors: [`contacts.sponsoredPeers`](/reference/telegram/types/contacts/sponsored-peers/)
- Returned by: [`contacts.getSponsoredPeers`](/reference/telegram/functions/contacts/get-sponsored-peers/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
