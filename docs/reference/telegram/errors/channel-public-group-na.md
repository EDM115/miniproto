---
title: "CHANNEL_PUBLIC_GROUP_NA"
description: "channel/supergroup not available."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:CHANNEL_PUBLIC_GROUP_NA"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

channel/supergroup not available.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.getFullChannel()`](/reference/telegram/functions/channels/get-full-channel/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

## Python error class

```python
from miniproto.errors import ChannelPublicGroupNa
```

Public access: `miniproto.errors.ChannelPublicGroupNa`.

[Schema sources](/reference/telegram/#provenance)
