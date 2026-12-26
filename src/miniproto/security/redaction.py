"""Conservative redaction helpers for logs, metrics and diagnostic representations."""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence, Set
from dataclasses import fields, is_dataclass
from typing import Any

from miniproto.raw.base import TLObject

REDACTED = "[redacted]"

# These fields contain private values only on particular Telegram constructors and requests
_SENSITIVE_TL_FIELDS = {
    "auth.recoverPassword": frozenset({"code"}),
    "auth.checkRecoveryPassword": frozenset({"code"}),
    "account.confirmPasswordEmail": frozenset({"code"}),
    "emailVerificationCode": frozenset({"code"}),
    "phone.groupCallStreamRtmpUrl": frozenset({"key", "url"}),
    "messages.getWebPage": frozenset({"url"}),
    "channels.getAdminLog": frozenset({"channel", "q", "admins", "max_id", "min_id"}),
    "messages.getExtendedMedia": frozenset({"peer", "id"}),
    "payments.getStarsTransactionsByID": frozenset({"peer", "id"}),
    "inputStarsTransaction": frozenset({"id"}),
    "inputPaymentCredentials": frozenset({"data"}),
    "inputPaymentCredentialsSaved": frozenset({"id"}),
    "inputPaymentCredentialsApplePay": frozenset({"payment_data"}),
    "inputPaymentCredentialsGooglePay": frozenset({"payment_token"}),
    "payments.paymentForm": frozenset({"url", "native_params", "saved_credentials", "saved_info"}),
    "payments.paymentVerificationNeeded": frozenset({"url"}),
    "payments.starsRevenueWithdrawalUrl": frozenset({"url"}),
    "payments.starGiftWithdrawalUrl": frozenset({"url"}),
    "webViewResultUrl": frozenset({"url"}),
    "webAuthorization": frozenset({"hash", "ip"}),
}
_SENSITIVE_KEY_TOKENS = frozenset(
    {
        "api_hash",
        "apihash",
        "api_key",
        "apikey",
        "private_key",
        "privatekey",
        "passphrase",
        "session_string",
        "sessionstring",
        "new_nonce",
        "newnonce",
        "phone",
        "phone_number",
        "phonenumber",
        "auth_key",
        "authkey",
        "session_key",
        "sessionkey",
        "session_blob",
        "sessionblob",
        "raw_session",
        "rawsession",
        "bot_token",
        "bottoken",
        "password",
        "passcode",
        "proxy",
        "proxy_url",
        "proxyurl",
        "proxy_password",
        "proxypassword",
        "token",
        "secret",
    }
)
_SENSITIVE_TEXT_RE = re.compile(r"""(?<![\w-])(?P<key_quote>["']?)(?P<key>[a-zA-Z][\w-]*)(?P=key_quote)\s*[:=]\s*""")
_BARE_VALUE_RE = re.compile(r"(?:\[redacted\]|[^\s,;)}\]])+")
_URL_CREDENTIALS_RE = re.compile(r"""(?<![a-z0-9+.-])([a-z][a-z0-9+.-]*://)[^\s/@?#"']+@""", re.IGNORECASE)
_SESSION_STRING_RE = re.compile(r"\bmp1:[A-Za-z0-9_-]+=*")


def is_sensitive_key(key: object) -> bool:
    """Return whether a mapping key is recognized as sensitive.

    Args:
        key: Arbitrary mapping key converted to text for normalization.

    Returns:
        ``True`` for known secret-bearing key names or compound variants.
    """
    normalized = _normalize_key(str(key))
    if normalized in _SENSITIVE_KEY_TOKENS:
        return True
    if normalized.endswith("_token") or normalized.endswith("_secret"):
        return True
    return any(token in normalized for token in _SENSITIVE_KEY_TOKENS if token not in {"token", "secret"})


def redact_value(value: object) -> str:
    """Replace a value with the fixed redaction marker.

    Args:
        value: Value deliberately ignored so secrets never reach output.

    Returns:
        The constant ``"[redacted]"`` marker.
    """
    return REDACTED


def redact_mapping(data: Mapping[Any, Any]) -> dict[str, Any]:
    """Return a recursively sanitized copy of a mapping.

    Args:
        data: Mapping whose keys and nested values may contain credentials.

    Returns:
        A string-keyed mapping with recognized sensitive values replaced.
    """
    return _redact_mapping(data, {id(data)})


def redact_text(text: str) -> str:
    """Mask recognized ``key=value`` and ``key: value`` secrets in text.

    Args:
        text: Text that may contain supported sensitive assignments.

    Returns:
        Text with matched values replaced by the redaction marker.
    """
    if "://" in text:
        text = _URL_CREDENTIALS_RE.sub(rf"\g<1>{REDACTED}@", text)
    if "mp1:" in text:
        text = _SESSION_STRING_RE.sub(REDACTED, text)
    if ":" in text or "=" in text:
        parts: list[str] = []
        cursor = search_from = 0
        while match := _SENSITIVE_TEXT_RE.search(text, search_from):
            start = match.end()
            if not is_sensitive_key(match["key"]):
                search_from = start
                continue
            end, quote = _sensitive_value_end(text, start)
            quote = quote or match["key_quote"]
            parts.extend((text[cursor:start], quote, REDACTED, quote))
            cursor = search_from = end
        if parts:
            parts.append(text[cursor:])
            text = "".join(parts)
    return text


def _sensitive_value_end(text: str, start: int) -> tuple[int, str]:
    """Find the end of a quoted, container or bare assignment value.

    Args:
        text: Diagnostic text containing the assignment.
        start: Position after its key, separator and whitespace.
    """
    value = text[start : start + 1]
    if value.lower() == "b" and text[start + 1 : start + 2] in ('"', "'"):
        start += 1
        value = text[start]
    if value not in ('"', "'", "{", "[", "("):
        bare = _BARE_VALUE_RE.match(text, start)
        return (bare.end() if bare else start), ""
    quote = value if value in ('"', "'") else ""
    active_quote = quote
    depth = 0 if quote else 1
    pos = start + 1
    while pos < len(text):
        char = text[pos]
        pos += 1
        if active_quote:
            if char == "\\":
                pos += 1
            elif char == active_quote:
                active_quote = ""
                if not depth:
                    break
        elif char in ('"', "'"):
            active_quote = char
        elif char in "{[(":
            depth += 1
        elif char in "}])":
            depth -= 1
            if not depth:
                break
    return min(pos, len(text)), quote


def safe_repr(value: object) -> str:
    """Return a representation after recursively redacting supported secret shapes.

    Args:
        value: Arbitrary value intended for diagnostic output.

    Returns:
        The representation after redacting supported shapes. Other objects retain their own ``repr``, unrecognized text and field names may still contain secrets.
    """
    return repr(_redact_nested(value, set()))


def _redact_mapping(data: Mapping[Any, Any], ancestors: set[int]) -> dict[str, Any]:
    """Sanitize mapping values while retaining the active recursion path.

    Args:
        data: Mapping whose keys select values to mask.
        ancestors: Container identities on the current recursion path.
    """
    return {
        str(key): REDACTED if is_sensitive_key(key) else _redact_nested(value, ancestors) for key, value in data.items()
    }


def _redact_nested(value: object, ancestors: set[int]) -> object:
    """Recursively sanitize mappings, dataclasses, sequences, binary values and text.

    Args:
        value: Arbitrary nested value whose supported secret assignments must be redacted.
        ancestors: Identities of containers already present on this recursion path.
    """
    if getattr(value, "__miniproto_secret__", False) is True:
        return REDACTED
    if isinstance(value, bytes | bytearray | memoryview):
        return _binary_summary(value)
    if isinstance(value, str):
        return redact_text(value)
    identity = id(value)
    if identity in ancestors:
        return "<recursive>"
    ancestors.add(identity)
    try:
        if isinstance(value, Mapping):
            return _redact_mapping(value, ancestors)
        if is_dataclass(value) and not isinstance(value, type):
            sensitive_fields = (
                _SENSITIVE_TL_FIELDS.get(getattr(type(value), "QUALNAME", ""), ())
                if isinstance(value, TLObject)
                else ()
            )
            return {
                field.name: REDACTED
                if field.name in sensitive_fields or is_sensitive_key(field.name)
                else _redact_nested(getattr(value, field.name), ancestors)
                for field in fields(value)
            }
        if isinstance(value, tuple):
            return tuple(_redact_nested(item, ancestors) for item in value)
        if isinstance(value, Sequence | Set):
            return [_redact_nested(item, ancestors) for item in value]
        return value
    finally:
        ancestors.remove(identity)


def _binary_summary(value: bytes | bytearray | memoryview) -> str:
    """Describe binary data by type and byte length without exposing its contents.

    Args:
        value: Binary value whose contents must remain undisclosed.
    """
    view = memoryview(value)
    return f"<{type(value).__name__} len={view.nbytes}>"


def _normalize_key(key: str) -> str:
    """Canonicalize a key before matching it against sensitive-key tokens.

    Args:
        key: Mapping key text to normalize for secret-name matching.
    """
    return re.sub(r"[^a-z0-9]+", "_", key.casefold()).strip("_")
