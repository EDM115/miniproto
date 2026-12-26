---
title: "channels.checkSearchPostsFlood"
description: "Telegram function channels.checkSearchPostsFlood() returning SearchPostsFlood."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "channels.checkSearchPostsFlood"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0x22567115"
---

## Signature

```tl
channels.checkSearchPostsFlood#22567115 flags:# query:flags.0?string = SearchPostsFlood;
```

## Result type

`SearchPostsFlood`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| query | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| query | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ChannelsCheckSearchPostsFlood
```

Public access: `miniproto.raw.functions.ChannelsCheckSearchPostsFlood`.

## Result family

[`SearchPostsFlood`](/reference/telegram/types/results/search-posts-flood/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`SearchPostsFlood`](/reference/telegram/types/results/search-posts-flood/)
Known selected constructors: [`searchPostsFlood`](/reference/telegram/types/base/search-posts-flood/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
