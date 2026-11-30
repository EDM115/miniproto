---
title: "privacyValueDisallowContacts"
description: "Telegram type privacyValueDisallowContacts returning PrivacyRule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "privacyValueDisallowContacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf888fa1a"
---

## Signature

```tl
privacyValueDisallowContacts#f888fa1a = PrivacyRule;
```

## Result type

`PrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import PrivacyValueDisallowContacts
```

Public access: `miniproto.raw.types.PrivacyValueDisallowContacts`.

## Result family

[`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)

## Relationships

- Result family: [`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)
- Related constructors: [`privacyValueAllowAll`](/reference/telegram/types/base/privacy-value-allow-all/), [`privacyValueAllowBots`](/reference/telegram/types/base/privacy-value-allow-bots/), [`privacyValueAllowChatParticipants`](/reference/telegram/types/base/privacy-value-allow-chat-participants/), [`privacyValueAllowCloseFriends`](/reference/telegram/types/base/privacy-value-allow-close-friends/), [`privacyValueAllowContacts`](/reference/telegram/types/base/privacy-value-allow-contacts/), [`privacyValueAllowPremium`](/reference/telegram/types/base/privacy-value-allow-premium/), [`privacyValueAllowUsers`](/reference/telegram/types/base/privacy-value-allow-users/), [`privacyValueDisallowAll`](/reference/telegram/types/base/privacy-value-disallow-all/), [`privacyValueDisallowBots`](/reference/telegram/types/base/privacy-value-disallow-bots/), [`privacyValueDisallowChatParticipants`](/reference/telegram/types/base/privacy-value-disallow-chat-participants/), [`privacyValueDisallowUsers`](/reference/telegram/types/base/privacy-value-disallow-users/)
- Accepted by: [`account.privacyRules`](/reference/telegram/types/account/privacy-rules/), [`storyItem`](/reference/telegram/types/base/story-item/), [`updatePrivacy`](/reference/telegram/types/base/update-privacy/)

[Schema sources](/reference/telegram/#provenance)
