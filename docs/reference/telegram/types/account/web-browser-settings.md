---
title: "account.webBrowserSettings"
description: "Telegram type account.webBrowserSettings returning account.WebBrowserSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.webBrowserSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x79eb8cb3"
---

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

[`account.WebBrowserSettings`](/reference/telegram/types/results/account-web-browser-settings/)

## Relationships

- Result family: [`account.WebBrowserSettings`](/reference/telegram/types/results/account-web-browser-settings/)
- Related constructors: [`account.webBrowserSettingsNotModified`](/reference/telegram/types/account/web-browser-settings-not-modified/)
- Returned by: [`account.deleteWebBrowserSettingsExceptions()`](/reference/telegram/functions/account/delete-web-browser-settings-exceptions/), [`account.getWebBrowserSettings()`](/reference/telegram/functions/account/get-web-browser-settings/), [`account.updateWebBrowserSettings()`](/reference/telegram/functions/account/update-web-browser-settings/)

[Schema sources](/reference/telegram/#provenance)
