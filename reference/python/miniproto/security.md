# miniproto.security

Source: https://edm115.github.io/miniproto/reference/python/miniproto/security/

## `miniproto.security`

Public helpers for redacting sensitive values before diagnostic output.

## Types and constants

- [`REDACTED`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redacted.md) — Public attribute `miniproto.security.redaction.REDACTED`.

## Functions

- [`is_sensitive_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/is-sensitive-key.md) — Return whether a mapping key is recognized as sensitive.
- [`redact_mapping()`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-mapping.md) — Return a recursively sanitized copy of a mapping.
- [`redact_text()`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-text.md) — Mask recognized `key=value` and `key: value` secrets in text.
- [`redact_value()`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/redact-value.md) — Replace a value with the fixed redaction marker.
- [`safe_repr()`](https://edm115.github.io/miniproto/reference/python/miniproto/security/redaction/safe-repr.md) — Return a representation after recursively redacting supported secret shapes.
