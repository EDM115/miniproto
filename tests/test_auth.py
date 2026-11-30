from __future__ import annotations

import asyncio
import hashlib
import inspect
import threading
from collections.abc import Awaitable, Callable
from importlib import import_module
from types import SimpleNamespace

import pytest

import miniproto._native_fallback as fallback
import miniproto.auth.key_exchange as exchange_module
import miniproto.auth.key_exchange as key_exchange_module
import miniproto.crypto.native as crypto_module
from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DatacenterMigration,
    DCOption,
    FloodWait,
    InMemorySessionStorage,
    InvalidCode,
    PasswordRequired,
    SessionRecord,
    TransportFlood,
    UserIdentity,
    event_loop,
)
from miniproto.auth import (
    AuthKeyExchange,
    AuthService,
    ClientDHInnerData,
    PQInnerDataDC,
    ResPQ,
    RSAKey,
    ServerDHInnerData,
    ServerDHParamsOk,
    compute_auth_key,
    compute_check_password,
    dc_options_from_env,
    decrypt_server_dh_answer,
    encode_client_dh_inner_data,
    encode_pq_inner_data_dc,
    factorize_pq,
    public_rsa_fingerprint,
    rsa_pad,
    server_salt,
)
from miniproto.auth.key_exchange import encode_server_dh_answer, serialize_dh_gen_ok
from miniproto.auth.service import _upsert_self_peer
from miniproto.errors import AuthKeyNotFound, RpcError, classify_rpc_error
from miniproto.invoke import clear_invalid_auth_key
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry, session_record_from_mapping
from miniproto.tl.codec import encode_constructor_id, encode_int128

_TELEGRAM_DH_PRIME_BYTES = bytes.fromhex(
    "C71CAEB9C6B1C9048E6C522F70F13F73980D40238E3E21C14934D037563D930F48198A0AA7C14058229493D22530F4DBFA336F6E0AC925139543AED44CCE7C3720FD51F69458705AC68CD4FE6B6B13ABDC9746512969328454F18FAF8C595F642477FE96BB2A941D5BCD1D4AC8CC49880708FA9B378E3C4F3A9060BEE67CF9A4A4A695811051907E162753B56B0F6B410DBA74D8A84B2A14B3144E0EF1284754FD17ED950D5965B4B9DD46582DB1178D169C6BC465B0D6FF9CA3928FEF5B9AE4E418FC15E83EBEA0F87FA9FF5EED70050DED2849F47BF959D956850CE929851F0D8115F635B105EE2E4E15D04B2454BF6F4FADF034B10403119CD8E3B92FCC5B"
)
_TELEGRAM_DH_PRIME = int.from_bytes(_TELEGRAM_DH_PRIME_BYTES, "big")
_DH_PUBLIC_VALUE_BOUNDARY = 1 << (2048 - 64)


def run(coro):
    return event_loop.run(coro)


def test_decrypt_server_dh_answer_checks_only_possible_padding_lengths(monkeypatch: pytest.MonkeyPatch) -> None:
    plaintext = b"x" * 4096
    calls = 0

    monkeypatch.setattr(key_exchange_module, "aes_256_ige_decrypt", lambda encrypted, key, iv: plaintext)

    def sha1(value: bytes) -> bytes:
        nonlocal calls
        del value
        calls += 1
        return b"y" * 20

    monkeypatch.setattr(key_exchange_module, "sha1_digest", sha1)

    with pytest.raises(ValueError, match="SHA1"):
        decrypt_server_dh_answer(b"ciphertext", new_nonce=1, server_nonce=2)

    assert calls == 3 + 16  # Three temporary-key hashes plus sixteen possible AES padding lengths.


class FakeAuthClient(Client):
    def __init__(self, config: ClientConfig, handler: Callable[[object], object | Awaitable[object]]) -> None:
        super().__init__(config)
        self.requests: list[object] = []
        self._handler = handler

    async def invoke(
        self,
        raw_request: object,
        *,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        quick_ack: bool = False,
        quick_ack_callback: object | None = None,
    ) -> object:
        del quick_ack, quick_ack_callback
        self.requests.append(raw_request)
        result = self._handler(raw_request)
        return await result if inspect.isawaitable(result) else result


def auth_storage() -> InMemorySessionStorage:
    return InMemorySessionStorage(SessionRecord(dc_id=2, auth_key=AuthKey(dc_id=2, key=b"k" * 256, key_id=123)))


def user_authorization(*, user_id: int = 42, bot: bool = False) -> types.AuthAuthorization:
    user = types.User(
        id=user_id,
        access_hash=9000 + user_id,
        self_=True,
        bot=bot,
        first_name="Bot" if bot else "Alice",
        username="phase6bot" if bot else "alice",
        phone=None if bot else "+9996621234",
    )
    return types.AuthAuthorization(user=user)


def _sample_bot_token() -> str:
    return "123" + ":" + "token"


def sent_code() -> types.AuthSentCode:
    return types.AuthSentCode(type=types.AuthSentCodeTypeApp(length=5), phone_code_hash="hash-1", timeout=30)


def empty_password_state() -> types.AccountPassword:
    return types.AccountPassword(
        has_password=False,
        new_algo=types.PasswordKdfAlgoUnknown(),
        new_secure_algo=types.SecurePasswordKdfAlgoUnknown(),
        secure_random=b"random",
    )


def srp_password_state(*, p: int = _TELEGRAM_DH_PRIME, g: int = 3, srp_b: int | bytes) -> types.AccountPassword:
    srp_b_bytes = srp_b if isinstance(srp_b, bytes) else srp_b.to_bytes(256, "big")
    return types.AccountPassword(
        has_password=True,
        current_algo=types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow(
            salt1=b"salt-one", salt2=b"salt-two", g=g, p=p.to_bytes(256, "big")
        ),
        srp_B=srp_b_bytes,
        srp_id=42,
        new_algo=types.PasswordKdfAlgoUnknown(),
        new_secure_algo=types.SecurePasswordKdfAlgoUnknown(),
        secure_random=b"random",
    )


class FakeDHTransport:
    def __init__(self, *, rsa_key: RSAKey, server_inner: ServerDHInnerData, new_nonce: int) -> None:
        self.rsa_key = rsa_key
        self.server_inner = server_inner
        self.new_nonce = new_nonce
        self.calls = 0

    async def send_unencrypted(self, body: bytes) -> bytes:
        self.calls += 1
        if self.calls == 1:
            return ResPQ(
                nonce=self.server_inner.nonce,
                server_nonce=self.server_inner.server_nonce,
                pq=(17 * 23).to_bytes(2, "big"),
                server_public_key_fingerprints=(self.rsa_key.fingerprint,),
            ).serialize()
        if self.calls == 2:
            padding = b"\x00" * (-(20 + len(self.server_inner.serialize())) % 16)
            encrypted_answer = encode_server_dh_answer(
                self.server_inner,
                new_nonce=self.new_nonce,
                server_nonce=self.server_inner.server_nonce,
                padding=padding,
            )
            return ServerDHParamsOk(
                nonce=self.server_inner.nonce,
                server_nonce=self.server_inner.server_nonce,
                encrypted_answer=encrypted_answer,
            ).serialize()
        raise AssertionError("invalid DH parameters must not reach set_client_DH_params")


def test_auth_key_service_constructor_primitives_round_trip() -> None:
    res_pq = ResPQ(
        nonce=0x0102030405060708090A0B0C0D0E0F10,
        server_nonce=0x1112131415161718191A1B1C1D1E1F20,
        pq=(17 * 23).to_bytes(2, "big"),
        server_public_key_fingerprints=(1, 2, 3),
    )
    assert ResPQ.deserialize(res_pq.serialize()) == res_pq
    assert factorize_pq(17 * 23) == (17, 23)
    inner = PQInnerDataDC(
        pq=res_pq.pq,
        p=b"\x11",
        q=b"\x17",
        nonce=res_pq.nonce,
        server_nonce=res_pq.server_nonce,
        new_nonce=0x2122232425262728292A2B2C2D2E2F303132333435363738393A3B3C3D3E3F40,
        dc_id=10002,
    )
    assert encode_pq_inner_data_dc(inner) == inner.serialize()
    rsa_key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)
    padded = rsa_pad(inner.serialize(), rsa_key, random_bytes=lambda size: b"\x01" * size)
    assert len(padded) == 256
    assert public_rsa_fingerprint(rsa_key) == rsa_key.fingerprint
    server_inner = ServerDHInnerData(
        nonce=res_pq.nonce,
        server_nonce=res_pq.server_nonce,
        g=3,
        dh_prime=_TELEGRAM_DH_PRIME_BYTES,
        g_a=(_DH_PUBLIC_VALUE_BOUNDARY + 1).to_bytes(256, "big"),
        server_time=1_771_000_000,
    )
    answer_padding = b"\x00" * (-(20 + len(server_inner.serialize())) % 16)
    encrypted = encode_server_dh_answer(
        server_inner, new_nonce=inner.new_nonce, server_nonce=res_pq.server_nonce, padding=answer_padding
    )
    assert (
        decrypt_server_dh_answer(encrypted, new_nonce=inner.new_nonce, server_nonce=res_pq.server_nonce) == server_inner
    )
    client_inner = ClientDHInnerData(
        nonce=res_pq.nonce,
        server_nonce=res_pq.server_nonce,
        retry_id=0,
        g_b=(_DH_PUBLIC_VALUE_BOUNDARY + 2).to_bytes(256, "big"),
    )
    assert encode_client_dh_inner_data(client_inner).startswith(b"T\xb6Cf")
    auth_key = compute_auth_key(g_a=_DH_PUBLIC_VALUE_BOUNDARY + 1, b=7, dh_prime=_TELEGRAM_DH_PRIME)
    assert len(auth_key) == 256
    # The low nonce words 0x393a3b3c3d3e3f40 and 0x191a1b1c1d1e1f20 XOR to this salt
    assert server_salt(inner.new_nonce, res_pq.server_nonce) == 0x2020202020202060


def test_auth_key_exchange_rejects_weak_group_before_private_exponent() -> None:
    nonce = int.from_bytes(b"\x01" * 16, "little")
    server_nonce = 0x1112131415161718191A1B1C1D1E1F20
    new_nonce = int.from_bytes(b"\x01" * 32, "little")
    rsa_key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)
    transport = FakeDHTransport(
        rsa_key=rsa_key,
        server_inner=ServerDHInnerData(
            nonce=nonce,
            server_nonce=server_nonce,
            g=3,
            dh_prime=(7919).to_bytes(2, "big"),
            g_a=pow(3, 5, 7919).to_bytes(2, "big"),
            server_time=1_771_000_000,
        ),
        new_nonce=new_nonce,
    )
    requested_sizes: list[int] = []

    def random_bytes(size: int) -> bytes:
        requested_sizes.append(size)
        return b"\x01" * size

    exchange = AuthKeyExchange(transport, dc_id=2, rsa_keys=(rsa_key,), random_bytes=random_bytes)
    with pytest.raises(ValueError, match="2048-bit"):
        run(exchange.create_auth_key())
    assert transport.calls == 2
    assert 256 not in requested_sizes


def test_auth_key_exchange_validates_generated_public_value_before_send() -> None:
    nonce = int.from_bytes(b"\x01" * 16, "little")
    server_nonce = 0x1112131415161718191A1B1C1D1E1F20
    new_nonce = int.from_bytes(b"\x01" * 32, "little")
    rsa_key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)
    transport = FakeDHTransport(
        rsa_key=rsa_key,
        server_inner=ServerDHInnerData(
            nonce=nonce,
            server_nonce=server_nonce,
            g=3,
            dh_prime=_TELEGRAM_DH_PRIME_BYTES,
            g_a=(_TELEGRAM_DH_PRIME // 2).to_bytes(256, "big"),
            server_time=1_771_000_000,
        ),
        new_nonce=new_nonce,
    )

    def random_bytes(size: int) -> bytes:
        if size == 256:
            return b"\x01" + (b"\x00" * 255)
        return b"\x01" * size

    exchange = AuthKeyExchange(transport, dc_id=2, rsa_keys=(rsa_key,), random_bytes=random_bytes)
    with pytest.raises(ValueError, match="g_b"):
        run(exchange.create_auth_key())
    assert transport.calls == 2


@pytest.mark.parametrize(
    ("test_mode", "media_only", "expected_wire_dc"),
    [(False, False, 2), (False, True, -2), (True, False, 10002), (True, True, -10002)],
)
def test_auth_key_exchange_retries_valid_dh_gen_retry_with_fresh_exponent(
    monkeypatch: pytest.MonkeyPatch, test_mode: bool, media_only: bool, expected_wire_dc: int
) -> None:
    nonce = int.from_bytes(b"\x01" * 16, "little")
    server_nonce = int.from_bytes(b"\x02" * 16, "little")
    new_nonce = int.from_bytes(b"\x03" * 32, "little")
    rsa_key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)
    server_inner = ServerDHInnerData(
        nonce=nonce,
        server_nonce=server_nonce,
        g=3,
        dh_prime=_TELEGRAM_DH_PRIME_BYTES,
        g_a=(_DH_PUBLIC_VALUE_BOUNDARY + 1).to_bytes(256, "big"),
        server_time=1_771_000_000,
    )
    client_inners: list[ClientDHInnerData] = []

    class RetryTransport:
        def __init__(self) -> None:
            self.calls = 0

        async def send_unencrypted(self, body: bytes) -> bytes:
            del body
            self.calls += 1
            if self.calls == 1:
                return ResPQ(
                    nonce=nonce,
                    server_nonce=server_nonce,
                    pq=(17 * 23).to_bytes(2, "big"),
                    server_public_key_fingerprints=(rsa_key.fingerprint,),
                ).serialize()
            if self.calls == 2:
                padding = b"\x00" * (-(20 + len(server_inner.serialize())) % 16)
                return ServerDHParamsOk(
                    nonce=nonce,
                    server_nonce=server_nonce,
                    encrypted_answer=encode_server_dh_answer(
                        server_inner, new_nonce=new_nonce, server_nonce=server_nonce, padding=padding
                    ),
                ).serialize()
            if self.calls == 3:
                return (
                    encode_constructor_id(0x46DC1FB9)
                    + encode_int128(nonce)
                    + encode_int128(server_nonce)
                    + encode_int128(2)
                )
            if self.calls == 4:
                return serialize_dh_gen_ok(nonce, server_nonce, 1)
            raise AssertionError("unexpected exchange request")

    random_values = {16: iter((b"\x01" * 16,)), 32: iter((b"\x03" * 32,)), 256: iter((b"\x04" * 256, b"\x05" * 256))}

    def random_bytes(size: int) -> bytes:
        return next(random_values[size])

    wire_dc_ids: list[int] = []

    def capture_pq_inner(data: bytes, *args, **kwargs) -> bytes:
        wire_dc_ids.append(int.from_bytes(data[-4:], "little", signed=True))
        return b"encrypted-pq"

    monkeypatch.setattr("miniproto.auth.key_exchange.rsa_pad", capture_pq_inner)
    monkeypatch.setattr(
        "miniproto.auth.key_exchange.encrypt_client_dh_inner_data",
        lambda inner, **kwargs: client_inners.append(inner) or b"encrypted-client-dh",
    )
    monkeypatch.setattr("miniproto.auth.key_exchange.compute_new_nonce_hash", lambda _nonce, _key, number: number)

    result = run(
        AuthKeyExchange(
            RetryTransport(),
            dc_id=2,
            rsa_keys=(rsa_key,),
            test_mode=test_mode,
            media_only=media_only,
            random_bytes=random_bytes,
        ).create_auth_key()
    )

    assert result.dc_id == 2
    assert wire_dc_ids == [expected_wire_dc]
    assert len(client_inners) == 2
    assert client_inners[0].retry_id == 0
    assert client_inners[1].retry_id != 0
    assert client_inners[0].g_b != client_inners[1].g_b


def test_upsert_self_peer_preserves_chat_and_channel_with_same_numeric_id() -> None:
    peers = (
        PeerCacheEntry(id=42, kind="self", access_hash=1),
        PeerCacheEntry(id=42, kind="user", access_hash=2),
        PeerCacheEntry(id=42, kind="chat", access_hash=3),
        PeerCacheEntry(id=42, kind="channel", access_hash=4),
    )

    updated = _upsert_self_peer(peers, UserIdentity(id=42, access_hash=99))

    assert [(peer.kind, peer.access_hash) for peer in updated] == [("self", 99), ("chat", 3), ("channel", 4)]


def test_password_srp_rejects_weak_group_before_secret_derivation(monkeypatch: pytest.MonkeyPatch) -> None:
    def unexpected_secret_work(*args: object, **kwargs: object) -> bytes:
        raise AssertionError("invalid SRP parameters reached secret derivation")

    monkeypatch.setattr("miniproto.auth.password.hashlib.pbkdf2_hmac", unexpected_secret_work)
    monkeypatch.setattr("miniproto.auth.password.os.urandom", unexpected_secret_work)
    with pytest.raises(ValueError, match="2048-bit"):
        compute_check_password("secret", srp_password_state(p=7919, srp_b=3))


@pytest.mark.parametrize(
    "srp_b",
    [
        b"\x01" * 247,
        b"\x01" * 257,
        b"\x00" * 248,
        _TELEGRAM_DH_PRIME_BYTES,
        b"\x00" + (_TELEGRAM_DH_PRIME // 2).to_bytes(256, "big"),
    ],
)
def test_password_srp_rejects_invalid_b_encoding_or_range_before_secret_derivation(
    monkeypatch: pytest.MonkeyPatch, srp_b: bytes
) -> None:
    def unexpected_secret_work(*args: object, **kwargs: object) -> bytes:
        raise AssertionError("invalid SRP B reached secret derivation")

    monkeypatch.setattr("miniproto.auth.password.hashlib.pbkdf2_hmac", unexpected_secret_work)
    monkeypatch.setattr("miniproto.auth.password.os.urandom", unexpected_secret_work)
    with pytest.raises(ValueError, match="SRP B"):
        compute_check_password("secret", srp_password_state(srp_b=srp_b))


def test_password_srp_accepts_248_byte_b(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.auth.password.os.urandom", lambda size: b"\x01" * size)
    result = compute_check_password("secret", srp_password_state(srp_b=b"\x01" * 248))
    assert isinstance(result, types.InputCheckPasswordSRP)


def test_password_srp_rejects_generated_a_at_strong_boundary(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.auth.password.os.urandom", lambda size: (b"\x00" * (size - 1)) + b"\x01")
    with pytest.raises(ValueError, match="SRP A"):
        compute_check_password("secret", srp_password_state(srp_b=_TELEGRAM_DH_PRIME // 2))


def server_srp_challenge(password: bytes):
    """Compute the server-side verifier and proof independently from the client."""
    p = _TELEGRAM_DH_PRIME
    g = 3
    salt1, salt2 = b"salt-one", b"salt-two"

    def digest(*parts: bytes) -> bytes:
        return hashlib.sha256(b"".join(parts)).digest()

    def padded(value: int) -> bytes:
        return value.to_bytes(256, "big")

    ph1 = digest(salt2, digest(salt1, password, salt1), salt2)
    x = int.from_bytes(digest(salt2, hashlib.pbkdf2_hmac("sha512", ph1, salt1, 100_000), salt2), "big")
    verifier = pow(g, x, p)
    multiplier = int.from_bytes(digest(padded(p), padded(g)), "big")
    server_secret = int.from_bytes(bytes(range(256)), "big")
    public_b = padded((multiplier * verifier + pow(g, server_secret, p)) % p)

    def expected_proof(public_a: bytes) -> bytes:
        u = int.from_bytes(digest(public_a, public_b), "big")
        session_key = digest(padded(pow(int.from_bytes(public_a, "big") * pow(verifier, u, p), server_secret, p)))
        group_hash = bytes(a ^ b for a, b in zip(digest(padded(p)), digest(padded(g)), strict=True))
        return digest(group_hash, digest(salt1), digest(salt2), public_a, public_b, session_key)

    return srp_password_state(srp_b=public_b), expected_proof


def test_password_srp_matches_server_proof(monkeypatch: pytest.MonkeyPatch) -> None:
    private = bytes(range(255, -1, -1))
    monkeypatch.setattr("miniproto.auth.password.os.urandom", lambda size: private)
    state, expected_proof = server_srp_challenge(b"test-passphrase")
    result = compute_check_password("test-passphrase", state)
    assert isinstance(result, types.InputCheckPasswordSRP)
    assert pow(3, int.from_bytes(private, "big"), _TELEGRAM_DH_PRIME).to_bytes(256, "big") == result.A
    assert expected_proof(result.A) == result.M1


def test_password_state_requires_algorithm_for_configured_password():
    state = types.AccountPassword(
        has_password=True,
        new_algo=types.PasswordKdfAlgoUnknown(),
        new_secure_algo=types.SecurePasswordKdfAlgoUnknown(),
        secure_random=b"random",
    )
    with pytest.raises(ValueError, match="KDF"):
        compute_check_password("", state)


def test_phone_sign_in_uses_generated_requests_and_persists_user_identity() -> None:
    async def scenario() -> None:
        storage = auth_storage()

        def handler(request: object) -> object:
            if isinstance(request, functions.AuthSendCode):
                assert isinstance(request.settings, types.CodeSettings)
                assert request.phone_number == "+9996621234"
                return sent_code()
            if isinstance(request, functions.AuthSignIn):
                assert request.phone_code_hash == "hash-1"
                assert request.phone_code == "22222"
                return user_authorization(user_id=42)
            if isinstance(request, functions.UpdatesGetState):
                return types.UpdatesState(pts=10, qts=0, date=1_700_000_000, seq=4, unread_count=0)
            raise AssertionError(f"unexpected request {request!r}")

        client = FakeAuthClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage, dc_id=2), handler)
        result = await client.sign_in_phone("+9996621234", lambda: "22222")
        assert isinstance(result, types.AuthAuthorization)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.user is not None
        assert record.user.id == 42
        assert record.user.phone == "+9996621234"
        assert record.peers[0].kind == "self"
        assert [type(request) for request in client.requests] == [
            functions.AuthSendCode,
            functions.AuthSignIn,
            functions.UpdatesGetState,
        ]

    run(scenario())


def test_phone_sign_in_uses_password_callback_for_2fa() -> None:
    async def scenario() -> None:
        storage = auth_storage()
        password_values: list[str] = []
        state, expected_proof = server_srp_challenge(b"secret-password")

        def handler(request: object) -> object:
            if isinstance(request, functions.AuthSendCode):
                return sent_code()
            if isinstance(request, functions.AuthSignIn):
                raise RpcError("SESSION_PASSWORD_NEEDED", code=401)
            if isinstance(request, functions.AccountGetPassword):
                return state
            if isinstance(request, functions.AuthCheckPassword):
                assert isinstance(request.password, types.InputCheckPasswordSRP)
                assert expected_proof(request.password.A) == request.password.M1
                return user_authorization(user_id=77)
            if isinstance(request, functions.UpdatesGetState):
                return types.UpdatesState(pts=11, qts=0, date=1_700_000_002, seq=6, unread_count=0)
            raise AssertionError(f"unexpected request {request!r}")

        async def password_callback() -> str:
            password_values.append("called")
            return "secret-password"

        client = FakeAuthClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), handler)
        await client.sign_in_phone("+9996627777", lambda: "22222", password_callback)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.user is not None
        assert record.user.id == 77
        assert password_values == ["called"]
        assert [type(request) for request in client.requests] == [
            functions.AuthSendCode,
            functions.AuthSignIn,
            functions.AccountGetPassword,
            functions.AuthCheckPassword,
            functions.UpdatesGetState,
        ]

    run(scenario())


def test_phone_sign_in_requires_password_callback_when_2fa_is_enabled() -> None:
    async def scenario() -> None:
        def handler(request: object) -> object:
            if isinstance(request, functions.AuthSendCode):
                return sent_code()
            if isinstance(request, functions.AuthSignIn):
                raise RpcError("SESSION_PASSWORD_NEEDED", code=401)
            raise AssertionError(f"unexpected request {request!r}")

        client = FakeAuthClient(
            ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()), handler
        )
        with pytest.raises(PasswordRequired):
            await client.sign_in_phone("+9996627777", lambda: "22222")

    run(scenario())


def test_wrong_phone_code_maps_to_invalid_code() -> None:
    async def scenario() -> None:
        def handler(request: object) -> object:
            if isinstance(request, functions.AuthSendCode):
                return sent_code()
            if isinstance(request, functions.AuthSignIn):
                raise RpcError("PHONE_CODE_INVALID", code=400)
            raise AssertionError(f"unexpected request {request!r}")

        client = FakeAuthClient(
            ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()), handler
        )
        with pytest.raises(InvalidCode):
            await client.sign_in_phone("+9996621234", lambda: "00000")

    run(scenario())


def test_bot_sign_in_uses_generated_import_bot_authorization_and_persists_bot_user() -> None:
    async def scenario() -> None:
        storage = auth_storage()

        def handler(request: object) -> object:
            if isinstance(request, functions.AuthImportBotAuthorization):
                assert request.flags == 0
                assert request.api_id == 1
                assert request.api_hash == "hash"
                assert request.bot_auth_token == _sample_bot_token()
                return user_authorization(user_id=123, bot=True)
            if isinstance(request, functions.UpdatesGetState):
                return types.UpdatesState(pts=22, qts=0, date=1_700_000_001, seq=5, unread_count=0)
            raise AssertionError(f"unexpected request {request!r}")

        client = FakeAuthClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), handler)
        await client.sign_in_bot(_sample_bot_token())
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.user is not None
        assert record.user.is_bot
        assert record.user.username == "phase6bot"
        assert record.update_state.pts == 22
        assert [type(request) for request in client.requests] == [
            functions.AuthImportBotAuthorization,
            functions.UpdatesGetState,
        ]

    run(scenario())


def test_dc_options_env_and_migration_export_authorization() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                dc_id=2,
                auth_key=AuthKey(dc_id=2, key=b"k" * 256, key_id=123),
                user=UserIdentity(id=42, access_hash=9042, username="alice", phone="+9996621234"),
            )
        )
        exported = types.AuthExportedAuthorization(id=55, bytes=b"exported")

        def handler(request: object) -> object:
            if isinstance(request, functions.AuthExportAuthorization):
                assert request.dc_id == 4
                return exported
            raise AssertionError(f"unexpected request {request!r}")

        service = AuthService(ClientConfig(api_id=1, api_hash="hash"), storage, handler)
        raw_config = type(
            "RawConfig",
            (),
            {
                "this_dc": 2,
                "dc_options": (
                    types.DcOption(id=2, ip_address="149.154.167.50", port=443),
                    types.DcOption(id=4, ip_address="149.154.167.91", port=443, ipv6=True),
                ),
            },
        )()
        options = await service.persist_dc_options(raw_config)
        assert options == (
            DCOption(id=2, ip_address="149.154.167.50", port=443),
            DCOption(id=4, ip_address="149.154.167.91", port=443, ipv6=True),
        )
        assert dc_options_from_env({"MINIPROTO_TEST_DC5": "[2001:db8::5]:443"}) == (
            DCOption(id=5, ip_address="2001:db8::5", port=443, ipv6=True, static=True),
        )
        result = await service.handle_dc_migration(DatacenterMigration(4, kind="PHONE"))
        assert result == exported
        loaded = await storage.load()
        assert loaded is not None
        assert session_record_from_mapping(loaded).dc_id == 2

    run(scenario())


def test_auth_rpc_error_classification() -> None:
    assert isinstance(classify_rpc_error(RpcError("AUTH_KEY_UNREGISTERED", code=401)), AuthKeyNotFound)
    migration = classify_rpc_error(RpcError("USER_MIGRATE_4", code=303))
    assert isinstance(migration, DatacenterMigration)
    assert migration.dc_id == 4
    flood = classify_rpc_error(RpcError("FLOOD_WAIT_9", code=420))
    assert isinstance(flood, FloodWait)
    # Ordinary RPC flood waits are not transport-level 429s.
    assert not isinstance(flood, TransportFlood)
    assert flood.seconds == 9


def test_auth_key_not_found_recovery_clears_key_and_user_identity() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                dc_id=2,
                auth_key=AuthKey(dc_id=2, key=b"k" * 256, key_id=123),
                user=UserIdentity(id=42, access_hash=9042, username="alice", phone="+9996621234"),
            )
        )
        await clear_invalid_auth_key(storage, ClientConfig(api_id=1, api_hash="hash", dc_id=2))
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.auth_key is None
        assert record.user is None

    run(scenario())


class _PQTransport:
    def __init__(self, pq: bytes, *, known_key: bool = True) -> None:
        self.key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)
        self.pq = pq
        self.known_key = known_key
        self.calls = 0

    async def send_unencrypted(self, body: bytes) -> bytes:
        self.calls += 1
        assert self.calls == 1
        return ResPQ(
            nonce=int.from_bytes(body[4:20], "little"),
            server_nonce=2,
            pq=self.pq,
            server_public_key_fingerprints=(self.key.fingerprint,) if self.known_key else (),
        ).serialize()

    def exchange(self) -> AuthKeyExchange:
        return AuthKeyExchange(self, dc_id=2, rsa_keys=(self.key,))


@pytest.mark.parametrize("pq", [b"", b"\x00" * 8 + b"\x0f", b"\x01" + b"\x00" * 8])
def test_handshake_rejects_pq_width_before_factorization(pq: bytes, monkeypatch: pytest.MonkeyPatch) -> None:
    def forbidden_factorize(value: int) -> tuple[int, int]:
        pytest.fail(f"invalid wire pq reached factorization: {value}")

    monkeypatch.setattr(exchange_module, "factorize_pq", forbidden_factorize)
    transport = _PQTransport(pq)
    with pytest.raises(ValueError, match="between one and eight bytes"):
        asyncio.run(transport.exchange().create_auth_key())
    assert transport.calls == 1


def test_handshake_rejects_unknown_key_before_factorization(monkeypatch: pytest.MonkeyPatch) -> None:
    def forbidden_factorize(value: int) -> tuple[int, int]:
        pytest.fail(f"unknown key reached factorization: {value}")

    monkeypatch.setattr(exchange_module, "factorize_pq", forbidden_factorize)
    with pytest.raises(ValueError, match="known Telegram RSA key"):
        asyncio.run(_PQTransport(b"\x01\x87", known_key=False).exchange().create_auth_key())


@pytest.mark.parametrize("pq", [b"\x00" * 6 + b"\x01\x87", b"\xff" * 8])
def test_handshake_preserves_supported_eight_byte_values(pq: bytes, monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[int] = []

    def record_factorize(value: int) -> tuple[int, int]:
        seen.append(value)
        raise ValueError("factorization reached")

    monkeypatch.setattr(exchange_module, "factorize_pq", record_factorize)
    with pytest.raises(ValueError, match="factorization reached"):
        asyncio.run(_PQTransport(pq).exchange().create_auth_key())
    assert seen == [391 if pq[0] == 0 else 18_446_744_073_709_551_615]


@pytest.mark.parametrize("pq", [-1, 3, 1 << 64, (1 << 128) + 15])
def test_factorizers_reject_out_of_range_before_backend_work(pq: int, monkeypatch: pytest.MonkeyPatch) -> None:
    def forbidden_factor(value: int) -> int:
        pytest.fail(f"out-of-range pq reached arithmetic: {value}")

    monkeypatch.setattr(fallback, "_factor", forbidden_factor)
    monkeypatch.setattr(crypto_module, "_native_impl", SimpleNamespace(pq_factorize=forbidden_factor))
    for factorize in (fallback.pq_factorize, crypto_module.pq_factorize):
        with pytest.raises(ValueError, match="range"):
            factorize(pq)


@pytest.mark.parametrize("backend_name", ["miniproto._native_fallback", "miniproto._native"])
def test_factorizer_domain_and_telegram_vector(backend_name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    backend = pytest.importorskip(backend_name) if backend_name.endswith("._native") else import_module(backend_name)
    monkeypatch.setattr(crypto_module, "_native_impl", backend)
    # Telegram's published auth-key sample supplies these independent factors
    vectors = [(4, (2, 2)), (3_358_800_871_349_344_843, (1_786_331_737, 1_880_278_339)), (18_446_744_073_709_551_615, (3, 6_148_914_691_236_517_205))]  # fmt: skip
    for pq, expected in vectors:
        assert crypto_module.pq_factorize(pq) == expected
    with pytest.raises(ValueError, match="composite"):
        crypto_module.pq_factorize(18_446_744_073_709_551_557)
    with pytest.raises(ValueError, match="range"):
        crypto_module.pq_factorize(1 << 64)
    with pytest.raises((ValueError, OverflowError)):
        backend.pq_factorize(1 << 64)


@pytest.mark.parametrize("gcd_result, expected_calls", [(1, 6), (91, 2)])
def test_fallback_budget_covers_full_and_degenerate_retries(gcd_result: int, expected_calls: int, monkeypatch: pytest.MonkeyPatch) -> None:  # fmt: skip
    calls = 0

    def controlled_gcd(left: int, right: int) -> int:
        nonlocal calls
        assert right == 91
        calls += 1
        assert calls <= expected_calls
        return gcd_result

    monkeypatch.setattr(fallback, "_PQ_FACTOR_ATTEMPTS", 2)
    monkeypatch.setattr(fallback, "_PQ_FACTOR_ITERATIONS", 3)
    monkeypatch.setattr(fallback.math, "gcd", controlled_gcd)
    with pytest.raises(ValueError, match="work budget exhausted"):
        fallback.pq_factorize(91)
    assert calls == expected_calls


def test_handshake_factorization_allows_loop_progress_and_cancellation(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        loop = asyncio.get_running_loop()
        loop_thread = threading.get_ident()
        started = asyncio.Event()
        release = threading.Event()
        completed = threading.Event()
        transport = _PQTransport(b"\x01\x87")

        def controlled_factorize(pq: int) -> tuple[int, int]:
            assert pq == 391
            assert threading.get_ident() != loop_thread
            loop.call_soon_threadsafe(started.set)
            try:
                assert release.wait(5)
                return 17, 23
            finally:
                completed.set()

        monkeypatch.setattr(exchange_module, "factorize_pq", controlled_factorize)
        task = asyncio.create_task(transport.exchange().create_auth_key())
        try:
            await asyncio.wait_for(started.wait(), timeout=2)
            assert not completed.is_set()
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await asyncio.wait_for(task, timeout=2)
            assert not completed.is_set()
            assert transport.calls == 1
        finally:
            release.set()
            if not task.done():
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)

    asyncio.run(scenario())


def test_rsa_pad_decrypts_with_real_private_key():
    rsa = pytest.importorskip("cryptography.hazmat.primitives.asymmetric.rsa")
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    private = rsa.generate_private_key(public_exponent=65537, key_size=2048).private_numbers()
    public = RSAKey(private.public_numbers.n, private.public_numbers.e)
    payload = b"MTProto RSA_PAD test payload"
    encrypted = rsa_pad(payload, public)
    padded = pow(int.from_bytes(encrypted, "big"), private.d, public.modulus).to_bytes(256, "big")
    key_mask, ciphertext = padded[:32], padded[32:]

    def xor_bytes(a, b):
        return bytes(i ^ j for i, j in zip(a, b, strict=True))

    key = xor_bytes(key_mask, hashlib.sha256(ciphertext).digest())
    decrypt = Cipher(algorithms.AES(key), modes.ECB()).decryptor()  # noqa: S305 - individual AES blocks for the IGE test oracle
    previous_plain = previous_cipher = bytes(16)
    plain = bytearray()
    for offset in range(0, len(ciphertext), 16):
        cipher = ciphertext[offset : offset + 16]
        block = xor_bytes(decrypt.update(xor_bytes(cipher, previous_plain)), previous_cipher)
        plain.extend(block)
        previous_cipher, previous_plain = cipher, block
    padded_input = plain[:192][::-1]
    assert padded_input.startswith(payload)
    assert plain[192:] == hashlib.sha256(key + padded_input).digest()


@pytest.mark.parametrize("stage", ["params_fail", "wrong_nonce", "dh_gen_fail"])
def test_auth_exchange_handles_authenticated_rejections(stage):
    nonce = int.from_bytes(bytes([1]) * 16, "little")
    new_nonce = int.from_bytes(bytes([1]) * 32, "little")
    g_a = pow(3, int.from_bytes(bytes([7]) * 256, "little"), _TELEGRAM_DH_PRIME)
    inner = ServerDHInnerData(nonce, 9, 3, _TELEGRAM_DH_PRIME_BYTES, g_a.to_bytes(256, "big"), 1_700_000_000)
    key = RSAKey(modulus=(1 << 2048) - 159, exponent=1)

    class RejectionTransport(FakeDHTransport):
        async def send_unencrypted(self, body):
            if self.calls == 1 and stage in ("params_fail", "wrong_nonce"):
                from miniproto.auth.key_exchange import ServerDHParamsFail

                rejected_nonce = nonce + 1 if stage == "wrong_nonce" else nonce
                nonce_hash = int.from_bytes(hashlib.sha1(bytes([1]) * 32).digest()[4:20], "little")  # noqa: S324 - Telegram's nonce hash
                return ServerDHParamsFail(rejected_nonce, 9, nonce_hash).serialize()
            if self.calls == 2:
                b = int.from_bytes(bytes([1]) * 256, "little")
                shared = pow(g_a, b, _TELEGRAM_DH_PRIME).to_bytes(256, "big")
                aux = hashlib.sha1(shared).digest()[:8]  # noqa: S324 - Telegram's auth key auxiliary hash
                proof = hashlib.sha1(bytes([1]) * 32 + bytes([3]) + aux).digest()[4:20]  # noqa: S324 - Telegram's nonce hash
                return encode_constructor_id(0xA69DAE02) + encode_int128(nonce) + encode_int128(9) + proof
            return await super().send_unencrypted(body)

    transport = RejectionTransport(rsa_key=key, server_inner=inner, new_nonce=new_nonce)
    exchange = AuthKeyExchange(transport, dc_id=2, rsa_keys=(key,), random_bytes=lambda size: bytes([1]) * size)
    expected = {
        "wrong_nonce": "nonces do not match",
        "params_fail": "rejected req_DH_params",
        "dh_gen_fail": "rejected auth key generation",
    }
    with pytest.raises(ValueError, match=expected[stage]):
        run(exchange.create_auth_key())


def test_future_auth_tokens_survive_rotation_and_old_session_metadata():

    async def scenario():
        storage = InMemorySessionStorage(SessionRecord(dc_id=2, metadata={"future_auth_token": b"early"}))
        observed = []
        tokens = [index.to_bytes(2, "big") for index in range(22)]

        def handler(request):
            assert isinstance(request, functions.AuthSendCode)
            observed.append(list(request.settings.logout_tokens))
            return types.AuthSentCodeSuccess(
                authorization=types.AuthAuthorization(
                    user=user_authorization(user_id=42).user, future_auth_token=tokens[len(observed) - 1]
                )
            )

        service = AuthService(ClientConfig(api_id=1, api_hash="hash"), storage, handler)

        def unexpected_code():
            raise AssertionError("a successful auth.sendCode response does not require a code")

        for _ in tokens:
            await service.sign_in_phone("+9996627777", unexpected_code)
        assert observed[0] == [b"early"]
        assert observed[-1] == tokens[-21:-1]
        record = session_record_from_mapping(await storage.load() or {})
        assert record.metadata["future_auth_tokens"] == tokens[-20:]

    run(scenario())


def test_sent_code_success_reports_signup_required():
    from miniproto.errors import SignUpRequired

    returned = types.AuthSentCodeSuccess(authorization=types.AuthAuthorizationSignUpRequired())
    storage = InMemorySessionStorage()
    service = AuthService(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: returned)
    with pytest.raises(SignUpRequired):
        run(service.sign_in_phone("+9996627777", lambda: "unused"))
    assert run(storage.load()) is None


def test_simultaneous_auth_key_exchange_preserves_committed_key(monkeypatch):
    from miniproto.auth import bootstrap
    from miniproto.auth.key_exchange import AuthKeyExchangeResult

    async def scenario():
        storage = InMemorySessionStorage(SessionRecord(dc_id=2, auth_key=AuthKey(dc_id=3, key=b"old")))
        config = ClientConfig(dc_id=2, api_id=1, api_hash="hash")
        waiting = asyncio.Event()
        release = asyncio.Event()
        called = 0

        async def exchange(_self):
            nonlocal called
            called += 1
            index = called
            if index == 1:
                waiting.set()
                await release.wait()
            return AuthKeyExchangeResult(
                dc_id=2,
                auth_key=bytes([index]) * 256,
                auth_key_id=bytes(8),
                server_salt=index,
                time_offset=float(index),
            )

        monkeypatch.setattr(bootstrap.AuthKeyExchange, "create_auth_key", exchange)
        first = asyncio.create_task(bootstrap.ensure_auth_key(config, storage))
        await waiting.wait()
        await bootstrap.ensure_auth_key(config, storage)
        release.set()
        await first
        record = session_record_from_mapping(await storage.load() or {})
        assert record.auth_key is not None and record.auth_key.key == bytes([2]) * 256
        assert record.metadata["server_salt"] == 2

    run(scenario())
