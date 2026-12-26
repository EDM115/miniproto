---
title: "STARREF_AWAITING_END"
description: "The previous referral program was terminated less than 24 hours ago: further changes can be made after the date specified in userFull.starref_program.end_date."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARREF_AWAITING_END"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The previous referral program was terminated less than 24 hours ago: further changes can be made after the date specified in userFull.starref_program.end_date.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.updateStarRefProgram()`](/reference/telegram/functions/bots/update-star-ref-program/)

## Python error class

```python
from miniproto.errors import StarrefAwaitingEnd
```

Public access: `miniproto.errors.StarrefAwaitingEnd`.

[Schema sources](/reference/telegram/#provenance)
