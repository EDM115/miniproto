---
title: "stories.getAllStories"
description: "Telegram function stories.getAllStories() returning stories.AllStories."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "stories.getAllStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stories"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeeb0d625"
---

## Signature

```tl
stories.getAllStories#eeb0d625 flags:# next:flags.1?true hidden:flags.2?true state:flags.0?string = stories.AllStories;
```

## Result type

`stories.AllStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| next | flags.1?true | flags.1 | — |  |
| hidden | flags.2?true | flags.2 | — |  |
| state | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next | 1 | Controlled by `flags`; present when this bit is set. |
| hidden | 2 | Controlled by `flags`; present when this bit is set. |
| state | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import StoriesGetAllStories
```

Public access: `miniproto.raw.functions.StoriesGetAllStories`.

## Result family

[`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`stories.AllStories`](/reference/telegram/types/results/stories-all-stories/)
Known selected constructors: [`stories.allStories`](/reference/telegram/types/stories/all-stories/), [`stories.allStoriesNotModified`](/reference/telegram/types/stories/all-stories-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
