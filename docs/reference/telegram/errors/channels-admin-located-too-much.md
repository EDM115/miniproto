---
title: "CHANNELS_ADMIN_LOCATED_TOO_MUCH"
description: "The user has reached the limit of public geogroups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNELS_ADMIN_LOCATED_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The user has reached the limit of public geogroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/)

## Python error class

```python
from miniproto.errors import ChannelsAdminLocatedTooMuch
```

Public access: `miniproto.errors.ChannelsAdminLocatedTooMuch`.

[Schema sources](/reference/telegram/#provenance)
