# inputPrivacyValueDisallowChatParticipants

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-chat-participants/

## Signature

```tl
inputPrivacyValueDisallowChatParticipants#e94f0f86 chats:Vector<long> = InputPrivacyRule;
```

## Result type

`InputPrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chats | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPrivacyValueDisallowChatParticipants
```

Public access: `miniproto.raw.types.InputPrivacyValueDisallowChatParticipants`.

## Result family

[`InputPrivacyRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-privacy-rule.md)

## Relationships

- Result family: [`InputPrivacyRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-privacy-rule.md)
- Related constructors: [`inputPrivacyValueAllowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-all.md), [`inputPrivacyValueAllowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-bots.md), [`inputPrivacyValueAllowChatParticipants`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-chat-participants.md), [`inputPrivacyValueAllowCloseFriends`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-close-friends.md), [`inputPrivacyValueAllowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-contacts.md), [`inputPrivacyValueAllowPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-premium.md), [`inputPrivacyValueAllowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-allow-users.md), [`inputPrivacyValueDisallowAll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-all.md), [`inputPrivacyValueDisallowBots`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-bots.md), [`inputPrivacyValueDisallowContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-contacts.md), [`inputPrivacyValueDisallowUsers`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-privacy-value-disallow-users.md)
- Accepted by: [`account.setPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-privacy.md), [`stories.editStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/edit-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md), [`stories.startLive()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/start-live.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
