---
title: "account.getWallPaper"
description: "Telegram function account.getWallPaper() returning WallPaper."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getWallPaper"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfc8ddbea"
---

## Signature

```tl
account.getWallPaper#fc8ddbea wallpaper:InputWallPaper = WallPaper;
```

## Result type

`WallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallpaper | InputWallPaper | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetWallPaper
```

Public access: `miniproto.raw.functions.AccountGetWallPaper`.

## Result family

[`WallPaper`](/reference/telegram/types/results/wall-paper/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WALLPAPER_INVALID`](/reference/telegram/errors/wallpaper-invalid/) | The specified wallpaper is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputWallPaper`](/reference/telegram/types/results/input-wall-paper/)
Known selected constructors: [`inputWallPaper`](/reference/telegram/types/base/input-wall-paper/), [`inputWallPaperNoFile`](/reference/telegram/types/base/input-wall-paper-no-file/), [`inputWallPaperSlug`](/reference/telegram/types/base/input-wall-paper-slug/)

## Returned types

[`WallPaper`](/reference/telegram/types/results/wall-paper/)
Known selected constructors: [`wallPaper`](/reference/telegram/types/base/wall-paper/), [`wallPaperNoFile`](/reference/telegram/types/base/wall-paper-no-file/)

## Related methods

[`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/), [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
