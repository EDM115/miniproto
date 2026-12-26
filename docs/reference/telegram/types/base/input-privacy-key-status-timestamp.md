---
title: "inputPrivacyKeyStatusTimestamp"
description: "Telegram type inputPrivacyKeyStatusTimestamp returning InputPrivacyKey."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPrivacyKeyStatusTimestamp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4f96cb18"
---

## Signature

```tl
inputPrivacyKeyStatusTimestamp#4f96cb18 = InputPrivacyKey;
```

## Result type

`InputPrivacyKey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputPrivacyKeyStatusTimestamp
```

Public access: `miniproto.raw.types.InputPrivacyKeyStatusTimestamp`.

## Result family

[`InputPrivacyKey`](/reference/telegram/types/results/input-privacy-key/)

## Relationships

- Result family: [`InputPrivacyKey`](/reference/telegram/types/results/input-privacy-key/)
- Related constructors: [`inputPrivacyKeyAbout`](/reference/telegram/types/base/input-privacy-key-about/), [`inputPrivacyKeyAddedByPhone`](/reference/telegram/types/base/input-privacy-key-added-by-phone/), [`inputPrivacyKeyBirthday`](/reference/telegram/types/base/input-privacy-key-birthday/), [`inputPrivacyKeyChatInvite`](/reference/telegram/types/base/input-privacy-key-chat-invite/), [`inputPrivacyKeyForwards`](/reference/telegram/types/base/input-privacy-key-forwards/), [`inputPrivacyKeyNoPaidMessages`](/reference/telegram/types/base/input-privacy-key-no-paid-messages/), [`inputPrivacyKeyPhoneCall`](/reference/telegram/types/base/input-privacy-key-phone-call/), [`inputPrivacyKeyPhoneNumber`](/reference/telegram/types/base/input-privacy-key-phone-number/), [`inputPrivacyKeyPhoneP2P`](/reference/telegram/types/base/input-privacy-key-phone-p2-p/), [`inputPrivacyKeyProfilePhoto`](/reference/telegram/types/base/input-privacy-key-profile-photo/), [`inputPrivacyKeySavedMusic`](/reference/telegram/types/base/input-privacy-key-saved-music/), [`inputPrivacyKeyStarGiftsAutoSave`](/reference/telegram/types/base/input-privacy-key-star-gifts-auto-save/), [`inputPrivacyKeyVoiceMessages`](/reference/telegram/types/base/input-privacy-key-voice-messages/)
- Accepted by: [`account.getPrivacy()`](/reference/telegram/functions/account/get-privacy/), [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/)

[Schema sources](/reference/telegram/#provenance)
