---
title: "SEARCH_QUERY_EMPTY"
description: "The search query is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SEARCH_QUERY_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The search query is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.getSponsoredPeers()`](/reference/telegram/functions/contacts/get-sponsored-peers/), [`contacts.search()`](/reference/telegram/functions/contacts/search/), [`messages.search()`](/reference/telegram/functions/messages/search/), `messages.searchGifs` (unavailable in this API snapshot), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/)

## Python error class

```python
from miniproto.errors import SearchQueryEmpty
```

Public access: `miniproto.errors.SearchQueryEmpty`.

[Schema sources](/reference/telegram/#provenance)
