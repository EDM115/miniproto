---
title: "help.getDeepLinkInfo"
description: "Telegram function help.getDeepLinkInfo() returning help.DeepLinkInfo."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getDeepLinkInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3fedc75f"
---

## Signature

```tl
help.getDeepLinkInfo#3fedc75f path:string = help.DeepLinkInfo;
```

## Result type

`help.DeepLinkInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| path | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetDeepLinkInfo
```

Public access: `miniproto.raw.functions.HelpGetDeepLinkInfo`.

## Result family

[`help.DeepLinkInfo`](/reference/telegram/types/results/help-deep-link-info/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.DeepLinkInfo`](/reference/telegram/types/results/help-deep-link-info/)
Known selected constructors: [`help.deepLinkInfo`](/reference/telegram/types/help/deep-link-info/), [`help.deepLinkInfoEmpty`](/reference/telegram/types/help/deep-link-info-empty/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
