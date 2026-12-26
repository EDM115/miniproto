---
title: "NOT_ELIGIBLE"
description: "The current user is not eligible to join the Peer-to-Peer Login Program."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:NOT_ELIGIBLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current user is not eligible to join the Peer-to-Peer Login Program.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`smsjobs.isEligibleToJoin()`](/reference/telegram/functions/smsjobs/is-eligible-to-join/)

## Python error class

```python
from miniproto.errors import NotEligible403
```

Public access: `miniproto.errors.NotEligible403`.

[Schema sources](/reference/telegram/#provenance)
