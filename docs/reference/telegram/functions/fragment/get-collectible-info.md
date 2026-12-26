---
title: "fragment.getCollectibleInfo"
description: "Telegram function fragment.getCollectibleInfo() returning fragment.CollectibleInfo."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "fragment.getCollectibleInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "fragment"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbe1e85ba"
---

## Signature

```tl
fragment.getCollectibleInfo#be1e85ba collectible:InputCollectible = fragment.CollectibleInfo;
```

## Result type

`fragment.CollectibleInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| collectible | InputCollectible | — | — |  |

## Python binding

```python
from miniproto.raw.functions import FragmentGetCollectibleInfo
```

Public access: `miniproto.raw.functions.FragmentGetCollectibleInfo`.

## Result family

[`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`COLLECTIBLE_INVALID`](/reference/telegram/errors/collectible-invalid/) | The specified collectible is invalid. |
| 400 | [`COLLECTIBLE_NOT_FOUND`](/reference/telegram/errors/collectible-not-found/) | The specified collectible could not be found. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputCollectible`](/reference/telegram/types/results/input-collectible/)
Known selected constructors: [`inputCollectiblePhone`](/reference/telegram/types/base/input-collectible-phone/), [`inputCollectibleUsername`](/reference/telegram/types/base/input-collectible-username/)

## Returned types

[`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)
Known selected constructors: [`fragment.collectibleInfo`](/reference/telegram/types/fragment/collectible-info/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
