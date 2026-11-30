---
title: "privacyValueAllowChatParticipants"
description: "Telegram type privacyValueAllowChatParticipants returning PrivacyRule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "privacyValueAllowChatParticipants"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x6b134e8e"
---

## Signature

```tl
privacyValueAllowChatParticipants#6b134e8e chats:Vector<long> = PrivacyRule;
```

## Result type

`PrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chats | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrivacyValueAllowChatParticipants
```

Public access: `miniproto.raw.types.PrivacyValueAllowChatParticipants`.

## Result family

[`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)

## Relationships

- Result family: [`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)
- Related constructors: [`privacyValueAllowAll`](/reference/telegram/types/base/privacy-value-allow-all/), [`privacyValueAllowBots`](/reference/telegram/types/base/privacy-value-allow-bots/), [`privacyValueAllowCloseFriends`](/reference/telegram/types/base/privacy-value-allow-close-friends/), [`privacyValueAllowContacts`](/reference/telegram/types/base/privacy-value-allow-contacts/), [`privacyValueAllowPremium`](/reference/telegram/types/base/privacy-value-allow-premium/), [`privacyValueAllowUsers`](/reference/telegram/types/base/privacy-value-allow-users/), [`privacyValueDisallowAll`](/reference/telegram/types/base/privacy-value-disallow-all/), [`privacyValueDisallowBots`](/reference/telegram/types/base/privacy-value-disallow-bots/), [`privacyValueDisallowChatParticipants`](/reference/telegram/types/base/privacy-value-disallow-chat-participants/), [`privacyValueDisallowContacts`](/reference/telegram/types/base/privacy-value-disallow-contacts/), [`privacyValueDisallowUsers`](/reference/telegram/types/base/privacy-value-disallow-users/)
- Accepted by: [`account.privacyRules`](/reference/telegram/types/account/privacy-rules/), [`storyItem`](/reference/telegram/types/base/story-item/), [`updatePrivacy`](/reference/telegram/types/base/update-privacy/)

[Schema sources](/reference/telegram/#provenance)
