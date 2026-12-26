---
title: "payments.getOnrampProviders"
description: "Telegram function payments.getOnrampProviders() returning Vector<OnrampProviderInfo>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.getOnrampProviders"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3f3e00dc"
---

## Signature

```tl
payments.getOnrampProviders#3f3e00dc flags:# crypto_currency:flags.0?string = Vector<OnrampProviderInfo>;
```

## Result type

`Vector<OnrampProviderInfo>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| crypto_currency | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| crypto_currency | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampProviders
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampProviders`.

## Result family

[`OnrampProviderInfo`](/reference/telegram/types/results/onramp-provider-info/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampProviderInfo`](/reference/telegram/types/results/onramp-provider-info/)
Known selected constructors: [`onrampProviderInfo`](/reference/telegram/types/base/onramp-provider-info/)

[Schema sources](/reference/telegram/#provenance)
