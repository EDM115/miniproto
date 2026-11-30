---
title: "webDomainException"
description: "Telegram type webDomainException returning WebDomainException."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webDomainException"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x933ca597"
---

## Signature

```tl
webDomainException#933ca597 flags:# domain:string url:string title:string favicon:flags.0?long = WebDomainException;
```

## Result type

`WebDomainException`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| domain | string | — | — |  |
| url | string | — | — |  |
| title | string | — | — |  |
| favicon | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| favicon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebDomainException
```

Public access: `miniproto.raw.types.WebDomainException`.

## Result family

[`WebDomainException`](/reference/telegram/types/results/web-domain-exception/)

## Relationships

- Result family: [`WebDomainException`](/reference/telegram/types/results/web-domain-exception/)
- Accepted by: [`account.webBrowserSettings`](/reference/telegram/types/account/web-browser-settings/), [`updateWebBrowserException`](/reference/telegram/types/base/update-web-browser-exception/)

[Schema sources](/reference/telegram/#provenance)
