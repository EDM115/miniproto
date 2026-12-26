---
title: "inputPrivacyValueDisallowContacts"
description: "Telegram type inputPrivacyValueDisallowContacts returning InputPrivacyRule."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPrivacyValueDisallowContacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0ba52007"
---

## Signature

```tl
inputPrivacyValueDisallowContacts#0ba52007 = InputPrivacyRule;
```

## Result type

`InputPrivacyRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InputPrivacyValueDisallowContacts
```

Public access: `miniproto.raw.types.InputPrivacyValueDisallowContacts`.

## Result family

[`InputPrivacyRule`](/reference/telegram/types/results/input-privacy-rule/)

## Relationships

- Result family: [`InputPrivacyRule`](/reference/telegram/types/results/input-privacy-rule/)
- Related constructors: [`inputPrivacyValueAllowAll`](/reference/telegram/types/base/input-privacy-value-allow-all/), [`inputPrivacyValueAllowBots`](/reference/telegram/types/base/input-privacy-value-allow-bots/), [`inputPrivacyValueAllowChatParticipants`](/reference/telegram/types/base/input-privacy-value-allow-chat-participants/), [`inputPrivacyValueAllowCloseFriends`](/reference/telegram/types/base/input-privacy-value-allow-close-friends/), [`inputPrivacyValueAllowContacts`](/reference/telegram/types/base/input-privacy-value-allow-contacts/), [`inputPrivacyValueAllowPremium`](/reference/telegram/types/base/input-privacy-value-allow-premium/), [`inputPrivacyValueAllowUsers`](/reference/telegram/types/base/input-privacy-value-allow-users/), [`inputPrivacyValueDisallowAll`](/reference/telegram/types/base/input-privacy-value-disallow-all/), [`inputPrivacyValueDisallowBots`](/reference/telegram/types/base/input-privacy-value-disallow-bots/), [`inputPrivacyValueDisallowChatParticipants`](/reference/telegram/types/base/input-privacy-value-disallow-chat-participants/), [`inputPrivacyValueDisallowUsers`](/reference/telegram/types/base/input-privacy-value-disallow-users/)
- Accepted by: [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/), [`stories.editStory()`](/reference/telegram/functions/stories/edit-story/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/), [`stories.startLive()`](/reference/telegram/functions/stories/start-live/)

[Schema sources](/reference/telegram/#provenance)
