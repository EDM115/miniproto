# ephemeral.welcomeMessages

Source: https://edm115.github.io/miniproto/reference/telegram/types/ephemeral/welcome-messages/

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

[`ephemeral.WelcomeMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/ephemeral-welcome-messages.md)

## Relationships

- Result family: [`ephemeral.WelcomeMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/ephemeral-welcome-messages.md)
- Related constructors: [`ephemeral.welcomeMessagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/ephemeral/welcome-messages-not-modified.md)
- Returned by: [`ephemeral.getWelcomeMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/ephemeral/get-welcome-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
