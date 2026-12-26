# photos.deletePhotos()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/photos/delete-photos/

## Signature

```tl
photos.deletePhotos#87cf7f2f id:Vector<InputPhoto> = Vector<long>;
```

## Result type

`Vector<long>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | Vector<InputPhoto> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PhotosDeletePhotos
```

Public access: `miniproto.raw.functions.PhotosDeletePhotos`.

## Result family

`Vector<long>` (no selected constructor result-family page)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-photo.md)
Known selected constructors: [`inputPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo.md), [`inputPhotoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-empty.md)

## Returned types

No non-primitive type relationships were found.


## Related methods

[`account.reportProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/report-profile-photo.md), [`photos.updateProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/update-profile-photo.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
