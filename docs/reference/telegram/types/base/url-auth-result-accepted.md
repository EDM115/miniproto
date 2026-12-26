---
title: "urlAuthResultAccepted"
description: "Telegram type urlAuthResultAccepted returning UrlAuthResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "urlAuthResultAccepted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x623a8fa0"
---

## Signature

```tl
urlAuthResultAccepted#623a8fa0 flags:# url:flags.0?string = UrlAuthResult;
```

## Result type

`UrlAuthResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| url | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UrlAuthResultAccepted
```

Public access: `miniproto.raw.types.UrlAuthResultAccepted`.

## Result family

[`UrlAuthResult`](/reference/telegram/types/results/url-auth-result/)

## Relationships

- Result family: [`UrlAuthResult`](/reference/telegram/types/results/url-auth-result/)
- Related constructors: [`urlAuthResultDefault`](/reference/telegram/types/base/url-auth-result-default/), [`urlAuthResultRequest`](/reference/telegram/types/base/url-auth-result-request/)
- Returned by: [`messages.acceptUrlAuth()`](/reference/telegram/functions/messages/accept-url-auth/), [`messages.requestUrlAuth()`](/reference/telegram/functions/messages/request-url-auth/)

[Schema sources](/reference/telegram/#provenance)
