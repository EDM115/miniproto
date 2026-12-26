---
title: "webViewMessageSent"
description: "Telegram type webViewMessageSent returning WebViewMessageSent."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webViewMessageSent"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0c94511c"
---

## Signature

```tl
webViewMessageSent#0c94511c flags:# msg_id:flags.0?InputBotInlineMessageID = WebViewMessageSent;
```

## Result type

`WebViewMessageSent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| msg_id | flags.0?InputBotInlineMessageID | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| msg_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebViewMessageSent
```

Public access: `miniproto.raw.types.WebViewMessageSent`.

## Result family

[`WebViewMessageSent`](/reference/telegram/types/results/web-view-message-sent/)

## Relationships

- Result family: [`WebViewMessageSent`](/reference/telegram/types/results/web-view-message-sent/)
- Returned by: [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/)

[Schema sources](/reference/telegram/#provenance)
