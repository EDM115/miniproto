---
title: "miniproto.mtproto.state.MTProtoState.mark_acks_sent"
description: "Mark retained messages acknowledged only after their receipt reply was written."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.mtproto.state.MTProtoState.mark_acks_sent"
source_path: "src/miniproto/mtproto/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/state.py#L335"
aliases: ["miniproto.mtproto.MTProtoState.mark_acks_sent"]
module: "miniproto.mtproto.state"
---

## `miniproto.mtproto.state.MTProtoState.mark_acks_sent()`

```python
mark_acks_sent(msg_ids: tuple[int, ...], *, clear_pending: bool = False) -> None
```

Mark retained messages acknowledged only after their receipt reply was written.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – IDs covered by a successfully sent acknowledgement or state reply.
- **clear_pending** (<code>bool</code>) – Remove IDs acknowledged by a state reply from the pending queue.
