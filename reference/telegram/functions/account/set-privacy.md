# account.setPrivacy()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/set-privacy/

## Signature

```tl
account.setPrivacy#c9f81ce8 key:InputPrivacyKey rules:Vector<InputPrivacyRule> = account.PrivacyRules;
```

## Result type

`account.PrivacyRules`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| key | InputPrivacyKey | — | — |  |
| rules | Vector<InputPrivacyRule> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSetPrivacy
```

Public access: `miniproto.raw.functions.AccountSetPrivacy`.

## Result family

[`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PRIVACY_KEY_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/privacy-key-invalid.md) | The privacy key is invalid. |
| 400 | [`PRIVACY_TOO_LONG`](https://edm115.github.io/miniproto/reference/telegram/errors/privacy-too-long.md) | Too many privacy rules were specified, the current limit is 1000. |
| 400 | [`PRIVACY_VALUE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/privacy-value-invalid.md) | The specified privacy rule combination is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPrivacyKey`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-privacy-key.md), [`InputPrivacyRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-privacy-rule.md)
Known selected constructors: [`inputPrivacyKeyAbout`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-about.md), [`inputPrivacyKeyAddedByPhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-added-by-phone.md), [`inputPrivacyKeyBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-birthday.md), [`inputPrivacyKeyChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-chat-invite.md), [`inputPrivacyKeyForwards`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-forwards.md), [`inputPrivacyKeyNoPaidMessages`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-no-paid-messages.md), [`inputPrivacyKeyPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-call.md), [`inputPrivacyKeyPhoneNumber`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-number.md), [`inputPrivacyKeyPhoneP2P`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-phone-p2-p.md), [`inputPrivacyKeyProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-profile-photo.md), [`inputPrivacyKeySavedMusic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-saved-music.md), [`inputPrivacyKeyStarGiftsAutoSave`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-star-gifts-auto-save.md), [`inputPrivacyKeyStatusTimestamp`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-status-timestamp.md), [`inputPrivacyKeyVoiceMessages`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-key-voice-messages.md), [`inputPrivacyValueAllowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-all.md), [`inputPrivacyValueAllowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-bots.md), [`inputPrivacyValueAllowChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-chat-participants.md), [`inputPrivacyValueAllowCloseFriends`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-close-friends.md), [`inputPrivacyValueAllowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-contacts.md), [`inputPrivacyValueAllowPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-premium.md), [`inputPrivacyValueAllowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-users.md), [`inputPrivacyValueDisallowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-all.md), [`inputPrivacyValueDisallowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-bots.md), [`inputPrivacyValueDisallowChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-chat-participants.md), [`inputPrivacyValueDisallowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-contacts.md), [`inputPrivacyValueDisallowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-users.md)

## Returned types

[`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)
Known selected constructors: [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md)

## Related methods

[`account.getPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-privacy.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`stories.startLive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/start-live.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
