---
title: "inputPrivacyValueDisallowChatParticipants"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPrivacyValueDisallowChatParticipants"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xe94f0f86"
---

# `inputPrivacyValueDisallowChatParticipants`

No description provided by the pinned schema.

## Signature

```tl
inputPrivacyValueDisallowChatParticipants#e94f0f86 chats:Vector<long> = InputPrivacyRule;
```

## Result type

`InputPrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chats | Vector<long> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import InputPrivacyValueDisallowChatParticipants
```

Public access: `miniproto.raw.types.InputPrivacyValueDisallowChatParticipants`.

## Class reference

```python
from miniproto.raw.types import InputPrivacyValueDisallowChatParticipants

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = InputPrivacyValueDisallowChatParticipants
```

## Result family

[`InputPrivacyRule`](/reference/telegram/types/results/input-privacy-rule/)

## Relationships

- Result family: [`InputPrivacyRule`](/reference/telegram/types/results/input-privacy-rule/)
- Related constructors: [`inputPrivacyValueAllowAll`](/reference/telegram/types/base/input-privacy-value-allow-all/), [`inputPrivacyValueAllowBots`](/reference/telegram/types/base/input-privacy-value-allow-bots/), [`inputPrivacyValueAllowChatParticipants`](/reference/telegram/types/base/input-privacy-value-allow-chat-participants/), [`inputPrivacyValueAllowCloseFriends`](/reference/telegram/types/base/input-privacy-value-allow-close-friends/), [`inputPrivacyValueAllowContacts`](/reference/telegram/types/base/input-privacy-value-allow-contacts/), [`inputPrivacyValueAllowPremium`](/reference/telegram/types/base/input-privacy-value-allow-premium/), [`inputPrivacyValueAllowUsers`](/reference/telegram/types/base/input-privacy-value-allow-users/), [`inputPrivacyValueDisallowAll`](/reference/telegram/types/base/input-privacy-value-disallow-all/), [`inputPrivacyValueDisallowBots`](/reference/telegram/types/base/input-privacy-value-disallow-bots/), [`inputPrivacyValueDisallowContacts`](/reference/telegram/types/base/input-privacy-value-disallow-contacts/), [`inputPrivacyValueDisallowUsers`](/reference/telegram/types/base/input-privacy-value-disallow-users/)
- Accepted by: [`account.setPrivacy`](/reference/telegram/functions/account/set-privacy/), [`stories.editStory`](/reference/telegram/functions/stories/edit-story/), [`stories.sendStory`](/reference/telegram/functions/stories/send-story/), [`stories.startLive`](/reference/telegram/functions/stories/start-live/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
