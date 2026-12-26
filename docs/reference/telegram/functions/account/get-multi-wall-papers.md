---
title: "account.getMultiWallPapers"
description: "Telegram function account.getMultiWallPapers() returning Vector<WallPaper>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getMultiWallPapers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x65ad71dc"
---

## Signature

```tl
account.getMultiWallPapers#65ad71dc wallpapers:Vector<InputWallPaper> = Vector<WallPaper>;
```

## Result type

`Vector<WallPaper>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallpapers | Vector<InputWallPaper> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetMultiWallPapers
```

Public access: `miniproto.raw.functions.AccountGetMultiWallPapers`.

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

[`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/), [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/), [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/), [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
