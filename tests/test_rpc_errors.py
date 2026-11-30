from __future__ import annotations

import copy
import pickle
import subprocess
import sys

import pytest

import miniproto.errors as public_errors
from miniproto.errors import FloodPremiumWait, FloodWait, InvalidCode, PhoneCodeInvalid, RpcError, classify_rpc_error
from miniproto.raw.errors import RPC_ERROR_MAP


def test_every_pinned_error_classifies_to_its_own_importable_type() -> None:
    classes = set()
    for (name, code), spec in RPC_ERROR_MAP.items():
        message = name.replace("%d", "17")
        error = classify_rpc_error(RpcError(message, code=code))
        cls = type(error)
        assert error.message == message
        assert error.code == code
        assert error.rpc_error_name == name
        assert getattr(public_errors, cls.__name__) is cls
        assert cls.__doc__ == (spec.description or f"Telegram RPC error {name}.")
        if "%d" in name:
            assert error.value == 17
        classes.add(cls)
    assert len(classes) == len(RPC_ERROR_MAP)


def test_common_error_module_imports_and_classification_defer_unrelated_code() -> None:
    script = """
import sys
import miniproto
assert 'Client' in dir(miniproto)
assert not {'miniproto.event_loop', 'miniproto.session.storage', 'miniproto.client', 'miniproto.raw._registry'} & sys.modules.keys()
from miniproto import RpcError
assert miniproto.raw.base.TLObject is miniproto.raw.TLObject
from miniproto.errors import PhoneCodeInvalid, classify_rpc_error
assert type(classify_rpc_error(RpcError('PHONE_CODE_INVALID', 400))) is PhoneCodeInvalid
assert not {'miniproto.raw.errors', 'miniproto.raw.functions', 'miniproto.raw.types', 'miniproto.raw._registry'} & sys.modules.keys()
assert 'EmailUnconfirmedValue' in dir(miniproto.errors)
assert 'EmailUnconfirmedValue' not in vars(miniproto.errors)
from miniproto import Client
from miniproto.client import Client as DirectClient
assert Client is DirectClient
"""
    subprocess.run([sys.executable, "-c", script], check=True)  # noqa: S603 - fixed import probe


def test_status_selects_the_retryable_server_error_and_passport_is_independent_of_login() -> None:
    bad = classify_rpc_error(RpcError("MSG_WAIT_FAILED", 400))
    server = classify_rpc_error(RpcError("MSG_WAIT_FAILED", 500))
    assert isinstance(bad, public_errors.BadRequest)
    assert isinstance(server, public_errors.InternalServerError)
    passport = classify_rpc_error(RpcError("PASSWORD_REQUIRED", 400))
    assert isinstance(passport, public_errors.BadRequest)
    assert not isinstance(passport, public_errors.PasswordRequired)
    login = classify_rpc_error(RpcError("SESSION_PASSWORD_NEEDED", 401))
    assert isinstance(login, public_errors.PasswordRequired)


def test_numbered_and_plain_errors_can_be_caught_as_one_family() -> None:
    plain = classify_rpc_error(RpcError("FILE_REFERENCE_EXPIRED", 400))
    numbered = classify_rpc_error(RpcError("FILE_REFERENCE_2_EXPIRED", 400))
    assert type(numbered) is not type(plain)
    assert isinstance(numbered, type(plain))
    assert numbered.value == 2


@pytest.mark.parametrize(
    "error",
    [
        RpcError("specific", code=400, request={"test": 3}, context={"detail": 4}),
        classify_rpc_error(RpcError("FLOOD_WAIT_17", 420)),
        classify_rpc_error(RpcError("FILE_MIGRATE_4", 400)),
        classify_rpc_error(RpcError("FILE_PART_3_MISSING", 400)),
        public_errors.ResultTypeMismatch("User", 4, request="request"),
    ],
)
def test_exception_identity_copy_and_pickle_preserve_fields(error: RpcError) -> None:
    restored = pickle.loads(pickle.dumps(error))  # noqa: S301 - local test object
    for duplicate in (restored, copy.copy(error), copy.deepcopy(error)):
        assert type(duplicate) is type(error)
        assert vars(duplicate) == vars(error)
        assert duplicate.args == error.args
        assert len({error, duplicate}) == 2


def test_flood_premium_wait_is_a_typed_wait_exception() -> None:
    error = classify_rpc_error(RpcError("FLOOD_PREMIUM_WAIT_12", code=420))
    assert isinstance(error, FloodPremiumWait)
    assert isinstance(error, FloodWait)
    assert error.seconds == 12


def test_exact_rpc_errors_keep_specific_public_class_and_legacy_base_type() -> None:
    request = object()
    error = classify_rpc_error(RpcError("PHONE_CODE_INVALID", code=400, request=request))
    assert isinstance(error, PhoneCodeInvalid)
    assert isinstance(error, InvalidCode)
    assert error.request is request
    assert type(classify_rpc_error(public_errors.BadRequest("PHONE_CODE_INVALID"))) is PhoneCodeInvalid
    assert classify_rpc_error(error) is error


def test_non_pacing_wait_error_is_not_classified_as_flood_wait() -> None:
    error = classify_rpc_error(RpcError("2FA_CONFIRM_WAIT_604800", code=420))

    assert not isinstance(error, FloodWait)
    assert type(error).__name__ == "TwoFaConfirmWait"
    assert error.code == 420
    assert error.value == 604800
    assert getattr(error, "seconds", None) == 604800


def test_takeout_initialization_delay_remains_a_typed_pacing_wait() -> None:
    error = classify_rpc_error(RpcError("TAKEOUT_INIT_DELAY_60", code=420))

    assert isinstance(error, FloodWait)
    assert error.seconds == 60
