---
title: "FROZEN_PARTICIPANT_MISSING"
description: "The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and cannot access the specified peer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FROZEN_PARTICIPANT_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and cannot access the specified peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

## Python error class

```python
from miniproto.errors import FrozenParticipantMissing
```

Public access: `miniproto.errors.FrozenParticipantMissing`.

[Schema sources](/reference/telegram/#provenance)
