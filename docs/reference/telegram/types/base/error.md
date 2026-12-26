---
title: "error"
description: "Telegram type error returning Error."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "error"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc4b9f9bb"
---

## Signature

```tl
error#c4b9f9bb code:int text:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| code | int | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import Error
```

Public access: `miniproto.raw.types.Error`.

## Result family

[`Error`](/reference/telegram/types/results/error/)

## Relationships

- Result family: [`Error`](/reference/telegram/types/results/error/)
- Returned by: [`invokeWithApnsSecretPrefix()`](/reference/telegram/functions/base/invoke-with-apns-secret-prefix/), [`invokeWithBusinessConnectionPrefix()`](/reference/telegram/functions/base/invoke-with-business-connection-prefix/), [`invokeWithGooglePlayIntegrityPrefix()`](/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix/), [`invokeWithReCaptchaPrefix()`](/reference/telegram/functions/base/invoke-with-re-captcha-prefix/)

[Schema sources](/reference/telegram/#provenance)
