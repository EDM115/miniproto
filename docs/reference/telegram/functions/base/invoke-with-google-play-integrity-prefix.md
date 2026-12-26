---
title: "invokeWithGooglePlayIntegrityPrefix"
description: "Telegram function invokeWithGooglePlayIntegrityPrefix() returning Error."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithGooglePlayIntegrityPrefix"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1df92984"
---

## Signature

```tl
invokeWithGooglePlayIntegrityPrefix#1df92984 nonce:string token:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nonce | string | — | — |  |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithGooglePlayIntegrityPrefix
```

Public access: `miniproto.raw.functions.InvokeWithGooglePlayIntegrityPrefix`.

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

[`invokeWithApnsSecretPrefix()`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/), [`invokeWithBusinessConnectionPrefix()`](/reference/telegram/functions/base/invoke-with-business-connection-prefix/), [`invokeWithReCaptchaPrefix()`](/reference/telegram/functions/base/invoke-with-re-captcha-prefix/)

[Schema sources](/reference/telegram/#provenance)
