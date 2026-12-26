---
title: "CALL_PEER_INVALID"
description: "The provided call peer object is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CALL_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided call peer object is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/), [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/), [`phone.receivedCall()`](/reference/telegram/functions/phone/received-call/), [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/), [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/), [`phone.sendSignalingData()`](/reference/telegram/functions/phone/send-signaling-data/), [`phone.setCallRating()`](/reference/telegram/functions/phone/set-call-rating/)

## Python error class

```python
from miniproto.errors import CallPeerInvalid
```

Public access: `miniproto.errors.CallPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
