---
title: "widgetQueryTypeSignData"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "widgetQueryTypeSignData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0x192047dc"
---

# `widgetQueryTypeSignData`

No description provided by the pinned schema.

## Signature

```tl
widgetQueryTypeSignData#192047dc wallet:UserWallet sign_data:DataJSON = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — | No description provided by the pinned schema. |
| sign_data | DataJSON | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSignData
```

Public access: `miniproto.raw.types.WidgetQueryTypeSignData`.

## Class reference

```python
from miniproto.raw.types import WidgetQueryTypeSignData

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WidgetQueryTypeSignData
```

## Result family

[`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)

## Relationships

- Result family: [`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)
- Related constructors: [`widgetQueryTypeData`](/reference/telegram/types/base/widget-query-type-data/), [`widgetQueryTypeSentTransaction`](/reference/telegram/types/base/widget-query-type-sent-transaction/)
- Accepted by: [`messages.getBotWidgetQueryAnswer`](/reference/telegram/functions/messages/get-bot-widget-query-answer/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
