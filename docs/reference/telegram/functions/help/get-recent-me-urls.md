---
title: "help.getRecentMeUrls"
description: "Telegram function help.getRecentMeUrls() returning help.RecentMeUrls."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getRecentMeUrls"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3dc0f114"
---

## Signature

```tl
help.getRecentMeUrls#3dc0f114 referer:string = help.RecentMeUrls;
```

## Result type

`help.RecentMeUrls`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| referer | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetRecentMeUrls
```

Public access: `miniproto.raw.functions.HelpGetRecentMeUrls`.

## Result family

[`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.RecentMeUrls`](/reference/telegram/types/results/help-recent-me-urls/)
Known selected constructors: [`help.recentMeUrls`](/reference/telegram/types/help/recent-me-urls/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
