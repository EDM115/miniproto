---
title: "onrampProviderInfo"
description: "Telegram type onrampProviderInfo returning OnrampProviderInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampProviderInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0dc27582"
---

## Signature

```tl
onrampProviderInfo#0dc27582 flags:# supports_base_currencies:flags.0?true supports_limits:flags.1?true supports_quote:flags.2?true id:string name:string crypto_currencies:Vector<string> = OnrampProviderInfo;
```

## Result type

`OnrampProviderInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| supports_base_currencies | flags.0?true | flags.0 | — |  |
| supports_limits | flags.1?true | flags.1 | — |  |
| supports_quote | flags.2?true | flags.2 | — |  |
| id | string | — | — |  |
| name | string | — | — |  |
| crypto_currencies | Vector<string> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| supports_base_currencies | 0 | Controlled by `flags`; present when this bit is set. |
| supports_limits | 1 | Controlled by `flags`; present when this bit is set. |
| supports_quote | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampProviderInfo
```

Public access: `miniproto.raw.types.OnrampProviderInfo`.

## Result family

[`OnrampProviderInfo`](/reference/telegram/types/results/onramp-provider-info/)

## Relationships

- Result family: [`OnrampProviderInfo`](/reference/telegram/types/results/onramp-provider-info/)
- Returned by: [`payments.getOnrampProviders()`](/reference/telegram/functions/payments/get-onramp-providers/)

[Schema sources](/reference/telegram/#provenance)
