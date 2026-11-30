---
title: "emojiStatusEmpty"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emojiStatusEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x2de11aae"
---

# `emojiStatusEmpty`

No description provided by the pinned schema.

## Signature

```tl
emojiStatusEmpty#2de11aae = EmojiStatus;
```

## Result type

`EmojiStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EmojiStatusEmpty
```

Public access: `miniproto.raw.types.EmojiStatusEmpty`.

## Class reference

```python
from miniproto.raw.types import EmojiStatusEmpty

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = EmojiStatusEmpty
```

## Result family

[`EmojiStatus`](/reference/telegram/types/results/emoji-status/)

## Relationships

- Result family: [`EmojiStatus`](/reference/telegram/types/results/emoji-status/)
- Related constructors: [`emojiStatus`](/reference/telegram/types/base/emoji-status/), [`emojiStatusCollectible`](/reference/telegram/types/base/emoji-status-collectible/), [`inputEmojiStatusCollectible`](/reference/telegram/types/base/input-emoji-status-collectible/)
- Accepted by: [`account.updateEmojiStatus`](/reference/telegram/functions/account/update-emoji-status/), [`bots.updateUserEmojiStatus`](/reference/telegram/functions/bots/update-user-emoji-status/), [`channels.updateEmojiStatus`](/reference/telegram/functions/channels/update-emoji-status/), [`account.emojiStatuses`](/reference/telegram/types/account/emoji-statuses/), [`channel`](/reference/telegram/types/base/channel/), [`channelAdminLogEventActionChangeEmojiStatus`](/reference/telegram/types/base/channel-admin-log-event-action-change-emoji-status/), [`updateUserEmojiStatus`](/reference/telegram/types/base/update-user-emoji-status/), [`user`](/reference/telegram/types/base/user/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
