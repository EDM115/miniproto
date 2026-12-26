# privacyValueDisallowChatParticipants

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-disallow-chat-participants/

## Signature

```tl
privacyValueDisallowChatParticipants#41c87565 chats:Vector<long> = PrivacyRule;
```

## Result type

`PrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chats | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrivacyValueDisallowChatParticipants
```

Public access: `miniproto.raw.types.PrivacyValueDisallowChatParticipants`.

## Result family

[`PrivacyRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/privacy-rule.md)

## Relationships

- Result family: [`PrivacyRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/privacy-rule.md)
- Related constructors: [`privacyValueAllowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-all.md), [`privacyValueAllowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-bots.md), [`privacyValueAllowChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-chat-participants.md), [`privacyValueAllowCloseFriends`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-close-friends.md), [`privacyValueAllowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-contacts.md), [`privacyValueAllowPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-premium.md), [`privacyValueAllowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-allow-users.md), [`privacyValueDisallowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-disallow-all.md), [`privacyValueDisallowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-disallow-bots.md), [`privacyValueDisallowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-disallow-contacts.md), [`privacyValueDisallowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/privacy-value-disallow-users.md)
- Accepted by: [`account.privacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules.md), [`storyItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item.md), [`updatePrivacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-privacy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
