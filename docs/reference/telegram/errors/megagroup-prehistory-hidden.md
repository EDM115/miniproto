---
title: "MEGAGROUP_PREHISTORY_HIDDEN"
description: "Group with hidden history for new members can't be set as discussion groups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEGAGROUP_PREHISTORY_HIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Group with hidden history for new members can't be set as discussion groups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.setDiscussionGroup()`](/reference/telegram/functions/channels/set-discussion-group/)

## Python error class

```python
from miniproto.errors import MegagroupPrehistoryHidden
```

Public access: `miniproto.errors.MegagroupPrehistoryHidden`.

[Schema sources](/reference/telegram/#provenance)
