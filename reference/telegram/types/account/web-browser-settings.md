# account.webBrowserSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/web-browser-settings/

## Signature

```tl
account.webBrowserSettings#79eb8cb3 flags:# open_external_browser:flags.0?true display_close_button:flags.1?true external_exceptions:Vector<WebDomainException> inapp_exceptions:Vector<WebDomainException> hash:long = account.WebBrowserSettings;
```

## Result type

`account.WebBrowserSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| open_external_browser | flags.0?true | flags.0 | — |  |
| display_close_button | flags.1?true | flags.1 | — |  |
| external_exceptions | Vector<WebDomainException> | — | — |  |
| inapp_exceptions | Vector<WebDomainException> | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| open_external_browser | 0 | Controlled by `flags`; present when this bit is set. |
| display_close_button | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountWebBrowserSettings
```

Public access: `miniproto.raw.types.AccountWebBrowserSettings`.

## Result family

[`account.WebBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-browser-settings.md)

## Relationships

- Result family: [`account.WebBrowserSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-browser-settings.md)
- Related constructors: [`account.webBrowserSettingsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-browser-settings-not-modified.md)
- Returned by: [`account.deleteWebBrowserSettingsExceptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-web-browser-settings-exceptions.md), [`account.getWebBrowserSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-web-browser-settings.md), [`account.updateWebBrowserSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-web-browser-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
