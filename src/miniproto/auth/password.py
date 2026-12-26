"""Compute Telegram's SRP proofs and new password verifiers locally."""

from __future__ import annotations

import hashlib
import os

from miniproto.auth.dh_validation import (
    decode_dh_prime,
    validate_public_value,
    validate_safe_prime_and_generator,
    validate_srp_b,
)
from miniproto.crypto.native import sha256_digest, xor_bytes
from miniproto.raw import types


def compute_check_password(
    password: str, password_state: types.AccountPassword
) -> types.InputCheckPasswordEmpty | types.InputCheckPasswordSRP:
    """Build the request payload required to verify an account password.

    Args:
        password: Plain-text password supplied by the caller; it is only used to derive the proof.
        password_state: Current Telegram password configuration and SRP parameters.

    Returns:
        An empty password check when no password is configured, otherwise a freshly randomized SRP proof.

    Raises:
        ValueError: If Telegram supplies unsupported, incomplete or cryptographically invalid SRP parameters.
    """
    if not password_state.has_password:
        return types.InputCheckPasswordEmpty()
    algo = password_state.current_algo
    if not isinstance(algo, types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow):
        raise ValueError(f"unsupported Telegram password KDF: {type(algo).__name__}")
    if password_state.srp_B is None or password_state.srp_id is None:
        raise ValueError("account.Password is missing SRP parameters")
    p = decode_dh_prime(algo.p)
    g = int(algo.g)
    validate_safe_prime_and_generator(p, g)
    srp_b = validate_srp_b(password_state.srp_B, p)
    x = _password_hash(password, algo)
    g_bytes = g.to_bytes(256, "big")
    k = _hash_as_int(algo.p + g_bytes)
    a = int.from_bytes(os.urandom(256), "big", signed=False)
    srp_a = pow(g, a, p)
    validate_public_value(srp_a, p, "SRP A")
    a_bytes = srp_a.to_bytes(256, "big")
    b_bytes = password_state.srp_B.rjust(256, b"\x00")
    u = _hash_as_int(a_bytes + b_bytes)
    if u <= 0:
        raise ValueError("invalid SRP u value")
    g_x = pow(g, x, p)
    base = (srp_b - (k * g_x)) % p
    # Telegram Android validates the actual server DH value after subtracting the password term
    validate_public_value(base, p, "SRP B - k*v")
    exponent = a + u * x
    s = pow(base, exponent, p)
    k_bytes = sha256_digest(s.to_bytes(256, "big"))
    m1 = sha256_digest(
        xor_bytes(sha256_digest(algo.p), sha256_digest(g_bytes))
        + sha256_digest(algo.salt1)
        + sha256_digest(algo.salt2)
        + a_bytes
        + b_bytes
        + k_bytes
    )
    return types.InputCheckPasswordSRP(srp_id=password_state.srp_id, A=a_bytes, M1=m1)


def compute_password_settings(
    password: str,
    password_state: types.AccountPassword,
    *,
    hint: str = "",
    email: str | None = None,
    new_secure_settings: types.SecureSecretSettings | None = None,
) -> types.AccountPasswordInputSettings:
    """Prepare new 2FA settings for ``account.updatePasswordSettings`` or ``auth.recoverPassword``.

    The caller must separately prove knowledge of the current password or supply a recovery code. This helper performs no network operations. Computing the verifier is CPU-intensive, use ``asyncio.to_thread`` in async code.

    Args:
        password: New password. An empty string explicitly prepares removal of the current password.
        password_state: A fresh ``account.getPassword`` result containing Telegram's new password algorithm.
        hint: Hint sent to Telegram with a nonempty password.
        email: Optional recovery email. Omitting it leaves the recovery email unchanged.
        new_secure_settings: Telegram Passport secret re-encrypted for the new password, when applicable.

    Raises:
        ValueError: If the new algorithm or DH group is invalid, or existing Passport data needs separate handling.
    """
    if password_state.has_secure_values and (not password or new_secure_settings is None):
        raise ValueError("changing a password with Telegram Passport data requires re-encrypting its secure secret")
    if password == "":
        return types.AccountPasswordInputSettings(
            new_algo=types.PasswordKdfAlgoUnknown(), new_password_hash=b"", hint="", email=email
        )
    algo = password_state.new_algo
    if not isinstance(algo, types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow):
        raise ValueError(f"unsupported Telegram password KDF: {type(algo).__name__}")
    p = decode_dh_prime(algo.p)
    validate_safe_prime_and_generator(p, algo.g)
    salted = types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow(
        salt1=algo.salt1 + os.urandom(32), salt2=algo.salt2, g=algo.g, p=algo.p
    )
    verifier = pow(algo.g, _password_hash(password, salted), p)
    return types.AccountPasswordInputSettings(
        new_algo=salted,
        new_password_hash=verifier.to_bytes(256, "big"),
        hint=hint,
        email=email,
        new_secure_settings=new_secure_settings,
    )


def _password_hash(password: str, algo: types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow) -> int:
    """Derive Telegram's password hash integer using the advertised KDF salts.

    Args:
        password: Plain-text password used only for local SRP derivation.
        algo: Telegram-supported KDF parameters containing salts, modulus and generator.
    """
    password_bytes = password.encode("utf-8")
    hash1 = sha256_digest(algo.salt1 + password_bytes + algo.salt1)
    hash2 = sha256_digest(algo.salt2 + hash1 + algo.salt2)
    hash3 = hashlib.pbkdf2_hmac("sha512", hash2, algo.salt1, 100_000)
    hash4 = sha256_digest(algo.salt2 + hash3 + algo.salt2)
    return int.from_bytes(hash4, "big", signed=False)


def _hash_as_int(value: bytes) -> int:
    """Interpret a SHA-256 digest as an unsigned big-endian integer.

    Args:
        value: Bytes to hash before converting the digest to an integer.
    """
    return int.from_bytes(sha256_digest(value), "big", signed=False)
