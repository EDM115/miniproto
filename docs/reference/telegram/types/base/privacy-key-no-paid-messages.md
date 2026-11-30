---
title: "privacyKeyNoPaidMessages"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "privacyKeyNoPaidMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x17d348d2"
---

# `privacyKeyNoPaidMessages`

No description provided by the pinned schema.

## Signature

```tl
privacyKeyNoPaidMessages#17d348d2 = PrivacyKey;
```

## Result type

`PrivacyKey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import PrivacyKeyNoPaidMessages
```

Public access: `miniproto.raw.types.PrivacyKeyNoPaidMessages`.

## Class reference

```python
from miniproto.raw.types import PrivacyKeyNoPaidMessages

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = PrivacyKeyNoPaidMessages
```

## Result family

[`PrivacyKey`](/reference/telegram/types/results/privacy-key/)

## Relationships

- Result family: [`PrivacyKey`](/reference/telegram/types/results/privacy-key/)
- Related constructors: [`privacyKeyAbout`](/reference/telegram/types/base/privacy-key-about/), [`privacyKeyAddedByPhone`](/reference/telegram/types/base/privacy-key-added-by-phone/), [`privacyKeyBirthday`](/reference/telegram/types/base/privacy-key-birthday/), [`privacyKeyChatInvite`](/reference/telegram/types/base/privacy-key-chat-invite/), [`privacyKeyForwards`](/reference/telegram/types/base/privacy-key-forwards/), [`privacyKeyPhoneCall`](/reference/telegram/types/base/privacy-key-phone-call/), [`privacyKeyPhoneNumber`](/reference/telegram/types/base/privacy-key-phone-number/), [`privacyKeyPhoneP2P`](/reference/telegram/types/base/privacy-key-phone-p2-p/), [`privacyKeyProfilePhoto`](/reference/telegram/types/base/privacy-key-profile-photo/), [`privacyKeySavedMusic`](/reference/telegram/types/base/privacy-key-saved-music/), [`privacyKeyStarGiftsAutoSave`](/reference/telegram/types/base/privacy-key-star-gifts-auto-save/), [`privacyKeyStatusTimestamp`](/reference/telegram/types/base/privacy-key-status-timestamp/), [`privacyKeyVoiceMessages`](/reference/telegram/types/base/privacy-key-voice-messages/)
- Accepted by: [`updatePrivacy`](/reference/telegram/types/base/update-privacy/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
