# miniproto.media.retry.backoff_delay()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/media/retry/backoff-delay/

## `miniproto.media.retry.backoff_delay()`

```python
backoff_delay(attempt: int, *, base: float = DEFAULT_BACKOFF_BASE, cap: float = DEFAULT_BACKOFF_CAP, jitter: float = DEFAULT_BACKOFF_JITTER) -> float
```

Calculate a jittered exponential delay for a transient non-flood retry.

**Parameters:**

- **attempt** (<code>int</code>) – Zero-based exponent, `0` produces approximately `base` seconds, negative values use `0`.
- **base** (<code>float</code>) – Initial delay in seconds, defaults to :data:`DEFAULT_BACKOFF_BASE`.
- **cap** (<code>float</code>) – Maximum unjittered delay in seconds, defaults to :data:`DEFAULT_BACKOFF_CAP`.
- **jitter** (<code>float</code>) – Symmetric random fraction applied after capping, defaults to :data:`DEFAULT_BACKOFF_JITTER`.

**Returns:**

- <code>float</code> – A non-negative sleep duration in seconds. Jitter can raise the result above `cap`.
