---
title: "miniproto.updates.state.UpdateCursor.with_initial_channels"
description: "Seed all missing channel cursors from one server snapshot in a single pass."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.updates.state.UpdateCursor.with_initial_channels"
source_path: "src/miniproto/updates/state.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/updates/state.py#L234"
aliases: ["miniproto.updates.UpdateCursor.with_initial_channels"]
module: "miniproto.updates.state"
---

## `miniproto.updates.state.UpdateCursor.with_initial_channels()`

```python
with_initial_channels(states: Mapping[int, int]) -> UpdateCursor
```

Seed all missing channel cursors from one server snapshot in a single pass.

**Parameters:**

- **states** (<code>Mapping[int, int]</code>) – Channel identifiers mapped to the reported PTS values.
