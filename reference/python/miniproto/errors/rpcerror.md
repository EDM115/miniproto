# miniproto.errors.RpcError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror/

## `miniproto.errors.RpcError`

```python
RpcError(message: str, code: int | None = None, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[MiniprotoError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/miniprotoerror.md)</code>

Raw or classified Telegram RPC failure with redacted supported diagnostic fields.

Rendering redacts recognized assignments and secret keys in supported values. The stored `message`, `request` and `context` attributes retain their original contents.

**Attributes:**

- **message** – Telegram's symbolic or descriptive error text.
- **code** – Optional numeric RPC status code.
- **request** – Optional request object associated with the failure.
- **context** – Optional diagnostic metadata rendered with secret redaction.
- **value** (<code>int | None</code>) – Integer supplied by a Telegram error whose name contains a numeric placeholder.

Retain the RPC fields and give exception consumers a redacted message.

**Parameters:**

- **message** (<code>str</code>) – Symbolic error name or descriptive failure.
- **code** (<code>int | None</code>) – Numeric RPC status from Telegram, when available.
- **request** (<code>object | None</code>) – Original request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Additional diagnostics to include when rendering the error.
