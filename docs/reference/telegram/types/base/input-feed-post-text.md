---
title: "inputFeedPostText"
description: "Telegram type inputFeedPostText returning InputFeedPost."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFeedPostText"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xebbccfce"
---

## Signature

```tl
inputFeedPostText#ebbccfce text:TextWithEntities = InputFeedPost;
```

## Result type

`InputFeedPost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFeedPostText
```

Public access: `miniproto.raw.types.InputFeedPostText`.

## Result family

[`InputFeedPost`](/reference/telegram/types/results/input-feed-post/)

## Relationships

- Result family: [`InputFeedPost`](/reference/telegram/types/results/input-feed-post/)
- Related constructors: [`inputFeedPost`](/reference/telegram/types/base/input-feed-post/)
- Accepted by: [`feed.translatePosts()`](/reference/telegram/functions/feed/translate-posts/)

[Schema sources](/reference/telegram/#provenance)
