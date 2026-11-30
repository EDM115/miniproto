---
title: "channels.sponsoredMessageReportResultChooseOption"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.sponsoredMessageReportResultChooseOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
schema_source: "tdlib"
constructor_id: "0x846f9e42"
---

# `channels.sponsoredMessageReportResultChooseOption`

No description provided by the pinned schema.

## Signature

```tl
channels.sponsoredMessageReportResultChooseOption#846f9e42 title:string options:Vector<SponsoredMessageReportOption> = channels.SponsoredMessageReportResult;
```

## Result type

`channels.SponsoredMessageReportResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| title | string | — | — | No description provided by the pinned schema. |
| options | Vector<SponsoredMessageReportOption> | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.types import ChannelsSponsoredMessageReportResultChooseOption
```

Public access: `miniproto.raw.types.ChannelsSponsoredMessageReportResultChooseOption`.

## Class reference

```python
from miniproto.raw.types import ChannelsSponsoredMessageReportResultChooseOption

# Refer to the raw constructor class without constructing it or calling Telegram
constructor_type = ChannelsSponsoredMessageReportResultChooseOption
```

## Result family

[`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)

## Relationships

- Result family: [`channels.SponsoredMessageReportResult`](/reference/telegram/types/results/channels-sponsored-message-report-result/)
- Related constructors: [`channels.sponsoredMessageReportResultAdsHidden`](/reference/telegram/types/channels/sponsored-message-report-result-ads-hidden/), [`channels.sponsoredMessageReportResultReported`](/reference/telegram/types/channels/sponsored-message-report-result-reported/)
- Returned by: [`messages.reportSponsoredMessage`](/reference/telegram/functions/messages/report-sponsored-message/)

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
