---
title: "PARTICIPANTS_TOO_FEW"
description: "Not enough participants."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PARTICIPANTS_TOO_FEW"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Not enough participants.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.convertToGigagroup()`](/reference/telegram/functions/channels/convert-to-gigagroup/), [`channels.setStickers()`](/reference/telegram/functions/channels/set-stickers/), [`channels.toggleParticipantsHidden()`](/reference/telegram/functions/channels/toggle-participants-hidden/)

## Python error class

```python
from miniproto.errors import ParticipantsTooFew
```

Public access: `miniproto.errors.ParticipantsTooFew`.

[Schema sources](/reference/telegram/#provenance)
