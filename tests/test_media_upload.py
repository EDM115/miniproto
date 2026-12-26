from __future__ import annotations

import asyncio
import hashlib
import io
import threading
from collections.abc import AsyncIterator, Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, BinaryIO, cast

import pytest

import miniproto.media.upload as media_upload
from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    ClientDisconnected,
    DCOption,
    FloodWait,
    InMemorySessionStorage,
    Peer,
    RpcError,
    SessionRecord,
    encode_file_id,
    event_loop,
)
from miniproto.errors import classify_rpc_error
from miniproto.media import BIG_FILE_THRESHOLD, DEFAULT_CHUNK_SIZE, MediaUploadError, upload_file
from miniproto.media.retry import backoff_delay
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry

AUTH_KEY = b"m" * 256


@dataclass(slots=True)
class FakeInvoker:
    responses: list[object]
    requests: list[Any] = field(default_factory=list)
    kwargs: list[dict[str, object]] = field(default_factory=list)

    async def __call__(self, request: object, **kwargs: object) -> object:
        self.requests.append(request)
        self.kwargs.append(dict(kwargs))
        if not self.responses:
            raise AssertionError("fake invoker has no queued response")
        response = self.responses.pop(0)
        if isinstance(response, BaseException):
            raise response
        return response


@dataclass(slots=True)
class FakeSender:
    responses: list[object]
    requests: list[Any] = field(default_factory=list)
    is_connected: bool = True

    async def request(
        self,
        body: bytes | object,
        *,
        content_related: bool = True,
        retry_safe: bool,
        request_timeout: float | None = None,
    ) -> object:
        del content_related, retry_safe, request_timeout
        self.requests.append(body)
        if not self.responses:
            raise AssertionError("fake sender has no queued response")
        return self.responses.pop(0)

    async def disconnect(self) -> None:
        self.is_connected = False


def run(coro):
    return event_loop.run(coro)


def storage_with_auth() -> InMemorySessionStorage:
    return InMemorySessionStorage(
        SessionRecord(
            dc_id=2,
            auth_key=AuthKey(dc_id=2, key=AUTH_KEY, key_id=123),
            dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443),),
            peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),),
        )
    )


def inner_request(wrapped: object) -> object:
    if isinstance(wrapped, functions.InvokeWithoutUpdates):
        wrapped = wrapped.query
    if isinstance(wrapped, functions.InvokeWithLayer):
        assert isinstance(wrapped.query, functions.InitConnection)
        return wrapped.query.query
    return wrapped


@pytest.fixture
def upload_spools(monkeypatch: pytest.MonkeyPatch) -> Iterator[list[BinaryIO]]:
    original_temporary_file = media_upload.tempfile.TemporaryFile
    spools: list[BinaryIO] = []

    def retain_spool(*args: Any, **kwargs: Any) -> BinaryIO:
        spool = cast(BinaryIO, original_temporary_file(*args, **kwargs))
        spools.append(spool)
        return spool

    monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", retain_spool)
    try:
        yield spools
    finally:
        for spool in spools:
            spool.close()


def test_upload_file_closes_spool_when_part_cap_cannot_be_met(upload_spools: list[BinaryIO]) -> None:
    async def scenario() -> None:
        invoker = FakeInvoker([])
        with pytest.raises(MediaUploadError):
            await upload_file(invoker, iter((b"x" * (512 * 1024 + 1),)), part_size=1024, max_file_parts=1)
        assert invoker.requests == []
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


@pytest.mark.parametrize("await_registration", [False, True])
def test_upload_file_closes_spool_when_registration_fails(upload_spools: list[BinaryIO], await_registration: bool) -> None:  # fmt: skip
    async def scenario() -> None:
        failure = OSError("registration failed")

        async def fail_registration() -> None:
            raise failure

        class RegistrationInvoker:
            def register_transfer(self, size: int) -> object:
                assert size == 7
                if await_registration:
                    return fail_registration()
                raise failure

            async def __call__(self, request: object, **kwargs: object) -> object:
                raise AssertionError("registration failure must prevent part requests")

        with pytest.raises(OSError) as error:
            await upload_file(RegistrationInvoker(), iter((b"payload",)))
        assert error.value is failure
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


def test_upload_file_closes_spool_when_registration_is_cancelled(upload_spools: list[BinaryIO]) -> None:
    async def scenario() -> None:
        started = asyncio.Event()

        class RegistrationInvoker:
            async def register_transfer(self, size: int) -> None:
                assert size == 7
                started.set()
                await asyncio.Future()

            async def __call__(self, request: object, **kwargs: object) -> object:
                raise AssertionError("registration cancellation must prevent part requests")

        task = asyncio.create_task(upload_file(RegistrationInvoker(), iter((b"payload",))))
        await asyncio.wait_for(started.wait(), timeout=1.0)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


def test_upload_file_closes_spool_when_file_id_conversion_fails(upload_spools: list[BinaryIO]) -> None:
    class InvalidFileId:
        def __int__(self) -> int:
            raise ValueError("invalid file ID")

    async def scenario() -> None:
        invoker = FakeInvoker([])
        with pytest.raises(ValueError, match="invalid file ID"):
            await upload_file(invoker, iter((b"payload",)), file_id=cast(Any, InvalidFileId()))
        assert invoker.requests == []
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


@pytest.mark.parametrize("failure_stage", ["preparation", "setup", "transfer", "cancellation"])
def test_upload_file_preserves_original_failure_when_spool_close_fails(monkeypatch: pytest.MonkeyPatch, failure_stage: str) -> None:  # fmt: skip
    class CloseFailingSpool(io.BytesIO):
        def close(self) -> None:
            super().close()
            raise OSError("spool close failed")

    async def scenario() -> None:
        spool = CloseFailingSpool()
        monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *args, **kwargs: spool)
        failure = asyncio.CancelledError("registration cancelled") if failure_stage == "cancellation" else RuntimeError("upload failed")  # fmt: skip

        class FailingInvoker:
            def register_transfer(self, size: int) -> None:
                if failure_stage in {"setup", "cancellation"}:
                    raise failure

            async def __call__(self, request: object, **kwargs: object) -> object:
                raise failure

        def source() -> Iterator[bytes]:
            yield b"payload"
            if failure_stage == "preparation":
                raise failure

        try:
            with pytest.raises(type(failure)) as error:
                await upload_file(FailingInvoker(), source())
            assert error.value is failure
            assert spool.closed
        finally:
            io.BytesIO.close(spool)

    run(scenario())


def test_upload_file_does_not_report_success_when_spool_close_fails(monkeypatch: pytest.MonkeyPatch) -> None:
    class CloseFailingSpool(io.BytesIO):
        def close(self) -> None:
            super().close()
            raise OSError("spool close failed")

    async def scenario() -> None:
        spool = CloseFailingSpool()
        events: list[dict[str, object]] = []
        monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *args, **kwargs: spool)
        monkeypatch.setattr(media_upload, "emit_event", lambda *args, **fields: events.append(fields))
        try:
            with pytest.raises(OSError, match="spool close failed"):
                await upload_file(FakeInvoker([types.BoolTrue()]), iter((b"payload",)))
            assert spool.closed
            assert not any(event.get("outcome") == "success" for event in events)
        finally:
            io.BytesIO.close(spool)

    run(scenario())


@pytest.mark.parametrize("failure_stage", ["setup", "transfer", "cancellation"])
def test_upload_file_leaves_borrowed_reader_open_on_failure(failure_stage: str) -> None:
    async def scenario() -> None:
        failure = asyncio.CancelledError("upload cancelled") if failure_stage == "cancellation" else RuntimeError("upload failed")  # fmt: skip

        class FailingInvoker:
            def register_transfer(self, size: int) -> None:
                if failure_stage == "setup":
                    raise failure

            async def __call__(self, request: object, **kwargs: object) -> object:
                raise failure

        with io.BytesIO(b"payload") as reader:
            with pytest.raises(type(failure)) as error:
                await upload_file(FailingInvoker(), reader)
            assert error.value is failure
            assert not reader.closed

    run(scenario())


@pytest.mark.parametrize("available", [0, 1024, 1025, 2048])
@pytest.mark.parametrize("big", [False, True])
def test_upload_file_rejects_premature_eof(monkeypatch: pytest.MonkeyPatch, available: int, big: bool) -> None:
    class TruncatedReader(io.BytesIO):
        def read(self, size: int | None = -1, /) -> bytes:
            remaining = available - self.tell()
            requested = remaining if size is None or size < 0 else min(size, remaining)
            return super().read(max(0, requested))

    async def scenario() -> None:
        if big:
            monkeypatch.setattr(media_upload, "BIG_FILE_THRESHOLD", 2048)
        invoker = FakeInvoker([types.BoolTrue()] * 3)
        with TruncatedReader(b"a" * 1024 + b"b" * 1024 + b"z") as reader:
            with pytest.raises(MediaUploadError):
                await asyncio.wait_for(upload_file(invoker, reader, part_size=1024, concurrency=1), timeout=1.0)
            assert not reader.closed

    run(scenario())


@pytest.mark.parametrize("async_reader", [False, True])
@pytest.mark.parametrize("big", [False, True])
def test_upload_file_fills_parts_across_nonuniform_short_reads(monkeypatch: pytest.MonkeyPatch, async_reader: bool, big: bool) -> None:  # fmt: skip
    class ShortReader(io.BytesIO):
        def __init__(self, payload: bytes) -> None:
            super().__init__(payload)
            self.read_sizes = iter((3, 509, 700, 17, 900, 2, 111, 1))

        def read(self, size: int | None = -1, /) -> bytes:
            if size is None or size < 0:
                return super().read(next(self.read_sizes, -1))
            return super().read(min(size, next(self.read_sizes, size)))

    class AsyncShortReader(ShortReader):
        # upload_file explicitly supports awaited read methods on seekable readers
        async def read(self, size: int | None = -1, /) -> bytes:  # ty: ignore[incompatible-method-override]
            return ShortReader.read(self, size)

    async def scenario() -> None:
        if big:
            monkeypatch.setattr(media_upload, "BIG_FILE_THRESHOLD", 2048)
        prefix = b"skipped-prefix"
        payload = b"a" * 1024 + b"bc" * 512 + b"tail"
        invoker = FakeInvoker([types.BoolTrue()] * 3)
        progress: list[tuple[int, int | None]] = []
        reader_type = AsyncShortReader if async_reader else ShortReader
        with reader_type(prefix + payload) as reader:
            reader.seek(len(prefix))
            result = await upload_file(invoker, reader, part_size=1024, concurrency=2, file_id=11, progress=lambda current, total: progress.append((current, total)))  # fmt: skip
            assert not reader.closed
            assert reader.tell() == len(prefix) + len(payload)
        assert {request.file_part: request.bytes for request in invoker.requests} == {0: b"a" * 1024, 1: b"bc" * 512, 2: b"tail"}  # fmt: skip
        assert result.size == 2052
        assert result.parts == result.input_file.parts == len(invoker.requests) == 3
        assert progress[-1] == (2052, 2052)
        if big:
            assert isinstance(result.input_file, types.InputFileBig)
            assert result.md5_checksum is None
            assert all(isinstance(request, functions.UploadSaveBigFilePart) and request.file_total_parts == 3 for request in invoker.requests)  # fmt: skip
        else:
            assert isinstance(result.input_file, types.InputFile)
            checksum = hashlib.md5(payload, usedforsecurity=False).hexdigest()
            assert result.md5_checksum == result.input_file.md5_checksum == checksum

    run(scenario())


def test_upload_file_defaults_to_45s_part_timeout() -> None:
    async def scenario() -> None:
        invoker = FakeInvoker([types.BoolTrue()])
        await upload_file(invoker, b"payload", file_name="t.bin")
        assert invoker.kwargs[0]["request_timeout"] == 45.0
        # An explicit timeout still wins.
        explicit = FakeInvoker([types.BoolTrue()])
        await upload_file(explicit, b"payload", file_name="t.bin", request_timeout=10.0)
        assert explicit.kwargs[0]["request_timeout"] == 10.0

    run(scenario())


def test_upload_file_rejects_part_size_that_does_not_divide_512_kib() -> None:
    async def scenario() -> None:
        with pytest.raises(ValueError, match="divide 512 KiB"):
            await upload_file(FakeInvoker([]), b"payload", part_size=3 * 1024)

    run(scenario())


def test_upload_file_propagates_reader_errors_without_hanging() -> None:
    class ExplodingReader:
        # Reports a two-part file; the second read explodes.
        def __init__(self) -> None:
            self.calls = 0
            self.position = 0

        def read(self, size: int) -> bytes:
            self.calls += 1
            if self.calls > 1:
                raise OSError("disk detached")
            return b"x" * size

        def seek(self, offset: int, whence: int = 0) -> int:
            self.position = DEFAULT_CHUNK_SIZE * 2 if whence == 2 else offset
            return self.position

        def tell(self) -> int:
            return self.position

        def seekable(self) -> bool:
            return True

    async def scenario() -> None:
        invoker = FakeInvoker([types.BoolTrue(), types.BoolTrue()])
        with pytest.raises(OSError, match="disk detached"):
            await upload_file(invoker, cast(Any, ExplodingReader()), file_name="boom.bin")

    run(scenario())


def test_upload_file_cancels_pending_part_tasks_when_outer_upload_is_cancelled(upload_spools: list[BinaryIO]) -> None:
    async def scenario() -> None:
        started = asyncio.Event()
        active = 0
        cancelled = 0

        async def invoke(request: object, **kwargs: object) -> object:
            nonlocal active, cancelled
            del request, kwargs
            active += 1
            if active >= 2:
                started.set()
            try:
                await asyncio.sleep(60)
            finally:
                cancelled += 1

        task = asyncio.create_task(upload_file(invoke, iter((b"x" * (4 * 1024),)), part_size=1024, concurrency=2))
        await asyncio.wait_for(started.wait(), timeout=1.0)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert cancelled >= 2
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


def test_upload_file_uses_small_file_parts_and_md5() -> None:
    async def scenario() -> None:
        payload = b"a" * DEFAULT_CHUNK_SIZE + b"xyz"
        progress: list[tuple[int, int | None]] = []
        invoker = FakeInvoker([types.BoolTrue(), types.BoolTrue()])
        result = await upload_file(
            invoker,
            payload,
            file_name="small.bin",
            progress=lambda current, total: progress.append((current, total)),
            file_id=5,
        )
        assert isinstance(result.input_file, types.InputFile)
        assert result.input_file.id == 5
        assert result.input_file.parts == 2
        assert result.input_file.name == "small.bin"
        assert result.input_file.md5_checksum == hashlib.md5(payload, usedforsecurity=False).hexdigest()
        assert [type(request) for request in invoker.requests] == [
            functions.UploadSaveFilePart,
            functions.UploadSaveFilePart,
        ]
        assert invoker.requests[0].file_part == 0
        assert invoker.requests[0].bytes == payload[:DEFAULT_CHUNK_SIZE]
        assert invoker.requests[1].file_part == 1
        assert invoker.requests[1].bytes == b"xyz"
        assert progress == [(DEFAULT_CHUNK_SIZE, len(payload)), (len(payload), len(payload))]

    run(scenario())


def test_upload_file_uses_big_file_branch() -> None:
    async def scenario() -> None:
        payload = b"b" * (BIG_FILE_THRESHOLD + 1)
        parts = (len(payload) + DEFAULT_CHUNK_SIZE - 1) // DEFAULT_CHUNK_SIZE
        invoker = FakeInvoker([types.BoolTrue()] * parts)
        result = await upload_file(invoker, payload, file_name="big.bin", file_id=6)
        assert isinstance(result.input_file, types.InputFileBig)
        assert result.big is True
        assert result.md5_checksum is None
        assert result.parts == parts
        assert all(isinstance(request, functions.UploadSaveBigFilePart) for request in invoker.requests)
        assert invoker.requests[0].file_total_parts == parts
        assert invoker.requests[-1].file_part == parts - 1

    run(scenario())


def test_upload_file_grows_part_size_to_respect_max_file_parts() -> None:
    async def scenario() -> None:
        payload = b"c" * (5 * 1024)
        invoker = FakeInvoker([types.BoolTrue(), types.BoolTrue(), types.BoolTrue()])
        result = await upload_file(
            invoker, payload, file_name="capped.bin", part_size=1024, max_file_parts=4, file_id=12
        )
        assert result.part_size == 2048
        assert result.parts == 3
        assert [len(request.bytes) for request in invoker.requests] == [2048, 2048, 1024]

    run(scenario())


def test_client_reads_upload_limit_parts_from_app_config() -> None:
    async def scenario() -> None:
        config = types.HelpAppConfig(
            hash=123,
            config=types.JsonObject(
                value=(
                    types.JsonObjectValue(key="upload_max_fileparts", value=types.JsonNumber(value=4096.0)),
                    types.JsonObjectValue(
                        key="small_queue_max_active_operations_count", value=types.JsonNumber(value=7.0)
                    ),
                    types.JsonObjectValue(
                        key="large_queue_max_active_operations_count", value=types.JsonNumber(value=3.0)
                    ),
                )
            ),
        )
        sender = FakeSender([config])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        client._sender = sender
        await client.connect()
        assert await client._upload_limit_parts_from_app_config() == 4096
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.HelpGetAppConfig)
        assert request.hash == 0
        assert client._media_schedulers.download_small_limit == 7
        assert client._media_schedulers.download_large_limit == 3

    run(scenario())


def test_upload_file_spools_unknown_size_iterables_and_retries_false_parts(
    upload_spools: list[BinaryIO], monkeypatch
) -> None:
    monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))

    async def scenario() -> None:
        invoker = FakeInvoker([types.BoolFalse(), types.BoolTrue()])
        source = (chunk for chunk in (b"ab", b"cd"))
        result = await upload_file(invoker, source, file_name="stream.bin", part_size=1024, file_id=7)
        assert isinstance(result.input_file, types.InputFile)
        assert result.size == 4
        assert [request.file_part for request in invoker.requests] == [0, 0]
        assert invoker.requests[0].bytes == b"abcd"
        assert len(upload_spools) == 1
        assert upload_spools[0].closed

    run(scenario())


@pytest.mark.parametrize("file_id", [-(1 << 63) - 1, 1 << 63])
def test_upload_rejects_file_ids_outside_tl_long_before_transmission(file_id: int) -> None:
    invoke = FakeInvoker([])
    with pytest.raises(ValueError, match="file_id"):
        run(upload_file(invoke, b"x", file_id=file_id))
    assert not invoke.requests


def test_streamed_upload_sends_full_part_before_reading_eof_and_retries_final_marker(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def scenario() -> None:
        monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))
        accepted = asyncio.Event()
        requests: list[functions.UploadSaveBigFilePart] = []
        progress: list[tuple[int, int | None]] = []

        async def chunks() -> AsyncIterator[bytes]:
            yield b"a" * 1024
            await accepted.wait()

        async def invoke(request: object, **kwargs: object) -> object:
            assert isinstance(request, functions.UploadSaveBigFilePart)
            requests.append(request)
            if request.file_total_parts == -1:
                accepted.set()
                return True
            return len(requests) == 3

        result = await asyncio.wait_for(
            upload_file(
                invoke,
                chunks(),
                streaming=True,
                file_id=-7,
                part_size=1024,
                max_file_parts=1,
                progress=lambda count, total: progress.append((count, total)),
            ),
            2,
        )
        assert [(r.file_part, r.file_total_parts, r.bytes) for r in requests] == [
            (0, -1, b"a" * 1024),
            (1, 1, b""),
            (1, 1, b""),
        ]
        assert result.parts == result.input_file.parts == 1
        assert result.size == 1024 and result.big and result.md5_checksum is None
        assert progress == [(1024, None), (1024, 1024)]

    run(scenario())


def test_streamed_sync_iterator_does_not_block_active_uploads() -> None:
    accepted = threading.Event()
    event_loop_thread = threading.get_ident()

    def chunks() -> Iterator[bytes]:
        assert threading.get_ident() != event_loop_thread
        yield b"x" * 1024
        assert accepted.wait(2)
        yield b"tail"

    async def invoke(request: Any, **kwargs: object) -> object:
        await asyncio.sleep(0)
        if request.file_part == 0:
            accepted.set()
        return True

    result = run(upload_file(invoke, chunks(), streaming=True, part_size=1024, concurrency=2))
    assert result.parts == 2 and result.size == 1028


def test_streamed_upload_failure_cancels_stalled_source_before_finalization() -> None:
    async def scenario() -> None:
        blocked = asyncio.Event()
        unwound = asyncio.Event()
        error = RpcError("FILE_PART_INVALID", code=400)

        async def source() -> AsyncIterator[bytes]:
            yield b"a" * 1024
            blocked.set()
            try:
                await asyncio.Event().wait()
            finally:
                unwound.set()

        async def invoke(request: object, **kwargs: object) -> object:
            await blocked.wait()
            raise error

        with pytest.raises(RpcError) as caught:
            await asyncio.wait_for(upload_file(invoke, source(), part_size=1024, streaming=True), 2)
        assert caught.value is error
        assert unwound.is_set()

    run(scenario())


def test_streamed_upload_cancellation_joins_active_parts() -> None:
    async def scenario() -> None:
        active: set[int] = set()
        started = asyncio.Event()

        async def invoke(request: Any, **kwargs: object) -> object:
            assert request.file_total_parts == -1
            active.add(request.file_part)
            if len(active) == 2:
                started.set()
            try:
                await asyncio.Event().wait()
            finally:
                active.remove(request.file_part)

        transfer = asyncio.create_task(
            upload_file(invoke, iter((b"z" * 8192,)), streaming=True, concurrency=2, part_size=1024)
        )
        await asyncio.wait_for(started.wait(), 2)
        assert active == {0, 1}
        transfer.cancel()
        with pytest.raises(asyncio.CancelledError):
            await transfer
        assert not active

    run(scenario())


def test_upload_file_retries_transient_part_exceptions_at_media_layer(monkeypatch) -> None:
    monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))

    async def scenario() -> None:
        invoker = FakeInvoker([ClientDisconnected("sender disconnected"), types.BoolTrue()])
        result = await upload_file(invoker, b"abc", part_size=1024, max_retries=1, file_id=8)
        assert result.size == 3
        assert [request.file_part for request in invoker.requests] == [0, 0]

    run(scenario())


def test_upload_file_does_not_retry_non_transient_rpc_errors() -> None:
    async def scenario() -> None:
        requests: list[object] = []

        async def invoke(request: object, **kwargs: object) -> object:
            del kwargs
            requests.append(request)
            raise RpcError("FILE_PART_INVALID", code=400)

        with pytest.raises(RpcError, match="FILE_PART_INVALID"):
            await upload_file(invoke, b"abc", part_size=1024, max_retries=3)
        assert len(requests) == 1

    run(scenario())


def test_upload_file_sleeps_and_retries_flood_waits_within_threshold(monkeypatch) -> None:
    monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))

    async def scenario() -> None:
        invoker = FakeInvoker([classify_rpc_error(RpcError("FLOOD_PREMIUM_WAIT_0", code=420)), types.BoolTrue()])
        result = await upload_file(invoker, b"abc", part_size=1024, max_retries=1, file_id=9)
        assert result.size == 3
        assert [request.file_part for request in invoker.requests] == [0, 0]
        # The media layer owns flood sleeping: client-level sleeping must be disabled.
        assert all(kwargs["flood_sleep_threshold"] == 0 for kwargs in invoker.kwargs)

    run(scenario())


def test_upload_file_floods_do_not_consume_the_transient_retry_budget(monkeypatch) -> None:
    monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))

    async def scenario() -> None:
        # Four flood waits on one part must not exhaust a non-flood retry budget of max_retries=1
        invoker = FakeInvoker([FloodWait(0), FloodWait(0), FloodWait(0), FloodWait(0), types.BoolTrue()])
        result = await upload_file(invoker, b"abc", part_size=1024, max_retries=1, file_id=9)
        assert result.size == 3
        assert [request.file_part for request in invoker.requests] == [0, 0, 0, 0, 0]

    run(scenario())


def test_upload_flood_retry_sleep_only_uses_large_floor_for_zero_wait(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        sleeps: list[float] = []

        async def sleep(delay: float) -> None:
            sleeps.append(delay)

        jitter_args: list[tuple[float, float]] = []

        def uniform(low: float, high: float) -> float:
            jitter_args.append((low, high))
            return high

        monkeypatch.setattr("miniproto.media.upload.asyncio.sleep", sleep)
        monkeypatch.setattr("miniproto.media.upload.random.uniform", uniform)
        await media_upload._sleep_before_retry(FloodWait(2), 0, big=True)
        await media_upload._sleep_before_retry(FloodWait(0), 0, big=True)
        assert jitter_args == [(0.0, 0.3), (0.0, 0.3)]
        assert sleeps[0] == pytest.approx(2.3)
        assert sleeps[1] == pytest.approx(1.3)

    run(scenario())


def test_upload_file_aborts_on_flood_wait_beyond_threshold() -> None:
    async def scenario() -> None:
        invoker = FakeInvoker([FloodWait(60)])
        with pytest.raises(FloodWait):
            await upload_file(invoker, b"abc", part_size=1024, max_retries=3)
        assert len(invoker.requests) == 1

    run(scenario())


def test_upload_file_flood_threshold_is_a_hard_cap_override() -> None:
    async def scenario() -> None:
        invoker = FakeInvoker([FloodWait(0)])
        with pytest.raises(FloodWait):
            await upload_file(invoker, b"abc", part_size=1024, max_retries=3, flood_sleep_threshold=None)
        assert len(invoker.requests) == 1

    run(scenario())


def test_backoff_delay_grows_exponentially_with_jitter_and_cap(monkeypatch: pytest.MonkeyPatch) -> None:
    for endpoint, expected in ((0, (0.4, 0.8, 1.6, 8.0)), (1, (0.6, 1.2, 2.4, 12.0))):
        monkeypatch.setattr("miniproto.media.retry.random.uniform", lambda low, high, endpoint=endpoint: (low, high)[endpoint])  # fmt: skip
        assert [backoff_delay(attempt) for attempt in (0, 1, 2, 30)] == pytest.approx(expected)


def test_upload_retry_backoff_sleeps_nonzero_delay(monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        sleeps: list[float] = []

        original_sleep = asyncio.sleep

        async def recording_sleep(delay: float) -> None:
            sleeps.append(delay)
            await original_sleep(0)

        monkeypatch.setattr("miniproto.media.upload.asyncio.sleep", recording_sleep)
        invoker = FakeInvoker(
            [ClientDisconnected("sender disconnected"), ClientDisconnected("sender disconnected"), types.BoolTrue()]
        )
        result = await upload_file(invoker, b"abc", part_size=1024, max_retries=2, file_id=10)
        assert result.size == 3
        retry_sleeps = [delay for delay in sleeps if delay > 0]
        assert len(retry_sleeps) == 2
        # Second retry must back off further than the first (0.5s * 2^attempt +/- 20%).
        assert retry_sleeps[1] > retry_sleeps[0]

    run(scenario())


def test_upload_file_raises_after_missing_part_retries_are_exhausted(monkeypatch) -> None:
    monkeypatch.setattr(media_upload, "_sleep_before_retry", lambda *args, **kwargs: asyncio.sleep(0))

    async def scenario() -> None:
        invoker = FakeInvoker([types.BoolFalse(), types.BoolFalse()])
        with pytest.raises(MediaUploadError):
            await upload_file(invoker, b"abc", part_size=1024, max_retries=1)

    run(scenario())


def test_upload_file_enforces_memory_ceiling() -> None:
    async def scenario() -> None:
        with pytest.raises(ValueError, match="max_buffer_size"):
            await upload_file(bad_invoker, b"abc", part_size=1024, concurrency=2, max_buffer_size=1024)

    async def bad_invoker(request: object, **kwargs: object) -> object:
        raise AssertionError("upload should validate before invoking")

    run(scenario())


def test_client_send_file_uploads_and_sends_generated_media_request() -> None:
    async def scenario() -> None:
        document = types.Document(
            id=100,
            access_hash=200,
            file_reference=b"ref",
            date=1_700_000_000,
            mime_type="text/plain",
            size=5,
            dc_id=2,
            attributes=(types.DocumentAttributeFilename(file_name="note.txt"),),
        )
        raw_media = types.MessageMediaDocument(document=document)
        sender = FakeSender(
            [
                types.BoolTrue(),
                types.UpdateShortSentMessage(id=300, pts=1, pts_count=1, date=1_700_000_001, media=raw_media),
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        client._sender = sender
        await client.connect()
        message = await client.send_file(
            "@alice",
            b"hello",
            file_name="note.txt",
            caption="see **file**",
            parse_mode="markdown-lite",
            random_id=9,
            media_lanes=0,
        )
        upload_request = inner_request(sender.requests[0])
        send_request = inner_request(sender.requests[1])
        assert isinstance(upload_request, functions.UploadSaveFilePart)
        assert upload_request.bytes == b"hello"
        assert isinstance(send_request, functions.MessagesSendMedia)
        assert isinstance(send_request.peer, types.InputPeerUser)
        assert isinstance(send_request.media, types.InputMediaUploadedDocument)
        assert isinstance(send_request.media.file, types.InputFile)
        assert send_request.media.file.name == "note.txt"
        assert send_request.media.mime_type == "text/plain"
        assert send_request.media.attributes == (types.DocumentAttributeFilename(file_name="note.txt"),)
        assert send_request.message == "see file"
        assert send_request.entities == (types.MessageEntityBold(offset=4, length=4),)
        assert send_request.random_id == 9
        assert message.id == 300
        assert message.peer == Peer(id=7, kind="user", access_hash=77)
        assert message.media is not None
        assert message.media.file_name == "note.txt"
        assert message.media.location == types.InputDocumentFileLocation(
            id=100, access_hash=200, file_reference=b"ref", thumb_size=""
        )

    run(scenario())


def test_client_send_file_uses_dedicated_media_lanes() -> None:
    async def scenario() -> None:
        document = types.Document(
            id=101,
            access_hash=201,
            file_reference=b"ref",
            date=1_700_000_000,
            mime_type="application/octet-stream",
            size=2048,
            dc_id=2,
            attributes=(types.DocumentAttributeFilename(file_name="lanes.bin"),),
        )
        raw_media = types.MessageMediaDocument(document=document)
        main_sender = FakeSender(
            [types.UpdateShortSentMessage(id=301, pts=1, pts_count=1, date=1_700_000_001, media=raw_media)]
        )
        lane_senders = [FakeSender([types.BoolTrue()]), FakeSender([types.BoolTrue()])]
        built_senders: list[FakeSender] = []

        def sender_factory(record: SessionRecord) -> FakeSender:
            del record
            sender = lane_senders[len(built_senders)]
            built_senders.append(sender)
            return sender

        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        client._sender = main_sender
        client._sender_factory = sender_factory
        await client.connect()
        message = await client.send_file(
            "@alice", b"a" * 1024 + b"b" * 1024, file_name="lanes.bin", part_size=1024, concurrency=2, random_id=10
        )
        assert message.id == 301
        assert built_senders == lane_senders
        assert [len(sender.requests) for sender in lane_senders] == [1, 1]
        assert len(main_sender.requests) == 1
        upload_requests: list[functions.UploadSaveFilePart] = []
        for request in (inner_request(sender.requests[0]) for sender in lane_senders):
            assert isinstance(request, functions.UploadSaveFilePart)
            upload_requests.append(request)
        assert {request.file_part: request.bytes for request in upload_requests} == {0: b"a" * 1024, 1: b"b" * 1024}
        assert isinstance(inner_request(main_sender.requests[0]), functions.MessagesSendMedia)

    run(scenario())


def test_client_send_file_reuses_miniproto_file_id_without_upload() -> None:
    async def scenario() -> None:
        document = types.Document(
            id=102,
            access_hash=202,
            file_reference=b"existing-ref",
            date=1_700_000_000,
            mime_type="application/octet-stream",
            size=4096,
            dc_id=2,
            attributes=(types.DocumentAttributeFilename(file_name="existing.bin"),),
        )
        file_id = encode_file_id(document)
        raw_media = types.MessageMediaDocument(document=document)
        sender = FakeSender(
            [types.UpdateShortSentMessage(id=302, pts=1, pts_count=1, date=1_700_000_001, media=raw_media)]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        client._sender = sender
        await client.connect()
        message = await client.send_file("@alice", file_id, caption="reuse", random_id=11)
        assert message.id == 302
        assert len(sender.requests) == 1
        send_request = inner_request(sender.requests[0])
        assert isinstance(send_request, functions.MessagesSendMedia)
        assert isinstance(send_request.media, types.InputMediaDocument)
        assert isinstance(send_request.media.id, types.InputDocument)
        assert send_request.media.id.id == document.id
        assert send_request.media.id.access_hash == document.access_hash
        assert send_request.media.id.file_reference == document.file_reference

    run(scenario())


def test_client_streaming_is_document_only() -> None:
    async def scenario() -> None:
        sender = FakeSender(
            [types.BoolTrue(), types.UpdateShortSentMessage(id=30, pts=1, pts_count=1, date=1_700_000_001)]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        client._sender = sender
        await client.connect()
        try:
            with pytest.raises(ValueError, match="streaming"):
                await client.send_file("@alice", iter((b"photo",)), as_photo=True, streaming=True, media_lanes=0)
            assert not sender.requests
            await client.send_file(
                "@alice", iter((b"abc",)), file_name="clip.mp4", streaming=True, media_lanes=0, file_id=9
            )
            upload, send = map(inner_request, sender.requests)
            assert upload == functions.UploadSaveBigFilePart(file_id=9, file_part=0, file_total_parts=1, bytes=b"abc")
            assert isinstance(send, functions.MessagesSendMedia)
            assert isinstance(send.media, types.InputMediaUploadedDocument)
            assert send.media.file == types.InputFileBig(id=9, parts=1, name="clip.mp4")
        finally:
            await client.disconnect()

    run(scenario())


def test_client_send_file_rejects_unknown_options() -> None:
    async def scenario() -> None:
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_auth()))
        with pytest.raises(TypeError, match="unsupported send_file options"):
            await client.send_file("@alice", b"hello", unsupported=True)

    run(scenario())


MAX_PART_BYTES = 512 * 1024


SOURCE_KINDS = ("reader", "async_reader", "iterable", "async_iterable")


class RecordingSpool(io.BytesIO):
    def __init__(self) -> None:
        super().__init__()
        self.written = 0
        self.writes = 0

    def write(self, buffer: Any, /) -> int:
        self.written += len(buffer)
        self.writes += 1
        return super().write(buffer)


@pytest.fixture
def spool(monkeypatch: pytest.MonkeyPatch) -> Iterator[RecordingSpool]:
    temporary = RecordingSpool()
    monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *args, **kwargs: temporary)
    try:
        yield temporary
    finally:
        io.BytesIO.close(temporary)


@dataclass
class SourceProbe:
    chunks: Iterator[bytes]
    consumed: int = 0
    calls: int = 0
    closed: bool = False
    pending: bytes = b""
    on_chunk: Callable[[], None] | None = None
    read_sizes: list[int] = field(default_factory=list)

    def observe(self, payload: bytes) -> bytes:
        self.consumed += len(payload)
        self.calls += 1
        if self.on_chunk is not None:
            self.on_chunk()
        return payload

    def read(self, size: int) -> bytes:
        self.read_sizes.append(size)
        if not self.pending:
            self.pending = next(self.chunks, b"")
        payload, self.pending = self.pending[:size], self.pending[size:]
        return self.observe(payload)

    def iterate(self) -> Iterator[bytes]:
        for chunk in self.chunks:
            yield self.observe(chunk)

    def close(self) -> None:
        self.closed = True

    def source(self, kind: str) -> Any:
        if kind == "reader":
            return self
        if kind == "async_reader":
            probe = self

            class AsyncReader:
                async def read(self, size: int) -> bytes:
                    return probe.read(size)

                def close(self) -> None:
                    probe.close()

            return AsyncReader()
        if kind == "async_iterable":

            async def chunks() -> AsyncIterator[bytes]:
                for chunk in self.iterate():
                    yield chunk

            return chunks()
        return self.iterate()


@dataclass
class InvokerProbe:
    registered: list[int] = field(default_factory=list)
    parts: dict[int, bytes] = field(default_factory=dict)

    def register_transfer(self, size: int) -> None:
        self.registered.append(size)

    async def __call__(self, request: object, **kwargs: object) -> bool:
        assert isinstance(request, functions.UploadSaveFilePart)
        self.parts[request.file_part] = request.bytes
        return True


@pytest.mark.parametrize("kind", SOURCE_KINDS)
@pytest.mark.parametrize("length", [13, 1024, 2048, 2053, 5123])
def test_streamed_upload_rechunks_sources_without_spooling(
    upload_spools: list[BinaryIO], kind: str, length: int
) -> None:
    data = (bytes(range(251)) * 22)[:length]
    source = SourceProbe(iter(part for part in (data[:7], data[7:11], data[11:]) if part))
    invoke = FakeInvoker([True] * (length // 1024 + 1))
    result = run(
        upload_file(
            invoke,
            source.source(kind),
            file_name="stream.bin",
            file_id=-123,
            streaming=True,
            part_size=1024,
            concurrency=2,
        )
    )
    assert not upload_spools and not source.closed and source.consumed == length
    expected_count = (length + 1023) // 1024
    assert result.input_file == types.InputFileBig(id=-123, parts=expected_count, name="stream.bin")
    assert result.size == length and result.parts == expected_count and result.big
    assert invoke.requests == [
        functions.UploadSaveBigFilePart(
            file_id=-123,
            file_part=i,
            file_total_parts=-1 if i < length // 1024 else expected_count,
            bytes=data[i * 1024 : (i + 1) * 1024],
        )
        for i in range(length // 1024 + 1)
    ]


@pytest.mark.parametrize("kind", SOURCE_KINDS)
def test_streamed_upload_preserves_fixed_part_ceiling(kind: str) -> None:
    source = SourceProbe(iter((b"z" * 1024, b"!", b"unread")))
    invoke = FakeInvoker([True])
    with pytest.raises(MediaUploadError, match="streamed upload parts"):
        run(upload_file(invoke, source.source(kind), streaming=True, part_size=1024, concurrency=1, max_file_parts=1))
    assert source.consumed == 1025
    assert len(invoke.requests) == 1 and invoke.requests[0].file_total_parts == -1
    assert not source.closed


def test_streamed_upload_rejects_empty_source_without_sending_a_marker() -> None:
    invoke = FakeInvoker([])
    with pytest.raises(ValueError, match="empty"):
        run(upload_file(invoke, iter((b"", b"")), streaming=True))
    assert not invoke.requests


@pytest.mark.parametrize("kind", SOURCE_KINDS)
@pytest.mark.parametrize("max_parts", (1, 2))
def test_unknown_upload_stops_before_crossing_write(spool: RecordingSpool, kind: str, max_parts: int) -> None:
    async def scenario() -> None:
        limit = max_parts * MAX_PART_BYTES
        probe = SourceProbe(iter([b"a" * (64 * 1024)] * (8 * max_parts) + [b"!", b"unconsumed-tail"]))
        invoker = InvokerProbe()
        with pytest.raises(MediaUploadError):
            await upload_file(invoker, probe.source(kind), part_size=64 * 1024, max_file_parts=max_parts)
        assert probe.consumed == limit + 1
        assert spool.written == limit
        assert spool.closed
        assert not probe.closed
        assert invoker.registered == []
        assert invoker.parts == {}
        if kind in {"reader", "async_reader"}:
            assert probe.read_sizes[-1] == 1

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", SOURCE_KINDS)
@pytest.mark.parametrize("size", (MAX_PART_BYTES - 1, MAX_PART_BYTES))
def test_unknown_upload_accepts_boundary_after_part_growth(spool: RecordingSpool, kind: str, size: int) -> None:
    async def scenario() -> None:
        payload = b"a" * 1023 + b"b" * (size - 1024) + b"z"
        probe = SourceProbe(iter((payload[:1023], payload[1023:-1], payload[-1:])))
        invoker = InvokerProbe()
        result = await upload_file(invoker, probe.source(kind), part_size=1024, max_file_parts=1)
        assert result.size == size
        assert result.part_size == MAX_PART_BYTES
        assert result.parts == 1
        assert invoker.parts == {0: payload}
        assert invoker.registered == [size]
        assert spool.written == size
        assert spool.closed
        assert not probe.closed

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", ("iterable", "async_iterable"))
def test_unknown_upload_rejects_oversized_first_chunk_without_writing(spool: RecordingSpool, kind: str) -> None:
    async def scenario() -> None:
        probe = SourceProbe(iter((b"x" * (MAX_PART_BYTES + 1), b"unconsumed")))
        invoker = InvokerProbe()
        with pytest.raises(MediaUploadError):
            await upload_file(invoker, probe.source(kind), max_file_parts=1)
        assert probe.calls == 1
        assert spool.writes == 0
        assert spool.closed
        assert invoker.registered == []
        assert invoker.parts == {}

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", SOURCE_KINDS)
def test_unknown_upload_preserves_explicit_unlimited_parts(spool: RecordingSpool, kind: str) -> None:
    async def scenario() -> None:
        payload = b"a" * MAX_PART_BYTES + b"z"
        probe = SourceProbe(iter((payload[:MAX_PART_BYTES], payload[-1:])))
        invoker = InvokerProbe()
        result = await upload_file(invoker, probe.source(kind), max_file_parts=None)
        assert result.size == MAX_PART_BYTES + 1
        assert result.parts == 2
        assert invoker.parts == {0: payload[:-1], 1: b"z"}
        assert spool.written == len(payload)
        assert spool.closed

    event_loop.run(scenario())


@pytest.mark.parametrize("kind,payload", [(kind, b"x") for kind in SOURCE_KINDS] + [("iterable", b""), ("async_iterable", b"")])  # fmt: skip
def test_immediate_upload_producers_allow_preparation_cancellation(spool: RecordingSpool, kind: str, payload: bytes) -> None:  # fmt: skip
    async def scenario() -> None:
        probe = SourceProbe(iter([payload] * 256))
        invoker = InvokerProbe()

        loop = asyncio.get_running_loop()

        def cancel_after_first_chunk() -> None:
            if probe.calls == 1:
                loop.call_soon_threadsafe(task.cancel)

        probe.on_chunk = cancel_after_first_chunk
        task = asyncio.create_task(upload_file(invoker, probe.source(kind), max_file_parts=None))
        with pytest.raises(asyncio.CancelledError):
            await task
        assert 0 < probe.calls < 256
        assert spool.written <= probe.consumed
        assert spool.closed
        assert not probe.closed
        assert invoker.registered == []
        assert invoker.parts == {}

    event_loop.run(scenario())


def test_early_limit_failure_survives_spool_close_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    class CloseFailingSpool(RecordingSpool):
        def close(self) -> None:
            super().close()
            raise OSError("spool close failed")

    async def scenario() -> None:
        temporary = CloseFailingSpool()
        monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *args, **kwargs: temporary)
        try:
            with pytest.raises(MediaUploadError):
                await upload_file(InvokerProbe(), iter((b"x" * (MAX_PART_BYTES + 1),)), max_file_parts=1)
            assert temporary.closed
            assert temporary.writes == 0
        finally:
            io.BytesIO.close(temporary)

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", ("bytes", "seekable", "path"))
@pytest.mark.parametrize("size", (MAX_PART_BYTES, MAX_PART_BYTES + 1))
def test_known_length_uploads_keep_part_ceiling_without_spooling(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, kind: str, size: int) -> None:  # fmt: skip
    def reject_spool(*args: object, **kwargs: object) -> None:
        raise AssertionError("known-size sources must not be spooled")

    monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", reject_spool)

    async def scenario() -> None:
        payload = b"x" * size
        source: Any = payload
        reader = io.BytesIO(b"prefix" + payload)
        reader.seek(6)
        if kind == "seekable":
            source = reader
        elif kind == "path":
            source = tmp_path / "known-size.bin"
            source.write_bytes(payload)
        invoker = InvokerProbe()
        try:
            if size > MAX_PART_BYTES:
                with pytest.raises(MediaUploadError):
                    await upload_file(invoker, source, part_size=1024, max_file_parts=1)
                assert invoker.registered == []
                assert invoker.parts == {}
            else:
                result = await upload_file(invoker, source, part_size=1024, max_file_parts=1)
                assert result.parts == 1
                assert result.part_size == MAX_PART_BYTES
                assert invoker.parts == {0: payload}
            assert not reader.closed
        finally:
            reader.close()

    event_loop.run(scenario())


def test_upload_progress_waits_for_callback_without_holding_network_slots() -> None:
    async def scenario() -> None:
        all_sent = asyncio.Event()
        sent = 0
        progress_values = []

        async def invoke(_request: object, **_kwargs: object) -> bool:
            nonlocal sent
            sent += 1
            if sent == 4:
                all_sent.set()
            return True

        async def progress(value: int, _total: int | None) -> None:
            progress_values.append(value)
            await all_sent.wait()

        result = await asyncio.wait_for(
            upload_file(invoke, bytes(4096), part_size=1024, concurrency=1, progress=progress), 2
        )
        assert result.size == 4096
        assert progress_values[0] == 1024 and progress_values[-1] == 4096
        assert progress_values == sorted(set(progress_values))

    run(scenario())


def test_upload_does_not_close_reader_while_a_thread_is_reading(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def scenario() -> None:
        target = tmp_path / "input"
        target.write_bytes(bytes(4096))
        reading = asyncio.Event()
        release = threading.Event()
        loop = asyncio.get_running_loop()
        opened = []
        original_open = Path.open

        class Reader:
            def __init__(self, handle: BinaryIO) -> None:
                self.handle = handle
                self.reads = 0
                self.closed_during_read = False

            def __enter__(self) -> Reader:
                return self

            def __exit__(self, *_args: object) -> None:
                self.closed_during_read = self.reads == 2 and not release.is_set()
                self.handle.close()

            def read(self, amount: int) -> bytes:
                self.reads += 1
                if self.reads == 2:
                    loop.call_soon_threadsafe(reading.set)
                    assert release.wait(3)
                return self.handle.read(amount)

        def open_reader(path: Path, mode: str) -> Reader:
            reader = Reader(cast(BinaryIO, original_open(path, mode)))
            opened.append(reader)
            return reader

        monkeypatch.setattr(Path, "open", open_reader)

        async def invoke(_request: object, **_kwargs: object) -> bool:
            await reading.wait()
            raise RuntimeError("part failed")

        transfer = asyncio.create_task(upload_file(invoke, target, part_size=1024, concurrency=1))
        try:
            await asyncio.wait_for(reading.wait(), 2)
            await asyncio.sleep(0)
            transfer.cancel()
            await asyncio.sleep(0)
            assert not opened[0].handle.closed
            assert not transfer.done()
        finally:
            release.set()
        with pytest.raises((RuntimeError, asyncio.CancelledError)):
            await transfer
        assert not opened[0].closed_during_read
        assert opened[0].handle.closed

    run(scenario())


@pytest.mark.parametrize("kind", ["bytes", "mutable", "path", "borrowed", "spool"])
@pytest.mark.parametrize("big", [False, True])
def test_missing_part_replay_keeps_exact_payload_and_original_geometry(kind: str, big: bool, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, upload_spools: list[BinaryIO]) -> None:  # fmt: skip
    async def scenario() -> None:
        if big:
            monkeypatch.setattr(media_upload, "BIG_FILE_THRESHOLD", 2048)
        data = bytes(range(251)) * 10
        reader = io.BytesIO(b"prefix" + data)
        reader.seek(6)
        mutable = bytearray(data)
        source: Any = data
        if kind == "path":
            source = tmp_path / "input.bin"
            source.write_bytes(data)
        elif kind == "mutable":
            source = memoryview(mutable)
        elif kind == "borrowed":
            source = reader
        elif kind == "spool":
            source = iter((data[:10], data[10:]))
        registered: list[int] = []

        class RecoveryInvoker(FakeInvoker):
            async def register_transfer(self, size: int) -> None:
                registered.append(size)

        initial = FakeInvoker([True, True])
        retry = RecoveryInvoker([True, True])
        updates = []
        async with media_upload._UploadReplay() as replay:
            result = await upload_file(initial, source, part_size=1024, max_file_parts=2, file_id=-9, request_timeout=17, progress=lambda count, total: updates.append((count, total)), _replay=replay)  # fmt: skip
            assert result.part_size == 2048 and result.parts == 2 and result.big is big
            if kind == "spool":
                assert len(upload_spools) == 1 and not upload_spools[0].closed
            if kind == "borrowed":
                assert reader.tell() == len(data) + 6
                reader.seek(2)
            mutable[:] = b"?" * len(mutable)
            assert not await replay.resend(retry, -1)
            assert not await replay.resend(retry, 2)
            assert not retry.requests and not registered
            assert await replay.resend(retry, 1)
            assert await replay.resend(retry, 0)
            assert retry.requests == initial.requests[::-1]
            assert retry.requests[0].bytes == data[2048:] and retry.requests[1].bytes == data[:2048]
            assert registered == [len(data), len(data)]
            assert all(options == {"request_timeout": 17, "retry": False, "flood_sleep_threshold": 0} for options in retry.kwargs)  # fmt: skip
            assert updates == [(2048, len(data)), (len(data), len(data))]
        assert not await replay.resend(retry, 1)
        if kind == "spool":
            assert upload_spools[0].closed
        if kind == "borrowed":
            assert not reader.closed and reader.tell() == 2

    run(scenario())


@pytest.mark.parametrize("kind", ["path", "borrowed", "closed"])
def test_missing_part_replay_rejects_changed_or_unavailable_data(tmp_path: Path, kind: str) -> None:
    async def scenario() -> None:
        path = tmp_path / "input"
        data = b"x" * 2048
        path.write_bytes(data)
        reader = io.BytesIO(data)
        retry = FakeInvoker([])
        async with media_upload._UploadReplay() as replay:
            await upload_file(
                FakeInvoker([True, True]), path if kind == "path" else reader, part_size=1024, _replay=replay
            )
            if kind == "path":
                path.write_bytes(b"changed")
            elif kind == "closed":
                reader.close()
            else:
                reader.seek(1050)
                reader.write(b"changed")
            assert not await replay.resend(retry, 1)
            assert not retry.requests

    run(scenario())


def test_streamed_upload_does_not_retain_a_missing_part_replay(upload_spools: list[BinaryIO]) -> None:
    async def scenario() -> None:
        async with media_upload._UploadReplay() as replay:
            await upload_file(FakeInvoker([True, True]), iter([bytes(1024)]), streaming=True, part_size=1024, _replay=replay)  # fmt: skip
            assert not await replay.resend(FakeInvoker([]), 0)
        assert not upload_spools

    run(scenario())


def test_missing_part_replay_cancellation_joins_active_save_and_closes_spool(upload_spools: list[BinaryIO]) -> None:
    async def scenario() -> None:
        saving = asyncio.Event()
        stopped = asyncio.Event()

        async def invoke(request: object, **kwargs: object) -> bool:
            saving.set()
            try:
                await asyncio.Event().wait()
            finally:
                assert not upload_spools[0].closed
                stopped.set()
            return True

        async def transfer() -> None:
            async with media_upload._UploadReplay() as replay:
                await upload_file(FakeInvoker([True]), iter((b"payload",)), _replay=replay)
                await replay.resend(invoke, 0)

        task = asyncio.create_task(transfer())
        await asyncio.wait_for(saving.wait(), 2)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert stopped.is_set() and upload_spools[0].closed

    run(scenario())


@pytest.mark.parametrize("kind", ["bytes", "path", "stream"])
def test_upload_refills_freed_slots_before_the_slowest_save_and_seals_only_after_success(kind: str, tmp_path: Path) -> None:  # fmt: skip
    async def scenario() -> None:
        data = b"".join(bytes([index]) * 1024 for index in range(19))
        source: Any = data
        if kind == "path":
            source = tmp_path / "parts.bin"
            source.write_bytes(data)
        first_complete = asyncio.Event()
        final_data_started = asyncio.Event()
        accepted: dict[int, bytes] = {}
        active = 0

        async def invoke(request: Any, **kwargs: object) -> bool:
            nonlocal active
            active += 1
            assert active <= 2
            try:
                if request.file_part == 0:
                    await final_data_started.wait()
                    first_complete.set()
                if request.file_part == 18:
                    final_data_started.set()
                if request.file_part == 19:
                    assert kind == "stream" and first_complete.is_set() and request.bytes == b""
                    assert request.file_total_parts == 19
                else:
                    assert request.file_part not in accepted
                    accepted[request.file_part] = request.bytes
                await asyncio.sleep(0)
                return True
            finally:
                active -= 1

        result = await asyncio.wait_for(upload_file(invoke, source, streaming=kind == "stream", part_size=1024, concurrency=2), 2)  # fmt: skip
        assert result.parts == 19 and b"".join(accepted[index] for index in range(19)) == data
        assert result.md5_checksum == (
            None if kind == "stream" else hashlib.md5(data, usedforsecurity=False).hexdigest()
        )

    run(scenario())


def test_streamed_fragment_batch_stops_at_each_sendable_part_and_copies_mutable_chunks() -> None:
    acknowledged = threading.Event()

    def chunks() -> Iterator[bytes]:
        scratch = bytearray(256)
        for i in range(4):
            scratch[:] = bytes([i + 1]) * 256
            yield cast(bytes, memoryview(scratch))
        assert acknowledged.wait(2)
        yield b"tail"

    async def invoke(request: Any, **kwargs: object) -> bool:
        if request.file_part == 0:
            assert request.bytes == b"".join(bytes([i + 1]) * 256 for i in range(4))
            acknowledged.set()
        else:
            assert request.file_part == 1 and request.bytes == b"tail"
        return True

    result = run(upload_file(invoke, chunks(), streaming=True, part_size=1024))
    assert result.parts == 2 and result.size == 1028


def test_upload_never_sends_after_a_short_spool_write(monkeypatch: pytest.MonkeyPatch) -> None:
    class ShortSpool(RecordingSpool):
        def write(self, buffer: Any, /) -> int:
            return super().write(buffer[:-1])

    spool = ShortSpool()
    monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *_args, **_kwargs: spool)
    invoker = FakeInvoker([])
    with pytest.raises(MediaUploadError, match="incomplete write"):
        run(upload_file(invoker, iter((b"part", b"tail"))))
    assert spool.closed and not invoker.requests


@pytest.mark.parametrize("streaming", [False, True])
def test_short_read_batch_preserves_eof_and_awaitable_results(streaming: bool) -> None:
    class Reader:
        def __init__(self) -> None:
            self.calls = 0

        def read(self, size: int) -> object:
            self.calls += 1
            if self.calls == 1:
                return b"first"
            if self.calls == 2:
                return asyncio.sleep(0, result=b"second")
            if self.calls == 3:
                return b"third"
            if self.calls == 4:
                return b""
            raise AssertionError("an explicit EOF should stop further reads")

    reader = Reader()
    invoker = FakeInvoker([True])
    result = run(upload_file(invoker, cast(Any, reader), streaming=streaming))
    assert result.parts == 1
    assert invoker.requests[0].bytes == b"firstsecondthird"
    assert reader.calls == 4


@pytest.mark.parametrize("streaming", [False, True])
def test_short_read_batch_rejects_late_overread_before_saving(streaming: bool) -> None:
    class Reader:
        calls = 0

        def read(self, size: int) -> bytes:
            self.calls += 1
            return b"x" if self.calls == 1 else b"y" * (size + 1)

    invoker = FakeInvoker([])
    with pytest.raises(MediaUploadError, match="more bytes"):
        run(upload_file(invoker, cast(Any, Reader()), streaming=streaming, part_size=1024))
    assert not invoker.requests


@pytest.mark.parametrize("kind", ["bytes", "spool", "stream"])
def test_failed_part_prevents_further_saves_even_with_runnable_workers(kind: str) -> None:
    payload = bytes(1024 * 40)
    source: Any = payload if kind == "bytes" else iter([payload])
    error = RpcError("FILE_PART_INVALID", code=400)
    invoker = FakeInvoker([error])
    with pytest.raises(RpcError) as caught:
        run(upload_file(invoker, source, streaming=kind == "stream", part_size=1024, concurrency=4))
    assert caught.value is error
    assert [request.file_part for request in invoker.requests] == [0]


def test_self_cancelled_stream_save_interrupts_a_stalled_source() -> None:
    async def scenario() -> None:
        reading = asyncio.Event()
        unwound = asyncio.Event()

        async def chunks() -> AsyncIterator[bytes]:
            yield bytes(1024)
            reading.set()
            try:
                await asyncio.Event().wait()
            finally:
                unwound.set()

        async def invoke(request: Any, **kwargs: object) -> bool:
            assert request.file_part == 0 and request.file_total_parts == -1
            await reading.wait()
            raise asyncio.CancelledError

        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(upload_file(invoke, chunks(), streaming=True, part_size=1024), 2)
        assert unwound.is_set()

    run(scenario())


@pytest.mark.parametrize("failed", [False, True])
def test_missing_part_replay_close_failure_preserves_the_send_outcome(monkeypatch: pytest.MonkeyPatch, failed: bool) -> None:  # fmt: skip
    class FailingSpool(RecordingSpool):
        def close(self) -> None:
            super().close()
            raise OSError("close failed")

    async def scenario() -> None:
        spool = FailingSpool()
        monkeypatch.setattr(media_upload.tempfile, "TemporaryFile", lambda *_args, **_kwargs: spool)
        error = RpcError("FILE_PART_INVALID", code=400)
        try:
            async with media_upload._UploadReplay() as replay:
                await upload_file(FakeInvoker([True]), iter((b"payload",)), _replay=replay)
                if failed:
                    raise error
        except RpcError as exc:
            assert failed and exc is error
        else:
            assert not failed
        assert spool.closed

    run(scenario())


def test_upload_error_logging_cannot_skip_sibling_cleanup_or_mask_the_rpc_error(monkeypatch: pytest.MonkeyPatch, upload_spools: list[BinaryIO]) -> None:  # fmt: skip
    async def scenario() -> None:
        original = RpcError("FILE_PART_INVALID", code=400)
        started = asyncio.Event()
        stopped = asyncio.Event()

        def fail_logging(*args: object, **kwargs: object) -> None:
            raise OSError("logging failed")

        async def invoke(request: Any, **kwargs: object) -> bool:
            if request.file_part == 0:
                await started.wait()
                raise original
            started.set()
            try:
                await asyncio.Event().wait()
            finally:
                assert not upload_spools[0].closed
                stopped.set()
            return True

        monkeypatch.setattr(media_upload, "emit_event", fail_logging)
        with pytest.raises(RpcError) as caught:
            await asyncio.wait_for(upload_file(invoke, iter((bytes(4096),)), part_size=1024, concurrency=2), 2)
        assert caught.value is original
        assert stopped.is_set() and upload_spools[0].closed

    run(scenario())
