---
title: "help.getTermsOfServiceUpdate"
description: "Telegram function help.getTermsOfServiceUpdate() returning help.TermsOfServiceUpdate."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getTermsOfServiceUpdate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2ca51fd1"
---

## Signature

```tl
help.getTermsOfServiceUpdate#2ca51fd1 = help.TermsOfServiceUpdate;
```

## Result type

`help.TermsOfServiceUpdate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import HelpGetTermsOfServiceUpdate
```

Public access: `miniproto.raw.functions.HelpGetTermsOfServiceUpdate`.

## Result family

[`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.TermsOfServiceUpdate`](/reference/telegram/types/results/help-terms-of-service-update/)
Known selected constructors: [`help.termsOfServiceUpdate`](/reference/telegram/types/help/terms-of-service-update/), [`help.termsOfServiceUpdateEmpty`](/reference/telegram/types/help/terms-of-service-update-empty/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
