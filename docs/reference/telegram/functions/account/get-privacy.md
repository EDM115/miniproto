---
title: "account.getPrivacy"
description: "Telegram function account.getPrivacy() returning account.PrivacyRules."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getPrivacy"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdadbc950"
---

## Signature

```tl
account.getPrivacy#dadbc950 key:InputPrivacyKey = account.PrivacyRules;
```

## Result type

`account.PrivacyRules`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| key | InputPrivacyKey | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetPrivacy
```

Public access: `miniproto.raw.functions.AccountGetPrivacy`.

## Result family

[`account.PrivacyRules`](/reference/telegram/types/results/account-privacy-rules/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PRIVACY_KEY_INVALID`](/reference/telegram/errors/privacy-key-invalid/) | The privacy key is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPrivacyKey`](/reference/telegram/types/results/input-privacy-key/)
Known selected constructors: [`inputPrivacyKeyAbout`](/reference/telegram/types/base/input-privacy-key-about/), [`inputPrivacyKeyAddedByPhone`](/reference/telegram/types/base/input-privacy-key-added-by-phone/), [`inputPrivacyKeyBirthday`](/reference/telegram/types/base/input-privacy-key-birthday/), [`inputPrivacyKeyChatInvite`](/reference/telegram/types/base/input-privacy-key-chat-invite/), [`inputPrivacyKeyForwards`](/reference/telegram/types/base/input-privacy-key-forwards/), [`inputPrivacyKeyNoPaidMessages`](/reference/telegram/types/base/input-privacy-key-no-paid-messages/), [`inputPrivacyKeyPhoneCall`](/reference/telegram/types/base/input-privacy-key-phone-call/), [`inputPrivacyKeyPhoneNumber`](/reference/telegram/types/base/input-privacy-key-phone-number/), [`inputPrivacyKeyPhoneP2P`](/reference/telegram/types/base/input-privacy-key-phone-p2-p/), [`inputPrivacyKeyProfilePhoto`](/reference/telegram/types/base/input-privacy-key-profile-photo/), [`inputPrivacyKeySavedMusic`](/reference/telegram/types/base/input-privacy-key-saved-music/), [`inputPrivacyKeyStarGiftsAutoSave`](/reference/telegram/types/base/input-privacy-key-star-gifts-auto-save/), [`inputPrivacyKeyStatusTimestamp`](/reference/telegram/types/base/input-privacy-key-status-timestamp/), [`inputPrivacyKeyVoiceMessages`](/reference/telegram/types/base/input-privacy-key-voice-messages/)

## Returned types

[`account.PrivacyRules`](/reference/telegram/types/results/account-privacy-rules/)
Known selected constructors: [`account.privacyRules`](/reference/telegram/types/account/privacy-rules/)

## Related methods

[`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
