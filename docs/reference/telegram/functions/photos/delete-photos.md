---
title: "photos.deletePhotos"
description: "Telegram function photos.deletePhotos() returning Vector<long>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "photos.deletePhotos"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "photos"
layer: 238
schema_source: "tdlib"
constructor_id: "0x87cf7f2f"
---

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
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPhoto`](/reference/telegram/types/results/input-photo/)
Known selected constructors: [`inputPhoto`](/reference/telegram/types/base/input-photo/), [`inputPhotoEmpty`](/reference/telegram/types/base/input-photo-empty/)

## Returned types

No non-primitive type relationships were found.


## Related methods

[`account.reportProfilePhoto()`](/reference/telegram/functions/account/report-profile-photo/), [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
