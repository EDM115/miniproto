---
title: "widgetQueryTypeSentTransaction"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "widgetQueryTypeSentTransaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
schema_source: "tdlib"
constructor_id: "0xff3b33b4"
---

# `widgetQueryTypeSentTransaction`

No description provided by the pinned schema.

## Signature

```tl
widgetQueryTypeSentTransaction#ff3b33b4 wallet:UserWallet msg_hash:string = WidgetQueryType;
```

## Result type

`WidgetQueryType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| wallet | UserWallet | — | — | No description provided by the pinned schema. |
| msg_hash | string | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import WidgetQueryTypeSentTransaction
```

Public access: `miniproto.raw.types.WidgetQueryTypeSentTransaction`.

## Class reference

```python
from miniproto.raw.types import WidgetQueryTypeSentTransaction

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = WidgetQueryTypeSentTransaction
```

## Result family

[`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)

## Relationships

- Result family: [`WidgetQueryType`](/reference/telegram/types/results/widget-query-type/)
- Related constructors: [`widgetQueryTypeData`](/reference/telegram/types/base/widget-query-type-data/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)
- Accepted by: [`messages.getBotWidgetQueryAnswer`](/reference/telegram/functions/messages/get-bot-widget-query-answer/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
