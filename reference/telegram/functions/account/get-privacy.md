# account.getPrivacy()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-privacy/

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

[`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PRIVACY_KEY_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/privacy-key-invalid.md) | The privacy key is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPrivacyKey`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-privacy-key.md)
Known selected constructors: [`inputPrivacyKeyAbout`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-about.md), [`inputPrivacyKeyAddedByPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-added-by-phone.md), [`inputPrivacyKeyBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-birthday.md), [`inputPrivacyKeyChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-chat-invite.md), [`inputPrivacyKeyForwards`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-forwards.md), [`inputPrivacyKeyNoPaidMessages`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-no-paid-messages.md), [`inputPrivacyKeyPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-call.md), [`inputPrivacyKeyPhoneNumber`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-number.md), [`inputPrivacyKeyPhoneP2P`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-p2-p.md), [`inputPrivacyKeyProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-profile-photo.md), [`inputPrivacyKeySavedMusic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-saved-music.md), [`inputPrivacyKeyStarGiftsAutoSave`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-star-gifts-auto-save.md), [`inputPrivacyKeyStatusTimestamp`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-status-timestamp.md), [`inputPrivacyKeyVoiceMessages`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-voice-messages.md)

## Returned types

[`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)
Known selected constructors: [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md)

## Related methods

[`account.setPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-privacy.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
