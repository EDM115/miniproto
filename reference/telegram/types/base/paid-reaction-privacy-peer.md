# paidReactionPrivacyPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/paid-reaction-privacy-peer/

## Signature

```tl
paidReactionPrivacyPeer#dc6cfcf0 peer:InputPeer = PaidReactionPrivacy;
```

## Result type

`PaidReactionPrivacy`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaidReactionPrivacyPeer
```

Public access: `miniproto.raw.types.PaidReactionPrivacyPeer`.

## Result family

[`PaidReactionPrivacy`](https://edm115.github.io/miniproto/reference/telegram/types/results/paid-reaction-privacy.md)

## Relationships

- Result family: [`PaidReactionPrivacy`](https://edm115.github.io/miniproto/reference/telegram/types/results/paid-reaction-privacy.md)
- Related constructors: [`paidReactionPrivacyAnonymous`](https://edm115.github.io/miniproto/reference/telegram/types/base/paid-reaction-privacy-anonymous.md), [`paidReactionPrivacyDefault`](https://edm115.github.io/miniproto/reference/telegram/types/base/paid-reaction-privacy-default.md)
- Accepted by: [`messages.sendPaidReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-paid-reaction.md), [`messages.togglePaidReactionPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/toggle-paid-reaction-privacy.md), [`updatePaidReactionPrivacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-paid-reaction-privacy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
