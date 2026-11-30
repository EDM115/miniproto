---
title: "updates.channelDifference"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.channelDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
schema_source: "tdlib"
constructor_id: "0xd29de13d"
---

# `updates.channelDifference`

No description provided by the pinned schema.

## Signature

```tl
updates.channelDifference#d29de13d flags:# final:flags.0?true pts:int timeout:flags.1?int topics:flags.2?Vector<ForumTopic> new_messages:Vector<Message> other_updates:Vector<Update> chats:Vector<Chat> users:Vector<User> = updates.ChannelDifference;
```

## Result type

`updates.ChannelDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — | No description provided by the pinned schema. |
| final | flags.0?true | flags.0 | — | No description provided by the pinned schema. |
| pts | int | — | — | No description provided by the pinned schema. |
| timeout | flags.1?int | flags.1 | — | No description provided by the pinned schema. |
| topics | flags.2?Vector<ForumTopic> | flags.2 | — | No description provided by the pinned schema. |
| new_messages | Vector<Message> | — | — | No description provided by the pinned schema. |
| other_updates | Vector<Update> | — | — | No description provided by the pinned schema. |
| chats | Vector<Chat> | — | — | No description provided by the pinned schema. |
| users | Vector<User> | — | — | No description provided by the pinned schema. |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| final | 0 | Controlled by `flags`; present when this bit is set. |
| timeout | 1 | Controlled by `flags`; present when this bit is set. |
| topics | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UpdatesChannelDifference
```

Public access: `miniproto.raw.types.UpdatesChannelDifference`.

## Class reference

```python
from miniproto.raw.types import UpdatesChannelDifference

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = UpdatesChannelDifference
```

## Result family

[`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)

## Relationships

- Result family: [`updates.ChannelDifference`](/reference/telegram/types/results/updates-channel-difference/)
- Related constructors: [`updates.channelDifferenceEmpty`](/reference/telegram/types/updates/channel-difference-empty/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/)
- Returned by: [`updates.getChannelDifference`](/reference/telegram/functions/updates/get-channel-difference/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
