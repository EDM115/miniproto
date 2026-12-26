# account.getMultiWallPapers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-multi-wall-papers/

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

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WALLPAPER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/wallpaper-invalid.md) | The specified wallpaper is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-wall-paper.md)
Known selected constructors: [`inputWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wall-paper.md), [`inputWallPaperNoFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wall-paper-no-file.md), [`inputWallPaperSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wall-paper-slug.md)

## Returned types

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)
Known selected constructors: [`wallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper.md), [`wallPaperNoFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-no-file.md)

## Related methods

[`account.getWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-wall-paper.md), [`account.installWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/install-wall-paper.md), [`account.saveWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-wall-paper.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md), [`messages.setChatWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-chat-wall-paper.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
