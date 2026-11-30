---
title: "pageCaption"
description: "Telegram type pageCaption returning PageCaption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pageCaption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x6f747657"
---

## Signature

```tl
pageCaption#6f747657 text:RichText credit:RichText = PageCaption;
```

## Result type

`PageCaption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | RichText | — | — |  |
| credit | RichText | — | — |  |

## Python binding

```python
from miniproto.raw.types import PageCaption
```

Public access: `miniproto.raw.types.PageCaption`.

## Result family

[`PageCaption`](/reference/telegram/types/results/page-caption/)

## Relationships

- Result family: [`PageCaption`](/reference/telegram/types/results/page-caption/)
- Accepted by: [`inputPageBlockMap`](/reference/telegram/types/base/input-page-block-map/), [`pageBlockAudio`](/reference/telegram/types/base/page-block-audio/), [`pageBlockCollage`](/reference/telegram/types/base/page-block-collage/), [`pageBlockDocument`](/reference/telegram/types/base/page-block-document/), [`pageBlockEmbed`](/reference/telegram/types/base/page-block-embed/), [`pageBlockEmbedPost`](/reference/telegram/types/base/page-block-embed-post/), [`pageBlockMap`](/reference/telegram/types/base/page-block-map/), [`pageBlockPhoto`](/reference/telegram/types/base/page-block-photo/), [`pageBlockSlideshow`](/reference/telegram/types/base/page-block-slideshow/), [`pageBlockVideo`](/reference/telegram/types/base/page-block-video/)

[Schema sources](/reference/telegram/#provenance)
