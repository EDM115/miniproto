---
title: "invokeWithBusinessConnectionPrefix"
description: "Telegram function invokeWithBusinessConnectionPrefix() returning Error."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithBusinessConnectionPrefix"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdd289f8e"
---

## Signature

```tl
invokeWithBusinessConnectionPrefix#dd289f8e connection_id:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| connection_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithBusinessConnectionPrefix
```

Public access: `miniproto.raw.functions.InvokeWithBusinessConnectionPrefix`.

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

[`invokeWithApnsSecretPrefix()`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/), [`invokeWithGooglePlayIntegrityPrefix()`](/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix/), [`invokeWithReCaptchaPrefix()`](/reference/telegram/functions/base/invoke-with-re-captcha-prefix/)

[Schema sources](/reference/telegram/#provenance)
