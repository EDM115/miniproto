---
title: "ephemeral.welcomeMessages"
description: "Telegram type ephemeral.welcomeMessages returning ephemeral.WelcomeMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "ephemeral.welcomeMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "ephemeral"
layer: 238
schema_source: "tdlib"
constructor_id: "0x104fc872"
---

## Signature

```tl
ephemeral.welcomeMessages#104fc872 hash:long messages:Vector<EphemeralMessage> = ephemeral.WelcomeMessages;
```

## Result type

`ephemeral.WelcomeMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| messages | Vector<EphemeralMessage> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EphemeralWelcomeMessages
```

Public access: `miniproto.raw.types.EphemeralWelcomeMessages`.

## Result family

[`ephemeral.WelcomeMessages`](/reference/telegram/types/results/ephemeral-welcome-messages/)

## Relationships

- Result family: [`ephemeral.WelcomeMessages`](/reference/telegram/types/results/ephemeral-welcome-messages/)
- Related constructors: [`ephemeral.welcomeMessagesNotModified`](/reference/telegram/types/ephemeral/welcome-messages-not-modified/)
- Returned by: [`ephemeral.getWelcomeMessages()`](/reference/telegram/functions/ephemeral/get-welcome-messages/)

[Schema sources](/reference/telegram/#provenance)
