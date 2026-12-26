---
title: "inputFeedPost"
description: "Telegram type inputFeedPost returning InputFeedPost."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFeedPost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x86083459"
---

## Signature

```tl
inputFeedPost#86083459 peer:InputPeer msg_id:int = InputFeedPost;
```

## Result type

`InputFeedPost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| msg_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFeedPost
```

Public access: `miniproto.raw.types.InputFeedPost`.

## Result family

[`InputFeedPost`](/reference/telegram/types/results/input-feed-post/)

## Relationships

- Result family: [`InputFeedPost`](/reference/telegram/types/results/input-feed-post/)
- Related constructors: [`inputFeedPostText`](/reference/telegram/types/base/input-feed-post-text/)
- Accepted by: [`feed.translatePosts()`](/reference/telegram/functions/feed/translate-posts/)

[Schema sources](/reference/telegram/#provenance)
