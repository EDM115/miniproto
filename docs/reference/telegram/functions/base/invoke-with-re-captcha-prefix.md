---
title: "invokeWithReCaptchaPrefix"
description: "Telegram function invokeWithReCaptchaPrefix() returning Error."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithReCaptchaPrefix"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xadbb0f94"
---

## Signature

```tl
invokeWithReCaptchaPrefix#adbb0f94 token:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithReCaptchaPrefix
```

Public access: `miniproto.raw.functions.InvokeWithReCaptchaPrefix`.

## Result family

[`Error`](/reference/telegram/types/results/error/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Error`](/reference/telegram/types/results/error/)
Known selected constructors: [`error`](/reference/telegram/types/base/error/)

## Related methods

[`invokeWithApnsSecretPrefix()`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/), [`invokeWithBusinessConnectionPrefix()`](/reference/telegram/functions/base/invoke-with-business-connection-prefix/), [`invokeWithGooglePlayIntegrityPrefix()`](/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix/)

[Schema sources](/reference/telegram/#provenance)
