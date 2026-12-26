# botVerification

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-verification/

## Signature

```tl
botVerification#f72e0ed9 bot_id:long icon:long description:TextWithEntities = BotVerification;
```

## Result type

`BotVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | long | — | — |  |
| icon | long | — | — |  |
| description | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotVerification
```

Public access: `miniproto.raw.types.BotVerification`.

## Result family

[`BotVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-verification.md)

## Relationships

- Result family: [`BotVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-verification.md)
- Accepted by: [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
