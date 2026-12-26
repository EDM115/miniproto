# miniproto.client.Client.sign_in_bot()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-bot/

## `miniproto.client.Client.sign_in_bot()`

```python
sign_in_bot(token: str) -> object
```

Authorize the client as a bot and synchronize updates when enabled.

**Parameters:**

- **token** (<code>str</code>) – BotFather-issued bearer token.

**Returns:**

- <code>object</code> – Telegram's authorization result.

<details class="security" open markdown="1">
<summary>Security</summary>

The token is retained in memory for auxiliary bot download sessions; callers must keep it secret.

</details>
