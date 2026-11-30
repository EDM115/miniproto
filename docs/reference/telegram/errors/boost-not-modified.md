---
title: "BOOST_NOT_MODIFIED"
description: "You're already [boosting](https://core.telegram.org/api/boost) the specified channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOOST_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

You're already [boosting](https://core.telegram.org/api/boost) the specified channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: `stories.applyBoost` (unavailable in this API snapshot), `stories.canApplyBoost` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import BoostNotModified
```

Public access: `miniproto.errors.BoostNotModified`.

[Schema sources](/reference/telegram/#provenance)
