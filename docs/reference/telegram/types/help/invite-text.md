---
title: "help.inviteText"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.inviteText"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
schema_source: "tdlib"
constructor_id: "0x18cb9f78"
---

# `help.inviteText`

No description provided by the pinned schema.

## Signature

```tl
help.inviteText#18cb9f78 message:string = help.InviteText;
```

## Result type

`help.InviteText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| message | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import HelpInviteText
```

Public access: `miniproto.raw.types.HelpInviteText`.

## Class reference

```python
from miniproto.raw.types import HelpInviteText

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = HelpInviteText
```

## Result family

[`help.InviteText`](/reference/telegram/types/results/help-invite-text/)

## Relationships

- Result family: [`help.InviteText`](/reference/telegram/types/results/help-invite-text/)
- Returned by: [`help.getInviteText`](/reference/telegram/functions/help/get-invite-text/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
