---
title: "contacts.contactBirthdays"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.contactBirthdays"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
schema_source: "tdlib"
constructor_id: "0x114ff30d"
---

# `contacts.contactBirthdays`

No description provided by the pinned schema.

## Signature

```tl
contacts.contactBirthdays#114ff30d contacts:Vector<ContactBirthday> users:Vector<User> = contacts.ContactBirthdays;
```

## Result type

`contacts.ContactBirthdays`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| contacts | Vector<ContactBirthday> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ContactsContactBirthdays
```

Public access: `miniproto.raw.types.ContactsContactBirthdays`.

## Class reference

```python
from miniproto.raw.types import ContactsContactBirthdays

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ContactsContactBirthdays
```

## Result family

[`contacts.ContactBirthdays`](/reference/telegram/types/results/contacts-contact-birthdays/)

## Relationships

- Result family: [`contacts.ContactBirthdays`](/reference/telegram/types/results/contacts-contact-birthdays/)
- Returned by: [`contacts.getBirthdays`](/reference/telegram/functions/contacts/get-birthdays/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
