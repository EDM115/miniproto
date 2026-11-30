---
title: "privacyValueDisallowUsers"
description: "Telegram type privacyValueDisallowUsers returning PrivacyRule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "privacyValueDisallowUsers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe4621141"
---

## Signature

```tl
privacyValueDisallowUsers#e4621141 users:Vector<long> = PrivacyRule;
```

## Result type

`PrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| users | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrivacyValueDisallowUsers
```

Public access: `miniproto.raw.types.PrivacyValueDisallowUsers`.

## Result family

[`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)

## Relationships

- Result family: [`PrivacyRule`](/reference/telegram/types/results/privacy-rule/)
- Related constructors: [`privacyValueAllowAll`](/reference/telegram/types/base/privacy-value-allow-all/), [`privacyValueAllowBots`](/reference/telegram/types/base/privacy-value-allow-bots/), [`privacyValueAllowChatParticipants`](/reference/telegram/types/base/privacy-value-allow-chat-participants/), [`privacyValueAllowCloseFriends`](/reference/telegram/types/base/privacy-value-allow-close-friends/), [`privacyValueAllowContacts`](/reference/telegram/types/base/privacy-value-allow-contacts/), [`privacyValueAllowPremium`](/reference/telegram/types/base/privacy-value-allow-premium/), [`privacyValueAllowUsers`](/reference/telegram/types/base/privacy-value-allow-users/), [`privacyValueDisallowAll`](/reference/telegram/types/base/privacy-value-disallow-all/), [`privacyValueDisallowBots`](/reference/telegram/types/base/privacy-value-disallow-bots/), [`privacyValueDisallowChatParticipants`](/reference/telegram/types/base/privacy-value-disallow-chat-participants/), [`privacyValueDisallowContacts`](/reference/telegram/types/base/privacy-value-disallow-contacts/)
- Accepted by: [`account.privacyRules`](/reference/telegram/types/account/privacy-rules/), [`storyItem`](/reference/telegram/types/base/story-item/), [`updatePrivacy`](/reference/telegram/types/base/update-privacy/)

[Schema sources](/reference/telegram/#provenance)
