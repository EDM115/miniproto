# feed.getSponsoredMessages()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/feed/get-sponsored-messages/

## Signature

```tl
feed.getSponsoredMessages#87af16d4 flags:# for_you:flags.0?true = messages.SponsoredMessages;
```

## Result type

`messages.SponsoredMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| for_you | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| for_you | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import FeedGetSponsoredMessages
```

Public access: `miniproto.raw.functions.FeedGetSponsoredMessages`.

## Result family

[`messages.SponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sponsored-messages.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.SponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sponsored-messages.md)
Known selected constructors: [`messages.sponsoredMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sponsored-messages.md), [`messages.sponsoredMessagesEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sponsored-messages-empty.md)

## Related methods

[`messages.getSponsoredMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-sponsored-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
