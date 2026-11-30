"""Public exceptions with diagnostic redaction and Telegram RPC error classification."""

from __future__ import annotations

import re
from collections.abc import Mapping
from functools import cache
from typing import TYPE_CHECKING, Any

from miniproto.raw._error_index import ERROR_CLASSES
from miniproto.security.redaction import redact_text, safe_repr


class MiniprotoError(Exception):
    """Base exception for client, protocol-validation, RPC and session-storage failures."""


class ProtocolValidationError(MiniprotoError, ValueError):
    """An authenticated MTProto message violated the inbound protocol contract."""

    def __init__(self, reason: str, *, context: Mapping[str, Any] | None = None) -> None:
        """Capture a validation reason and optional diagnostic context safely.

        Args:
            reason: Protocol rule that the inbound authenticated message violated.
            context: Optional diagnostic fields rendered through secret-safe formatting.
        """
        self.reason = redact_text(reason)
        self.context = dict(context or {})
        Exception.__init__(self, f"inbound MTProto validation failed: {self.reason}")

    def __str__(self) -> str:
        """Render the reason and safely represented context."""
        rendered = f"inbound MTProto validation failed: {self.reason}"
        if self.context:
            rendered = f"{rendered} context={safe_repr(self.context)}"
        return rendered

    def __repr__(self) -> str:
        """Return a redacted diagnostic representation."""
        return f"{type(self).__name__}(reason={self.reason!r}, context={safe_repr(self.context)})"


class AmbiguousRpcResult(MiniprotoError):
    """The transport failed after an RPC may already have reached Telegram."""

    def __init__(
        self,
        message: str = "RPC result is ambiguous; the request may have executed",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Capture a possibly executed request and redact supported diagnostic values.

        Args:
            message: Human-readable ambiguity explanation, redacted for exception output.
            request: Optional raw request that may have reached Telegram.
            context: Optional diagnostic fields rendered with secret redaction.
        """
        self.message = message
        self.request = request
        self.context = context
        Exception.__init__(self, redact_text(message))

    def __str__(self) -> str:
        """Render redacted message, request and optional context."""
        rendered = redact_text(self.message)
        if self.request is not None:
            rendered = f"{rendered} request={safe_repr(self.request)}"
        if self.context:
            rendered = f"{rendered} context={safe_repr(self.context)}"
        return rendered

    def __repr__(self) -> str:
        """Return a redacted diagnostic representation."""
        return f"{type(self).__name__}(message={redact_text(self.message)!r}, request={safe_repr(self.request)}, context={safe_repr(self.context)})"


class RpcError(MiniprotoError):
    """Raw or classified Telegram RPC failure with redacted supported diagnostic fields.

    Rendering redacts recognized assignments and secret keys in supported values. The stored ``message``, ``request`` and ``context`` attributes retain their original contents.

    Attributes:
        message: Telegram's symbolic or descriptive error text.
        code: Optional numeric RPC status code.
        request: Optional request object associated with the failure.
        context: Optional diagnostic metadata rendered with secret redaction.
        value: Integer supplied by a Telegram error whose name contains a numeric placeholder.
    """

    value: int | None = None

    def __init__(
        self,
        message: str,
        code: int | None = None,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Retain the RPC fields and give exception consumers a redacted message.

        Args:
            message: Symbolic error name or descriptive failure.
            code: Numeric RPC status from Telegram, when available.
            request: Original request associated with the failure.
            context: Additional diagnostics to include when rendering the error.
        """
        self.message = message
        self.code = code
        self.request = request
        self.context = context
        super().__init__(redact_text(message))

    def __reduce__(self) -> tuple[Any, tuple[Any, ...], dict[str, Any]]:
        """Restore subclass fields without invoking constructors with different signatures."""
        return BaseException.__new__, (type(self), *self.args), self.__dict__

    @property
    def rpc_error_name(self) -> str:
        """Return generated canonical name when available, otherwise raw message."""
        return str(getattr(type(self), "RPC_ERROR_NAME", self.message))

    def __str__(self) -> str:
        """Render the code, message and request/context through the redaction helpers."""
        message = redact_text(self.message)
        rendered = message if self.code is None else f"[{self.code}] {message}"
        if self.request is not None:
            rendered = f"{rendered} request={safe_repr(self.request)}"
        if self.context:
            rendered = f"{rendered} context={safe_repr(self.context)}"
        return rendered

    def __repr__(self) -> str:
        """Return a redacted constructor-style diagnostic representation."""
        return f"{type(self).__name__}(message={redact_text(self.message)!r}, code={self.code!r}, request={safe_repr(self.request)}, context={safe_repr(self.context)})"


class InvokeError(RpcError):
    """Base exception for raw invocation failures before Telegram returns a typed RPC error."""


class ClientDisconnected(InvokeError):
    """Raised when invocation cannot continue because the client disconnected."""

    def __init__(
        self,
        message: str = "client disconnected",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a disconnect failure with optional request diagnostics.

        Args:
            message: Disconnect explanation, redacted by the base exception.
            request: Optional request interrupted by the client lifecycle change.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, request=request, context=context)


class RequestTimeout(InvokeError):
    """Raised when the client-side request deadline expires."""

    def __init__(
        self,
        message: str = "request timed out",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a request-timeout failure with optional request diagnostics.

        Args:
            message: Timeout explanation, redacted by the base exception.
            request: Optional request that exceeded its local deadline.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, request=request, context=context)


class ResultTypeMismatch(InvokeError):
    """Raised when an RPC result does not match the requested result contract."""

    def __init__(self, expected: str, actual: object, *, request: object | None = None) -> None:
        """Record expected and actual result type names for a failed invocation.

        Args:
            expected: Declared TL result type expected by the request.
            actual: Decoded result object that failed the type contract.
            request: Optional original request retained for diagnostics.
        """
        self.expected = expected
        self.actual = actual
        super().__init__(
            message=f"RPC result type mismatch: expected {expected}, got {_result_type_name(actual)}",
            request=request,
            context={"expected": expected, "actual": _result_type_name(actual)},
        )


class BadRequest(RpcError):
    """Classified client-side Telegram RPC error, normally status code 400."""

    def __init__(
        self,
        message: str = "bad request",
        *,
        code: int = 400,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a bad-request error, defaulting its code to 400.

        Args:
            message: Telegram error text, redacted by the base exception.
            code: RPC status code, defaulting to Telegram's bad-request code.
            request: Optional request associated with the error.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=code, request=request, context=context)


class Unauthorized(RpcError):
    """Classified Telegram authorization failure with status code 401."""

    def __init__(
        self, message: str = "unauthorized", *, request: object | None = None, context: Mapping[str, Any] | None = None
    ) -> None:
        """Create an unauthorized error with optional request context.

        Args:
            message: Telegram authorization-failure text.
            request: Optional request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=401, request=request, context=context)


class Forbidden(RpcError):
    """Classified Telegram permission failure with status code 403."""

    def __init__(
        self, message: str = "forbidden", *, request: object | None = None, context: Mapping[str, Any] | None = None
    ) -> None:
        """Create a forbidden error with optional request context.

        Args:
            message: Telegram permission-failure text.
            request: Optional request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=403, request=request, context=context)


class NotFound(RpcError):
    """Classified Telegram missing-resource failure with status code 404."""

    def __init__(
        self, message: str = "not found", *, request: object | None = None, context: Mapping[str, Any] | None = None
    ) -> None:
        """Create a not-found error with optional request context.

        Args:
            message: Telegram missing-resource text.
            request: Optional request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=404, request=request, context=context)


class RpcTimeout(RpcError):
    """Classified Telegram-side or transport RPC timeout, commonly code -503."""

    def __init__(
        self,
        message: str = "RPC timeout",
        *,
        code: int | None = -503,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create an RPC timeout while preserving an explicit server code.

        Args:
            message: Telegram or transport timeout explanation.
            code: Optional RPC code, defaulting to the common ``-503`` timeout code.
            request: Optional request associated with the timeout.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=code, request=request, context=context)


class InternalServerError(RpcError):
    """Classified server failure eligible for retry-safe request retries, normally a 5xx RPC code."""

    def __init__(
        self,
        message: str = "internal server error",
        *,
        code: int | None = 500,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a server error while preserving an explicit server code.

        Args:
            message: Telegram server-failure text.
            code: Optional RPC code, defaulting to 500.
            request: Optional request associated with the server failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=code, request=request, context=context)


class FloodWait(RpcError):
    """Telegram pacing failure that exposes the required wait duration in seconds."""

    def __init__(
        self,
        seconds: int,
        message: str | None = None,
        *,
        code: int = 420,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a flood wait with its server-provided delay and optional diagnostics.

        Args:
            seconds: Server-required wait duration in seconds.
            message: Optional Telegram error text; a descriptive default is generated when absent.
            code: RPC code, defaulting to Telegram's flood-wait code 420.
            request: Optional request that triggered pacing.
            context: Optional secret-safe diagnostic metadata.
        """
        self.seconds = seconds
        super().__init__(
            message=message or f"flood wait for {seconds} seconds", code=code, request=request, context=context
        )


class AuthError(RpcError):
    """Base exception for authentication and authorization flow failures."""


class InvalidCode(AuthError):
    """Authentication flow failure for a missing, expired or invalid phone code."""

    def __init__(
        self,
        message: str = "invalid phone code",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create an invalid-code failure with status code 400.

        Args:
            message: Phone-code failure text.
            request: Optional sign-in request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=400, request=request, context=context)


class PasswordRequired(AuthError):
    """Authentication flow requires a configured two-factor password."""

    def __init__(
        self,
        message: str = "2FA password required",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a password-required failure with status code 401.

        Args:
            message: Two-factor-password requirement text.
            request: Optional authentication request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=401, request=request, context=context)


class PasswordInvalid(AuthError):
    """Authentication flow received an invalid two-factor password."""

    def __init__(
        self,
        message: str = "invalid 2FA password",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a password-invalid failure with status code 400.

        Args:
            message: Two-factor-password failure text.
            request: Optional password-check request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=400, request=request, context=context)


class SignUpRequired(AuthError):
    """Authentication flow requires creating a Telegram account first."""

    def __init__(
        self,
        message: str = "sign-up required",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a sign-up-required failure with status code 401.

        Args:
            message: Telegram sign-up requirement text.
            request: Optional sign-in request associated with the failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=401, request=request, context=context)


class AuthKeyNotFound(AuthError):
    """Authentication key is invalid, unregistered or no longer available."""

    def __init__(
        self,
        message: str = "auth key not registered",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create an auth-key-not-found failure with status code 401.

        Args:
            message: Telegram auth-key failure text.
            request: Optional request attempted with the unavailable key.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=401, request=request, context=context)


class AuthKeyRegenerationRequired(AuthError):
    """Authentication key is duplicated or unsynchronized and must be replaced."""

    def __init__(
        self,
        message: str = "auth key must be regenerated",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create an auth-key-regeneration failure with status code 406.

        Args:
            message: Telegram key-regeneration requirement text.
            request: Optional request attempted with the unsynchronized key.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=406, request=request, context=context)


class InvalidDatacenter(AuthError):
    """The requested datacenter is unavailable or Telegram rejects it."""

    def __init__(
        self,
        message: str = "invalid datacenter",
        *,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create an invalid-datacenter failure with status code 303.

        Args:
            message: Telegram data-center failure text.
            request: Optional request associated with the data-center failure.
            context: Optional secret-safe diagnostic metadata.
        """
        super().__init__(message=message, code=303, request=request, context=context)


class DatacenterMigration(InvalidDatacenter):
    """Telegram directs the request to ``dc_id`` for a named migration kind."""

    def __init__(
        self,
        dc_id: int,
        *,
        kind: str = "MIGRATE",
        message: str | None = None,
        request: object | None = None,
        context: Mapping[str, Any] | None = None,
    ) -> None:
        """Create a migration error from the target DC and migration kind.

        Args:
            dc_id: Target Telegram data-center ID.
            kind: Migration family extracted from Telegram's symbolic error name.
            message: Optional raw error text; a migration name is generated when absent.
            request: Optional request that Telegram directed to another DC.
            context: Optional secret-safe diagnostic metadata.
        """
        self.dc_id = dc_id
        self.kind = kind
        super().__init__(message or f"{kind}_MIGRATE_{dc_id}", request=request, context=context)


class TransportFlood(FloodWait):
    """Raised for transport-level 429 responses, not ordinary RPC flood waits."""


class PendingRpcLimitExceeded(MiniprotoError):
    """Raised when a sender has too many in-flight RPCs and cannot accept more."""


class SessionStorageError(MiniprotoError):
    """Raised when session persistence cannot safely continue."""


class SessionEnvelopeError(SessionStorageError):
    """Raised when an encrypted session envelope fails validation or authentication."""


_PACING_WAIT_TEMPLATES = frozenset(
    {"FLOOD_WAIT_%d", "FLOOD_PREMIUM_WAIT_%d", "SLOWMODE_WAIT_%d", "TAKEOUT_INIT_DELAY_%d"}
)
_INTEGER = re.compile(r"[0-9]+")
_AUTH_KEY_NOT_FOUND = {"AUTH_KEY_INVALID", "AUTH_KEY_PERM_EMPTY", "AUTH_KEY_UNREGISTERED"}
_AUTH_KEY_REGENERATE = {"AUTH_KEY_DUPLICATED", "AUTH_KEY_UNSYNCHRONIZED"}
_INVALID_CODE = {"PHONE_CODE_EMPTY", "PHONE_CODE_EXPIRED", "PHONE_CODE_HASH_EMPTY", "PHONE_CODE_INVALID"}
_COMMON_EXACT_BASES: dict[str, type[RpcError]] = {
    "SESSION_PASSWORD_NEEDED": PasswordRequired,
    "PASSWORD_HASH_INVALID": PasswordInvalid,
    **dict.fromkeys(_INVALID_CODE, InvalidCode),
    **dict.fromkeys(_AUTH_KEY_NOT_FOUND, AuthKeyNotFound),
    **dict.fromkeys(_AUTH_KEY_REGENERATE, AuthKeyRegenerationRequired),
}
_STATUS_BASES: dict[int, type[RpcError]] = {
    400: BadRequest,
    401: Unauthorized,
    403: Forbidden,
    404: NotFound,
    -503: RpcTimeout,
}


@cache
def _error_index() -> dict[str, dict[int, str]]:
    """Index public classes by Telegram name and status on first classification."""
    by_template: dict[str, dict[int, str]] = {}
    for class_name, (name, code) in ERROR_CLASSES.items():
        by_template.setdefault(name.upper().replace("%D", "%d"), {})[code] = class_name
    return by_template


def _match_error(name: str) -> tuple[dict[int, str], int | None]:
    """Find an exact name or substitute one integral template parameter.

    Args:
        name: Uppercase error message received from Telegram.
    """
    index = _error_index()
    if name in index:
        return index[name], None
    for match in _INTEGER.finditer(name):
        template = f"{name[: match.start()]}%d{name[match.end() :]}"
        if template in index:
            try:
                return index[template], int(match[0])
            except ValueError:
                break
    return {}, None


def classify_rpc_error(error: RpcError) -> RpcError:
    """Return the specific Telegram error while retaining its wire code, request and context.

    Args:
        error: Raw or already classified RPC failure.
    """
    if hasattr(type(error), "RPC_ERROR_NAME"):
        return error
    choices, value = _match_error(error.message.strip().upper())
    class_name = choices.get(error.code) if error.code is not None else None
    if class_name is None and choices and (len(choices) == 1 or error.code is None):
        class_name = choices[min(choices)]
    if class_name:
        cls = _public_error(class_name)
        template, default_code = ERROR_CLASSES[class_name]
        code = default_code if error.code is None else error.code
    else:
        code = error.code
        cls = _status_base(code)
        template = ""
    if isinstance(error, cls):
        return error
    if issubclass(cls, DatacenterMigration) and value is not None:
        result = cls(
            value,
            kind=template.split("_MIGRATE", 1)[0],
            message=error.message,
            request=error.request,
            context=error.context,
        )
    elif issubclass(cls, FloodWait) and value is not None:
        result = cls(value, message=error.message, request=error.request, context=error.context)
    else:
        result = cls(error.message, request=error.request, context=error.context)
    result.code = code
    if value is not None:
        result.value = value
    return result


def _status_base(code: int | None) -> type[RpcError]:
    """Select the generic RPC exception for a numeric status.

    Args:
        code: Server status or None when the caller has no code.
    """
    if code is None:
        return RpcError
    if code >= 500:
        return InternalServerError
    return _STATUS_BASES.get(code, RpcError)


class _ErrorDescription:
    """Load Telegram's detailed description when documentation is requested."""

    def __get__(self, instance: object, owner: type[RpcError]) -> str:
        """Return the description for a generated error class.

        Args:
            instance: Error instance on instance access, otherwise None.
            owner: Generated public error class whose documentation was requested.
        """
        from miniproto.raw.errors import RPC_ERROR_MAP

        key = ERROR_CLASSES[owner.__name__]
        return RPC_ERROR_MAP[key].description or f"Telegram RPC error {key[0]}."


def _public_error(class_name: str) -> type[RpcError]:
    """Materialize one public error class and retain a stable identity across threads.

    Args:
        class_name: Public Python name from the generated error index.
    """
    name, code = ERROR_CLASSES[class_name]
    if cls := globals().get(class_name):
        if cls.__dict__.get("RPC_ERROR_NAME") == name and cls.__dict__.get("RPC_ERROR_CODE") == code:
            return cls
        raise RuntimeError(f"Telegram error {name} ({code}) collides with public name {class_name}")
    namespace: dict[str, Any] = {
        "__module__": __name__,
        "__doc__": _ErrorDescription(),
        "RPC_ERROR_NAME": name,
        "RPC_ERROR_CODE": code,
    }
    if name.endswith("_MIGRATE_%d"):
        base = DatacenterMigration
        namespace["MIGRATION_KIND"] = name.split("_MIGRATE", 1)[0]
    elif name in _PACING_WAIT_TEMPLATES:
        base = FloodWait
    else:
        base = _COMMON_EXACT_BASES.get(name) or _status_base(code)
        if "_%d" in name:
            exact_class = _error_index().get(name.replace("_%d", ""), {}).get(code)
            if exact_class:
                base = _public_error(exact_class)
        if name == "2FA_CONFIRM_WAIT_%d":
            namespace["seconds"] = property(lambda error: error.value)
    return globals().setdefault(class_name, type(class_name, (base,), namespace))


def __getattr__(name: str) -> type[RpcError]:
    """Resolve schema-derived exceptions on demand.

    Args:
        name: Requested attribute in the public errors module.
    """
    if name in ERROR_CLASSES:
        return _public_error(name)
    raise AttributeError(name)


def __dir__() -> list[str]:
    """Include schema-derived exceptions before their first use."""
    return sorted(set(globals()) | ERROR_CLASSES.keys())


def _result_type_name(value: object) -> str:
    """Return a protocol-aware diagnostic name for an unexpected result value.

    Args:
        value: Decoded RPC result whose type needs a protocol-aware name.
    """
    if isinstance(value, bool):
        return "Bool"
    if isinstance(value, tuple):
        return "Vector"
    return str(getattr(type(value), "RESULT_TYPE", type(value).__name__))


if TYPE_CHECKING:

    class FloodPremiumWait(FloodWait):
        """Telegram limits media transfer speed for a non-Premium account."""

    class PhoneCodeInvalid(InvalidCode):
        """Telegram rejected the supplied phone verification code."""


__all__ = tuple(
    sorted(
        {
            "AuthError",
            "AuthKeyNotFound",
            "AuthKeyRegenerationRequired",
            "AmbiguousRpcResult",
            "BadRequest",
            "ClientDisconnected",
            "DatacenterMigration",
            "FloodWait",
            "Forbidden",
            "InternalServerError",
            "InvalidCode",
            "InvalidDatacenter",
            "InvokeError",
            "MiniprotoError",
            "NotFound",
            "PasswordInvalid",
            "PasswordRequired",
            "PendingRpcLimitExceeded",
            "ProtocolValidationError",
            "RequestTimeout",
            "ResultTypeMismatch",
            "RpcError",
            "RpcTimeout",
            "SessionEnvelopeError",
            "SessionStorageError",
            "SignUpRequired",
            "TransportFlood",
            "Unauthorized",
            "classify_rpc_error",
            *ERROR_CLASSES,
        }
    )
)
