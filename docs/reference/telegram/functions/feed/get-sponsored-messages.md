---
title: "feed.getSponsoredMessages"
description: "Telegram function feed.getSponsoredMessages() returning messages.SponsoredMessages."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "feed.getSponsoredMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "feed"
layer: 238
schema_source: "tdlib"
constructor_id: "0x87af16d4"
---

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

[`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.SponsoredMessages`](/reference/telegram/types/results/messages-sponsored-messages/)
Known selected constructors: [`messages.sponsoredMessages`](/reference/telegram/types/messages/sponsored-messages/), [`messages.sponsoredMessagesEmpty`](/reference/telegram/types/messages/sponsored-messages-empty/)

## Related methods

[`messages.getSponsoredMessages()`](/reference/telegram/functions/messages/get-sponsored-messages/)

[Schema sources](/reference/telegram/#provenance)
