# miniproto.invoke.wrap_raw_request()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/wrap-raw-request/

## `miniproto.invoke.wrap_raw_request()`

```python
wrap_raw_request(raw_request: object, config: ClientConfig, *, needs_init: bool = True, without_updates: bool = False) -> object
```

Wrap a raw request for transmission.

Initialize the connection inside any supplied invocation envelope. Media senders can add `invokeWithoutUpdates` to disable updates on their dedicated connection.

**Parameters:**

- **raw_request** (<code>object</code>) – Constructor-backed Telegram request or an existing invocation envelope.
- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client device and API configuration used to create `initConnection`.
- **needs_init** (<code>bool</code>) – Whether this sender's next request still requires initialization wrapping.
- **without_updates** (<code>bool</code>) – Wrap a media-lane initialization in `invokeWithoutUpdates`.
