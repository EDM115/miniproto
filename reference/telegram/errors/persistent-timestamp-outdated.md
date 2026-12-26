# PERSISTENT_TIMESTAMP_OUTDATED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/persistent-timestamp-outdated/

Channel internal replication issues, try again later (treat this like an RPC_CALL_FAIL).

## Error details

- code: 500
- parameterized: no
- mapped methods: [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md)

## Python error class

```python
from miniproto.errors import PersistentTimestampOutdated
```

Public access: `miniproto.errors.PersistentTimestampOutdated`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
