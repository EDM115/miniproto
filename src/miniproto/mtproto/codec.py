"""MTProto encrypted framing and core service-message body codecs."""

from __future__ import annotations

import gzip
import zlib
from dataclasses import dataclass
from io import BytesIO
from struct import Struct
from typing import Literal, cast

from miniproto.crypto.native import _mtproto_decode_message_views
from miniproto.crypto.native import mtproto_encode_message as _mtproto_encode_message
from miniproto.errors import ProtocolValidationError
from miniproto.tl import (
    decode_bytes,
    decode_constructor_id,
    decode_int,
    decode_string,
    decode_vector,
    encode_bytes,
    encode_constructor_id,
    encode_int,
    encode_string,
    encode_vector,
)
from miniproto.tl.fast import decode_fast, encode_fast

_MSGS_ACK_ID = 0x62D6B459
_MSGS_STATE_REQ_ID = 0xDA69FB52
_MSGS_STATE_INFO_ID = 0x04DEB57D
_MSG_RESEND_REQ_ID = 0x7D861A08
_MSG_CONTAINER_ID = 0x73F1F8DC
_MESSAGE_ID = 0x5BB8E511
_MSG_COPY_ID = 0xE06046B2
_GZIP_PACKED_ID = 0x3072CFA1
_PING_ID = 0x7ABE77EC
_PING_DELAY_DISCONNECT_ID = 0xF3427B8C
_PONG_ID = 0x347773C5
_BAD_MSG_NOTIFICATION_ID = 0xA7EFF811
_BAD_SERVER_SALT_ID = 0xEDAB447B
_NEW_SESSION_CREATED_ID = 0x9EC20908
_MSG_DETAILED_INFO_ID = 0x276D3EC6
_MSG_NEW_DETAILED_INFO_ID = 0x809DB6DF
_MSGS_ALL_INFO_ID = 0x8CC0D131
_GET_FUTURE_SALTS_ID = 0xB921BD04
_FUTURE_SALT_ID = 0x0949D9DC
_FUTURE_SALTS_ID = 0xAE500895
_DESTROY_SESSION_ID = 0xE7512126
_DESTROY_SESSION_OK_ID = 0xE22045FC
_DESTROY_SESSION_NONE_ID = 0x62D350C9
_DESTROY_AUTH_KEY_ID = 0xD1435160
_DESTROY_AUTH_KEY_RESULTS: dict[int, Literal["ok", "none", "fail"]] = {
    0xF660E1D4: "ok",
    0x0A9F2259: "none",
    0xEA109B13: "fail",
}
_DESTROY_AUTH_KEY_RESULT_IDS = {status: constructor for constructor, status in _DESTROY_AUTH_KEY_RESULTS.items()}
_HTTP_WAIT_ID = 0x9299359F
_RPC_RESULT_ID = 0xF35C6D01
_RPC_ERROR_ID = 0x2144CA19
_RPC_DROP_ANSWER_ID = 0x58E4A740
_RPC_ANSWER_UNKNOWN_ID = 0x5E2AD36E
_RPC_ANSWER_DROPPED_RUNNING_ID = 0xCD78E586
_RPC_ANSWER_DROPPED_ID = 0xA43AD8B7
_FAST_SERVICE_IDS = frozenset(
    {
        _MSGS_ACK_ID,
        _MSGS_STATE_REQ_ID,
        _MSGS_STATE_INFO_ID,
        _MSG_RESEND_REQ_ID,
        _MSG_CONTAINER_ID,
        _GZIP_PACKED_ID,
        _BAD_MSG_NOTIFICATION_ID,
        _BAD_SERVER_SALT_ID,
    }
)
type ByteBuffer = bytes | memoryview
MAX_CONTAINER_MESSAGES = 1024
MAX_SERVICE_MESSAGE_IDS = 8192
_VALID_STATUS_BYTES = bytes(1 <= value & 7 <= 4 for value in range(256))
_MESSAGE_HEADER = Struct("<qii")
_CONTAINER_HEADER = Struct("<Ii")
_CONSTRUCTOR = Struct("<I")
_SIGNED_LONG = Struct("<q")
_UNSIGNED_LONG = Struct("<Q")
_PONG_FIELDS = Struct("<qq")
_RPC_RESULT_PREFIX = _CONSTRUCTOR.pack(_RPC_RESULT_ID)
_PONG_PREFIX = _CONSTRUCTOR.pack(_PONG_ID)
_PING_PREFIX = _CONSTRUCTOR.pack(_PING_ID)
_PING_DELAY_DISCONNECT_PREFIX = _CONSTRUCTOR.pack(_PING_DELAY_DISCONNECT_ID)
DEFAULT_GZIP_MAX_OUTPUT_SIZE = 16 * 1024 * 1024
DEFAULT_GZIP_MAX_INPUT_SIZE = 32 * 1024 * 1024
DEFAULT_GZIP_MAX_MEMBERS = 1024
MAX_GZIP_WRAPPER_DEPTH = 16
_GZIP_INITIAL_INPUT_CHUNK_SIZE = 64
_GZIP_MAX_INPUT_CHUNK_SIZE = 64 * 1024


@dataclass(frozen=True, slots=True)
class DecodedEncryptedMessage:
    """Authenticated encrypted MTProto envelope with decrypted body and padding.

    Attributes:
        auth_key_id: Eight-byte authorization-key identifier from the envelope.
        server_salt: Decrypted 64-bit server salt.
        session_id: Decrypted 64-bit session ID.
        msg_id: MTProto message ID.
        seq_no: MTProto sequence number.
        body: Decrypted message body view.
        padding: Decrypted trailing padding view.
    """

    auth_key_id: bytes
    server_salt: int
    session_id: int
    msg_id: int
    seq_no: int
    body: ByteBuffer
    padding: ByteBuffer


@dataclass(frozen=True, slots=True)
class UnencryptedMessage:
    """Unencrypted MTProto envelope carrying a message ID and raw body.

    Attributes:
        msg_id: MTProto message ID.
        body: Raw unencrypted message-body view.
    """

    msg_id: int
    body: ByteBuffer


@dataclass(frozen=True, slots=True)
class MsgsAck:
    """MTProto ``msgs_ack`` body acknowledging received message IDs.

    Attributes:
        msg_ids: Acknowledged MTProto message IDs.
    """

    msg_ids: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class MsgsStateReq:
    """MTProto ``msgs_state_req`` body requesting message states.

    Attributes:
        msg_ids: Message IDs whose states are requested.
    """

    msg_ids: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class MsgsStateInfo:
    """MTProto ``msgs_state_info`` body answering a state request.

    Attributes:
        req_msg_id: Message ID of the corresponding state request.
        info: Opaque state information bytes.
    """

    req_msg_id: int
    info: bytes


@dataclass(frozen=True, slots=True)
class MsgResendReq:
    """MTProto ``msg_resend_req`` body requesting retransmission of message IDs.

    Attributes:
        msg_ids: Message IDs requested for retransmission.
    """

    msg_ids: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class MessageContainerItem:
    """One message entry inside an MTProto message container.

    Attributes:
        msg_id: Contained MTProto message ID.
        seq_no: Contained MTProto sequence number.
        body: Raw or encodable contained message body.
    """

    msg_id: int
    seq_no: int
    body: ByteBuffer | object


@dataclass(frozen=True, slots=True)
class MessageContainer:
    """MTProto ``msg_container`` body containing ordered message entries.

    Attributes:
        messages: Ordered contained message entries.
    """

    messages: tuple[MessageContainerItem, ...]


@dataclass(frozen=True, slots=True)
class MessageCopy:
    """MTProto ``msg_copy`` wrapper for a retransmission under a fresh message ID.

    Attributes:
        orig_message: Boxed original message with its own ID, sequence number and body.
    """

    orig_message: MessageContainerItem


@dataclass(frozen=True, slots=True)
class GzipPacked:
    """MTProto ``gzip_packed`` service body holding compressed message bytes.

    Attributes:
        packed_data: Gzip-compressed message-body bytes.
    """

    packed_data: ByteBuffer

    def unpack(
        self,
        *,
        max_output_size: int = DEFAULT_GZIP_MAX_OUTPUT_SIZE,
        max_input_size: int = DEFAULT_GZIP_MAX_INPUT_SIZE,
        max_members: int = DEFAULT_GZIP_MAX_MEMBERS,
    ) -> bytes:
        """Decompress valid gzip members under input, output and member bounds.

        Args:
            max_output_size: Maximum combined decompressed bytes, defaulting to 16 MiB.
            max_input_size: Maximum compressed bytes including padding, defaulting to 32 MiB.
            max_members: Maximum concatenated members including empty members, defaulting to 1024.

        Returns:
            Uncompressed message-body bytes.

        Raises:
            ValueError: If a bound is not positive.
            ProtocolValidationError: If gzip data is invalid, truncated or exceeds a bound.
        """
        if max_output_size <= 0:
            raise ValueError("gzip maximum output size must be positive")
        if max_input_size <= 0:
            raise ValueError("gzip maximum input size must be positive")
        if max_members <= 0:
            raise ValueError("gzip maximum member count must be positive")
        if memoryview(self.packed_data).nbytes > max_input_size:
            raise ProtocolValidationError("gzip_input_too_large", context={"maximum": max_input_size})
        data = memoryview(bytes(self.packed_data))
        if not data:
            raise ProtocolValidationError("gzip_payload_invalid")
        output = bytearray()
        offset = 0
        members = 0
        while offset < len(data):
            if members == max_members:
                raise ProtocolValidationError("gzip_member_limit", context={"maximum": max_members})
            members += 1
            try:
                decompressor = zlib.decompressobj(16 + zlib.MAX_WBITS)
                input_chunk_size = _GZIP_INITIAL_INPUT_CHUNK_SIZE
                while True:
                    end = min(offset + input_chunk_size, len(data))
                    chunk = decompressor.decompress(data[offset:end], max_output_size - len(output) + 1)
                    if len(output) + len(chunk) > max_output_size or decompressor.unconsumed_tail:
                        raise ProtocolValidationError("gzip_payload_too_large", context={"maximum": max_output_size})
                    output.extend(chunk)
                    offset = end - len(decompressor.unused_data)
                    if decompressor.eof:
                        break
                    if offset == len(data):
                        raise ProtocolValidationError("gzip_payload_invalid")
                    # Grow only within a member so empty members cannot repeatedly copy large unread suffixes
                    input_chunk_size = min(input_chunk_size * 2, _GZIP_MAX_INPUT_CHUNK_SIZE)
            except zlib.error as exc:
                raise ProtocolValidationError("gzip_payload_invalid") from exc
            while offset < len(data) and data[offset] == 0:
                offset += 1
        return bytes(output)


@dataclass(frozen=True, slots=True)
class Pong:
    """MTProto ``pong`` response identifying the original ping request.

    Attributes:
        msg_id: Message ID of the ping request being answered.
        ping_id: Caller-selected ID from the corresponding ping.
    """

    msg_id: int
    ping_id: int


@dataclass(frozen=True, slots=True)
class BadMsgNotification:
    """MTProto notice that a message ID, sequence number or other field was invalid.

    Attributes:
        bad_msg_id: Rejected message ID.
        bad_msg_seq_no: Rejected sequence number.
        error_code: MTProto validation error code.
    """

    bad_msg_id: int
    bad_msg_seq_no: int
    error_code: int


@dataclass(frozen=True, slots=True)
class BadServerSalt:
    """MTProto bad-message notice that additionally carries a replacement server salt.

    Attributes:
        bad_msg_id: Rejected message ID.
        bad_msg_seq_no: Rejected sequence number.
        error_code: MTProto validation error code.
        new_server_salt: Replacement 64-bit server salt.
    """

    bad_msg_id: int
    bad_msg_seq_no: int
    error_code: int
    new_server_salt: int


@dataclass(frozen=True, slots=True)
class NewSessionCreated:
    """MTProto notification that establishes a new server session and salt.

    Attributes:
        first_msg_id: First client message ID in the session.
        unique_id: Server-provided session uniqueness value.
        server_salt: Initial 64-bit server salt.
    """

    first_msg_id: int
    unique_id: int
    server_salt: int


@dataclass(frozen=True, slots=True)
class MsgDetailedInfo:
    """A server answer the client may need to request again.

    Args:
        answer_msg_id: Server message identifier for the missing answer.
        byte_count: Serialized answer size in bytes.
        status: Status flags supplied by the server.
        msg_id: Original client request identifier when the answer belongs to a request.
    """

    answer_msg_id: int
    byte_count: int
    status: int
    msg_id: int | None = None


@dataclass(frozen=True, slots=True)
class MsgsAllInfo:
    """Unsolicited status bytes for previously sent messages.

    Args:
        msg_ids: Message identifiers in peer-reported order.
        info: One receipt status byte for each message.
    """

    msg_ids: tuple[int, ...]
    info: bytes


@dataclass(frozen=True, slots=True)
class GetFutureSalts:
    """Request future server salts with ``get_future_salts``.

    Attributes:
        num: Maximum number of salts to return, from 1 through 64.
    """

    num: int


@dataclass(frozen=True, slots=True)
class FutureSalt:
    """A server salt valid during a specific time interval.

    Args:
        valid_since: First Unix timestamp at which this salt is valid.
        valid_until: End of the validity interval in Unix seconds.
        salt: 64-bit server salt.
    """

    valid_since: int
    valid_until: int
    salt: int


@dataclass(frozen=True, slots=True)
class FutureSalts:
    """Server reply to get_future_salts, correlated by the request message ID.

    Args:
        req_msg_id: Client message identifier of the original request.
        now: Server Unix timestamp.
        salts: Salts and their validity intervals.
    """

    req_msg_id: int
    now: int
    salts: tuple[FutureSalt, ...]


@dataclass(frozen=True, slots=True)
class DestroySession:
    """Ask the server to forget another session using the same authorization key.

    Attributes:
        session_id: Identifier of the inactive session.
    """

    session_id: int


@dataclass(frozen=True, slots=True)
class DestroySessionResult:
    """Server reply identifying the session whose deletion was requested.

    Args:
        session_id: Identifier of the target session.
        destroyed: Whether the server removed the session.
    """

    session_id: int
    destroyed: bool


@dataclass(frozen=True, slots=True)
class DestroyAuthKey:
    """Request destruction of a permanent authorization key with ``destroy_auth_key``."""


@dataclass(frozen=True, slots=True)
class DestroyAuthKeyResult:
    """Server result for ``destroy_auth_key``.

    Attributes:
        status: Whether the key was destroyed, absent or could not be destroyed.
    """

    status: Literal["ok", "none", "fail"]


@dataclass(frozen=True, slots=True)
class HttpWait:
    """HTTP-only long-poll parameters, in milliseconds.

    Attributes:
        max_delay: Maximum delay after the first queued message.
        wait_after: Delay after the latest queued message.
        max_wait: Maximum delay even when no messages arrive.
    """

    max_delay: int
    wait_after: int
    max_wait: int


@dataclass(frozen=True, slots=True)
class RpcDropAnswer:
    """Request cancellation of delivery of an earlier RPC response.

    Attributes:
        req_msg_id: Original query's message ID.
    """

    req_msg_id: int


@dataclass(frozen=True, slots=True)
class RpcAnswerUnknown:
    """The server has no record of the RPC whose answer was dropped."""


@dataclass(frozen=True, slots=True)
class RpcAnswerDroppedRunning:
    """The server stopped delivery of the answer while the RPC was running."""


@dataclass(frozen=True, slots=True)
class RpcAnswerDropped:
    """An RPC response removed from the server's outgoing queue.

    Attributes:
        msg_id: Message ID of the dropped response.
        seq_no: Sequence number of the dropped response.
        byte_count: Serialized size of the dropped response.
    """

    msg_id: int
    seq_no: int
    byte_count: int


@dataclass(frozen=True, slots=True)
class RpcErrorBody:
    """Decoded MTProto ``rpc_error`` result body.

    Attributes:
        error_code: Telegram RPC error code.
        error_message: Telegram RPC error name or detail string.
    """

    error_code: int
    error_message: str


@dataclass(frozen=True, slots=True)
class RpcResult:
    """MTProto ``rpc_result`` body containing raw or decoded result data.

    Attributes:
        req_msg_id: Message ID of the corresponding RPC request.
        result: Raw result bytes or a decoded result object.
    """

    req_msg_id: int
    result: ByteBuffer | object


def encode_unencrypted_message(msg_id: int, body: bytes | object) -> bytes:
    """Frame an unencrypted MTProto message with ``auth_key_id = 0``.

    Args:
        msg_id: MTProto message identifier.
        body: Raw body bytes or a supported encodable body object.

    Returns:
        Complete unencrypted MTProto envelope bytes.
    """
    body_bytes = encode_message_body(body)
    if len(body_bytes) % 4:
        raise ValueError("unencrypted MTProto body length must be divisible by 4")
    return b"\x00" * 8 + _pack_i64(msg_id) + encode_int(len(body_bytes)) + body_bytes


def decode_unencrypted_message(packet: ByteBuffer) -> UnencryptedMessage:
    """Validate and decode an unencrypted MTProto envelope.

    Args:
        packet: Complete unencrypted packet bytes.

    Returns:
        Message identifier and a body memoryview.

    Raises:
        ValueError: If the packet is too short, nonzero-authenticated or malformed.
    """
    packet_view = memoryview(packet)
    if len(packet) < 20:
        raise ValueError("unencrypted MTProto packet is too short")
    if packet_view[:8] != b"\x00" * 8:
        raise ValueError("unencrypted MTProto packet must have auth_key_id=0")
    msg_id = _unpack_i64(packet, 8)
    body_len, offset = decode_int(packet, 16)
    if body_len < 0 or body_len % 4 or offset + body_len != len(packet):
        raise ValueError("unencrypted MTProto packet body length is invalid")
    return UnencryptedMessage(msg_id=msg_id, body=packet_view[offset : offset + body_len])


def encode_encrypted_message(
    auth_key: bytes,
    server_salt: int,
    session_id: int,
    msg_id: int,
    seq_no: int,
    body: bytes | object,
    *,
    client_to_server: bool = True,
    padding: bytes | None = None,
) -> bytes:
    """Encrypt and frame one MTProto message using the configured authorization key.

    Args:
        auth_key: 256-byte MTProto authorization key.
        server_salt: Current 64-bit server salt.
        session_id: Current 64-bit session ID.
        msg_id: MTProto message identifier.
        seq_no: MTProto sequence number.
        body: Raw or supported encoded body.
        client_to_server: Use client-to-server derivation, defaulting to ``True``.
        padding: Optional explicit padding, with random valid padding generated by the selected backend when omitted.

    Returns:
        Complete encrypted MTProto packet bytes.
    """
    body_bytes = body if isinstance(body, (bytes, bytearray, memoryview)) else encode_message_body(body)
    return _mtproto_encode_message(
        auth_key,
        server_salt,
        session_id,
        msg_id,
        seq_no,
        body_bytes,
        client_to_server=client_to_server,
        padding=padding,
    )


def decode_encrypted_message(
    auth_key: bytes, packet: ByteBuffer, *, client_to_server: bool = False
) -> DecodedEncryptedMessage:
    """Authenticate, decrypt and parse one MTProto encrypted envelope.

    Args:
        auth_key: 256-byte MTProto authorization key.
        packet: Complete encrypted packet bytes.
        client_to_server: Direction used for message-key derivation; defaults to server-to-client.

    Returns:
        Decrypted envelope fields with body and padding views.

    Raises:
        ValueError: If the selected backend rejects framing, key or integrity data.
        ProtocolValidationError: If the message ID has the wrong parity or an empty client timestamp fraction.

    Notes:
        The sender validates the active session, salt, clock and replay window before dispatch.
    """
    auth_key_id, server_salt, session_id, msg_id, seq_no, body, padding = _mtproto_decode_message_views(
        auth_key, packet, client_to_server
    )
    if (client_to_server and msg_id & 3) or (not client_to_server and not msg_id & 1):
        raise ProtocolValidationError("msg_id_parity", context={"msg_id": msg_id})
    if client_to_server and not msg_id & 0xFFFFFFFF:
        raise ProtocolValidationError("msg_id_fraction", context={"msg_id": msg_id})
    return DecodedEncryptedMessage(auth_key_id, server_salt, session_id, msg_id, seq_no, body, padding)


def encode_message_body(body: ByteBuffer | object) -> bytes:
    """Encode raw, generated or built-in MTProto service message bodies.

    Args:
        body: Bytes, generated TL object or supported service-body object.

    Returns:
        Constructor-prefixed MTProto body bytes where applicable.

    Raises:
        TypeError: If the body is not supported by this codec.
    """
    if isinstance(body, bytes):
        return body
    if isinstance(body, (bytearray, memoryview)):
        return bytes(body)
    serialize = getattr(body, "serialize", None)
    if callable(serialize):
        return serialize()
    match body:
        case MsgsAck():
            return _encode_message_ids(_MSGS_ACK_ID, body.msg_ids)
        case RpcResult():
            prefix = _RPC_RESULT_PREFIX + _pack_i64(body.req_msg_id)
            result = body.result
            if isinstance(result, bytes):
                return prefix + result
            if isinstance(result, memoryview) and result.c_contiguous:
                return b"".join((prefix, result))
            return prefix + encode_message_body(result)
        case Pong():
            return _PONG_PREFIX + _pack_i64(body.msg_id) + _pack_i64(body.ping_id)
        case MsgsStateReq():
            return _encode_message_ids(_MSGS_STATE_REQ_ID, body.msg_ids)
        case MsgResendReq():
            return _encode_message_ids(_MSG_RESEND_REQ_ID, body.msg_ids)
        case MsgsStateInfo(req_msg_id=req_msg_id, info=info):
            _validate_statuses(info)
            return encode_fast(_MSGS_STATE_INFO_ID, (req_msg_id, info)) or encode_constructor_id(
                _MSGS_STATE_INFO_ID
            ) + _pack_i64(req_msg_id) + encode_bytes(info)
        case MessageContainer(messages=messages):
            _validate_container_count(len(messages))
            return _encode_container_fields(tuple(_encode_message_fields(message) for message in messages))
        case GzipPacked(packed_data=packed_data):
            packed_bytes = bytes(packed_data)
            return encode_fast(_GZIP_PACKED_ID, (packed_bytes,)) or encode_constructor_id(
                _GZIP_PACKED_ID
            ) + encode_bytes(packed_bytes)
        case MsgDetailedInfo(answer_msg_id=answer, byte_count=size, status=status, msg_id=request):
            prefix = (
                encode_constructor_id(_MSG_NEW_DETAILED_INFO_ID)
                if request is None
                else encode_constructor_id(_MSG_DETAILED_INFO_ID) + _pack_i64(request)
            )
            return prefix + _pack_i64(answer) + encode_int(size) + encode_int(status)
        case MsgsAllInfo(msg_ids=ids, info=info):
            _validate_statuses(info, expected=len(ids))
            return encode_constructor_id(_MSGS_ALL_INFO_ID) + encode_vector(ids, "long") + encode_bytes(info)
        case GetFutureSalts(num=num):
            return encode_get_future_salts(num)
        case FutureSalt():
            return encode_constructor_id(_FUTURE_SALT_ID) + _encode_future_salt(body)
        case FutureSalts(req_msg_id=request, now=now, salts=salts):
            if len(salts) > 64:
                raise ValueError("future_salts exceeds the protocol maximum of 64 salts")
            return (
                encode_constructor_id(_FUTURE_SALTS_ID)
                + _pack_i64(request)
                + encode_int(now)
                + encode_int(len(salts))
                + b"".join(_encode_future_salt(salt) for salt in salts)
            )
        case DestroySession(session_id=session):
            return encode_constructor_id(_DESTROY_SESSION_ID) + _pack_u64(session)
        case DestroySessionResult(session_id=session, destroyed=destroyed):
            return encode_constructor_id(_DESTROY_SESSION_OK_ID if destroyed else _DESTROY_SESSION_NONE_ID) + _pack_u64(
                session
            )
        case DestroyAuthKey():
            return encode_constructor_id(_DESTROY_AUTH_KEY_ID)
        case DestroyAuthKeyResult(status=key_status):
            if key_status not in _DESTROY_AUTH_KEY_RESULT_IDS:
                raise ValueError("invalid destroy_auth_key result")
            return encode_constructor_id(_DESTROY_AUTH_KEY_RESULT_IDS[key_status])
        case HttpWait(max_delay=max_delay, wait_after=wait_after, max_wait=max_wait):
            return (
                encode_constructor_id(_HTTP_WAIT_ID)
                + encode_int(max_delay)
                + encode_int(wait_after)
                + encode_int(max_wait)
            )
        case MessageCopy(orig_message=original):
            return encode_constructor_id(_MSG_COPY_ID) + encode_message_body(original)
        case MessageContainerItem():
            msg_id, seq_no, body_bytes = _encode_message_fields(body)
            return (
                encode_constructor_id(_MESSAGE_ID) + _MESSAGE_HEADER.pack(msg_id, seq_no, len(body_bytes)) + body_bytes
            )
        case ("ping", int(ping_id)):
            return encode_ping(ping_id)
        case ("ping_delay_disconnect", int(ping_id), int(disconnect_delay)):
            return encode_ping_delay_disconnect(ping_id, disconnect_delay)
        case BadServerSalt(
            bad_msg_id=bad_msg_id, bad_msg_seq_no=bad_msg_seq_no, error_code=error_code, new_server_salt=new_server_salt
        ):
            return encode_fast(_BAD_SERVER_SALT_ID, (bad_msg_id, bad_msg_seq_no, error_code, new_server_salt)) or (
                encode_constructor_id(_BAD_SERVER_SALT_ID)
                + _pack_i64(bad_msg_id)
                + encode_int(bad_msg_seq_no)
                + encode_int(error_code)
                + _pack_u64(new_server_salt)
            )
        case BadMsgNotification(bad_msg_id=bad_msg_id, bad_msg_seq_no=bad_msg_seq_no, error_code=error_code):
            return encode_fast(_BAD_MSG_NOTIFICATION_ID, (bad_msg_id, bad_msg_seq_no, error_code)) or (
                encode_constructor_id(_BAD_MSG_NOTIFICATION_ID)
                + _pack_i64(bad_msg_id)
                + encode_int(bad_msg_seq_no)
                + encode_int(error_code)
            )
        case NewSessionCreated(first_msg_id=first_msg_id, unique_id=unique_id, server_salt=server_salt):
            return (
                encode_constructor_id(_NEW_SESSION_CREATED_ID)
                + _pack_i64(first_msg_id)
                + _pack_i64(unique_id)
                + _pack_u64(server_salt)
            )
        case RpcErrorBody(error_code=error_code, error_message=error_message):
            return encode_constructor_id(_RPC_ERROR_ID) + encode_int(error_code) + encode_string(error_message)
        case RpcDropAnswer(req_msg_id=request):
            return encode_constructor_id(_RPC_DROP_ANSWER_ID) + _pack_i64(request)
        case RpcAnswerUnknown():
            return encode_constructor_id(_RPC_ANSWER_UNKNOWN_ID)
        case RpcAnswerDroppedRunning():
            return encode_constructor_id(_RPC_ANSWER_DROPPED_RUNNING_ID)
        case RpcAnswerDropped(msg_id=msg_id, seq_no=seq_no, byte_count=size):
            return (
                encode_constructor_id(_RPC_ANSWER_DROPPED_ID)
                + _pack_i64(msg_id)
                + encode_int(seq_no)
                + encode_int(size)
            )
        case _:
            raise TypeError(f"cannot encode MTProto body {type(body).__name__}")


def decode_message_body(data: ByteBuffer) -> ByteBuffer | object:
    """Decode recognized MTProto service bodies, returning unknown input unchanged.

    Args:
        data: Exactly one MTProto body.

    Returns:
        Service-body dataclass, ping tuple, RPC error/result or the original ``ByteBuffer`` input for an unknown constructor.

    Raises:
        ValueError: If a recognized body is truncated, malformed or has trailing bytes.
    """
    if len(data) < _CONSTRUCTOR.size:
        raise ValueError("TL data ended before the requested value could be decoded")
    return _decode_message_body(data, _CONSTRUCTOR.unpack_from(data)[0])


def _decode_message_body(data: ByteBuffer, constructor_id: int) -> ByteBuffer | object:
    """Decode a boxed body whose constructor was already read by the caller.

    Args:
        data: Complete boxed body, including its four-byte constructor.
        constructor_id: Unsigned constructor identifier read from the start of the body.
    """
    offset = 4
    if constructor_id == _RPC_RESULT_ID:
        _require_length(data, offset, 8)
        request = _SIGNED_LONG.unpack_from(data, offset)[0]
        view = data if isinstance(data, memoryview) else memoryview(data)
        return RpcResult(request, view[12:])
    if constructor_id == _PONG_ID:
        _require_length(data, offset, 16)
        _require_consumed(data, 20)
        return Pong(*_PONG_FIELDS.unpack_from(data, offset))
    if constructor_id == _PING_ID:
        ping_id = _unpack_i64(data, offset)
        _require_consumed(data, 12)
        return ("ping", ping_id)
    if constructor_id in _FAST_SERVICE_IDS and len(data) <= 4096:
        if constructor_id == _MSG_CONTAINER_ID:
            _validate_container_count(decode_int(data, offset)[0])
        native = decode_fast(constructor_id, bytes(data), 0)
        if native is not None:
            values, native_offset = native
            _require_consumed(data, native_offset)
            return _materialize_fast_service(constructor_id, values)
    if constructor_id == _MSGS_ACK_ID:
        msg_ids, offset = _decode_long_vector(data, offset)
        _require_consumed(data, offset)
        return MsgsAck(msg_ids=msg_ids)
    if constructor_id == _MSGS_STATE_REQ_ID:
        msg_ids, offset = _decode_long_vector(data, offset)
        _require_consumed(data, offset)
        return MsgsStateReq(msg_ids=msg_ids)
    if constructor_id == _MSGS_STATE_INFO_ID:
        req_msg_id = _unpack_i64(data, offset)
        # A long TL byte string has a four-byte length prefix, the maximum payload is already aligned
        if len(data) - offset > 8 + 4 + MAX_SERVICE_MESSAGE_IDS:
            raise ValueError("MTProto state info cannot exceed 8192 bytes")
        info, offset = decode_bytes(data, offset + 8)
        _require_consumed(data, offset)
        _validate_statuses(info)
        return MsgsStateInfo(req_msg_id=req_msg_id, info=info)
    if constructor_id == _GZIP_PACKED_ID:
        packed, offset = decode_bytes(data, offset)
        _require_consumed(data, offset)
        return GzipPacked(packed_data=packed)
    if constructor_id in (_MSG_DETAILED_INFO_ID, _MSG_NEW_DETAILED_INFO_ID):
        request = None
        if constructor_id == _MSG_DETAILED_INFO_ID:
            request = _unpack_i64(data, offset)
            offset += 8
        answer = _unpack_i64(data, offset)
        size, offset = decode_int(data, offset + 8)
        status, offset = decode_int(data, offset)
        _require_consumed(data, offset)
        return MsgDetailedInfo(answer, size, status, request)
    if constructor_id == _MSGS_ALL_INFO_ID:
        ids, offset = decode_vector(data, offset, "long")
        info, offset = decode_bytes(data, offset)
        _require_consumed(data, offset)
        _validate_statuses(info, expected=len(ids))
        return MsgsAllInfo(ids, info)
    if constructor_id == _GET_FUTURE_SALTS_ID:
        num, offset = decode_int(data, offset)
        _require_consumed(data, offset)
        _validate_salt_request(num)
        return GetFutureSalts(num)
    if constructor_id == _FUTURE_SALT_ID:
        salt, offset = _decode_future_salt(data, offset)
        _require_consumed(data, offset)
        return salt
    if constructor_id == _FUTURE_SALTS_ID:
        request = _unpack_i64(data, offset)
        now, offset = decode_int(data, offset + 8)
        count, offset = decode_int(data, offset)
        if not 0 <= count <= 64:
            raise ValueError("invalid future_salts count")
        salts = []
        for _ in range(count):
            salt, offset = _decode_future_salt(data, offset)
            salts.append(salt)
        _require_consumed(data, offset)
        return FutureSalts(request, now, tuple(salts))
    if constructor_id in (_DESTROY_SESSION_ID, _DESTROY_SESSION_OK_ID, _DESTROY_SESSION_NONE_ID):
        session = _unpack_u64(data, offset)
        _require_consumed(data, offset + 8)
        if constructor_id == _DESTROY_SESSION_ID:
            return DestroySession(session)
        return DestroySessionResult(session, constructor_id == _DESTROY_SESSION_OK_ID)
    if constructor_id == _DESTROY_AUTH_KEY_ID:
        _require_consumed(data, offset)
        return DestroyAuthKey()
    if constructor_id in _DESTROY_AUTH_KEY_RESULTS:
        _require_consumed(data, offset)
        return DestroyAuthKeyResult(_DESTROY_AUTH_KEY_RESULTS[constructor_id])
    if constructor_id == _HTTP_WAIT_ID:
        max_delay, offset = decode_int(data, offset)
        wait_after, offset = decode_int(data, offset)
        max_wait, offset = decode_int(data, offset)
        _require_consumed(data, offset)
        return HttpWait(max_delay, wait_after, max_wait)
    if constructor_id == _MSG_RESEND_REQ_ID:
        msg_ids, offset = _decode_long_vector(data, offset)
        _require_consumed(data, offset)
        return MsgResendReq(msg_ids=msg_ids)
    if constructor_id in (_MSG_COPY_ID, _MESSAGE_ID):
        if constructor_id == _MSG_COPY_ID:
            boxed_id, offset = decode_constructor_id(data, offset)
            if boxed_id != _MESSAGE_ID:
                raise ValueError("msg_copy requires a boxed MTProto Message")
        original, offset = _decode_message_fields(memoryview(data), offset)
        _require_consumed(data, offset)
        return MessageCopy(original) if constructor_id == _MSG_COPY_ID else original
    if constructor_id == _MSG_CONTAINER_ID:
        count, offset = decode_int(data, offset)
        _validate_container_count(count)
        data_view = memoryview(data)
        messages: list[MessageContainerItem] = []
        for _ in range(count):
            message, offset = _decode_message_fields(data_view, offset)
            messages.append(message)
        _require_consumed(data, offset)
        return MessageContainer(messages=tuple(messages))
    if constructor_id == _PING_DELAY_DISCONNECT_ID:
        ping_id = _unpack_i64(data, offset)
        disconnect_delay, offset = decode_int(data, offset + 8)
        _require_consumed(data, offset)
        return ("ping_delay_disconnect", ping_id, disconnect_delay)
    if constructor_id == _BAD_SERVER_SALT_ID:
        bad_msg_id = _unpack_i64(data, offset)
        bad_msg_seq_no, offset = decode_int(data, offset + 8)
        error_code, offset = decode_int(data, offset)
        new_server_salt = _unpack_u64(data, offset)
        _require_consumed(data, offset + 8)
        return BadServerSalt(
            bad_msg_id=bad_msg_id, bad_msg_seq_no=bad_msg_seq_no, error_code=error_code, new_server_salt=new_server_salt
        )
    if constructor_id == _BAD_MSG_NOTIFICATION_ID:
        bad_msg_id = _unpack_i64(data, offset)
        bad_msg_seq_no, offset = decode_int(data, offset + 8)
        error_code, offset = decode_int(data, offset)
        _require_consumed(data, offset)
        return BadMsgNotification(bad_msg_id=bad_msg_id, bad_msg_seq_no=bad_msg_seq_no, error_code=error_code)
    if constructor_id == _NEW_SESSION_CREATED_ID:
        first_msg_id = _unpack_i64(data, offset)
        unique_id = _unpack_i64(data, offset + 8)
        server_salt = _unpack_u64(data, offset + 16)
        _require_consumed(data, offset + 24)
        return NewSessionCreated(first_msg_id=first_msg_id, unique_id=unique_id, server_salt=server_salt)
    if constructor_id == _RPC_ERROR_ID:
        error_code, offset = decode_int(data, offset)
        error_message, offset = decode_string(data, offset)
        _require_consumed(data, offset)
        return RpcErrorBody(error_code=error_code, error_message=error_message)
    if constructor_id == _RPC_DROP_ANSWER_ID:
        req_msg_id = _unpack_i64(data, offset)
        _require_consumed(data, offset + 8)
        return RpcDropAnswer(req_msg_id)
    if constructor_id == _RPC_ANSWER_UNKNOWN_ID:
        _require_consumed(data, offset)
        return RpcAnswerUnknown()
    if constructor_id == _RPC_ANSWER_DROPPED_RUNNING_ID:
        _require_consumed(data, offset)
        return RpcAnswerDroppedRunning()
    if constructor_id == _RPC_ANSWER_DROPPED_ID:
        msg_id = _unpack_i64(data, offset)
        seq_no, offset = decode_int(data, offset + 8)
        size, offset = decode_int(data, offset)
        _require_consumed(data, offset)
        return RpcAnswerDropped(msg_id, seq_no, size)
    return data


def _materialize_fast_service(constructor_id: int, values: tuple[object, ...]) -> object:
    """Materialize a recognized native fast-path result as its service dataclass.

    Args:
        constructor_id: Recognized MTProto service constructor ID.
        values: Native decoder field values in manifest order.
    """
    if constructor_id == _MSGS_ACK_ID:
        return MsgsAck(msg_ids=tuple(cast(tuple[int, ...], values[0])))
    if constructor_id == _MSGS_STATE_REQ_ID:
        return MsgsStateReq(msg_ids=tuple(cast(tuple[int, ...], values[0])))
    if constructor_id == _MSGS_STATE_INFO_ID:
        info = cast(bytes, values[1])
        _validate_statuses(info)
        return MsgsStateInfo(req_msg_id=cast(int, values[0]), info=info)
    if constructor_id == _MSG_RESEND_REQ_ID:
        return MsgResendReq(msg_ids=tuple(cast(tuple[int, ...], values[0])))
    if constructor_id == _MSG_CONTAINER_ID:
        messages = tuple(_materialize_message(*item) for item in cast(tuple[tuple[int, int, bytes], ...], values[0]))
        return MessageContainer(messages=messages)
    if constructor_id == _GZIP_PACKED_ID:
        return GzipPacked(packed_data=memoryview(cast(bytes, values[0])))
    if constructor_id == _BAD_MSG_NOTIFICATION_ID:
        return BadMsgNotification(
            bad_msg_id=cast(int, values[0]), bad_msg_seq_no=cast(int, values[1]), error_code=cast(int, values[2])
        )
    if constructor_id == _BAD_SERVER_SALT_ID:
        return BadServerSalt(
            bad_msg_id=cast(int, values[0]),
            bad_msg_seq_no=cast(int, values[1]),
            error_code=cast(int, values[2]),
            new_server_salt=cast(int, values[3]),
        )
    raise ValueError(f"unsupported generated MTProto service constructor 0x{constructor_id:08x}")


def encode_get_future_salts(num: int) -> bytes:
    """Encode an MTProto ``get_future_salts`` request.

    Args:
        num: Maximum number of future salts, from 1 through 64.

    Raises:
        ValueError: If the requested count lies outside the protocol range.
    """
    _validate_salt_request(num)
    return encode_constructor_id(_GET_FUTURE_SALTS_ID) + encode_int(num)


def _validate_salt_request(num: int) -> None:
    """Check the protocol range for a requested number of salts.

    Args:
        num: Requested count.
    """
    if not 1 <= num <= 64:
        raise ValueError("get_future_salts requires between 1 and 64 salts")


def _encode_future_salt(salt: FutureSalt) -> bytes:
    """Serialize a bare salt for ``future_salts`` or a boxed ``future_salt``.

    Args:
        salt: Validity interval and unsigned salt to encode.
    """
    return encode_int(salt.valid_since) + encode_int(salt.valid_until) + _pack_u64(salt.salt)


def _decode_future_salt(data: ByteBuffer, offset: int) -> tuple[FutureSalt, int]:
    """Decode a bare salt and return the first unread offset.

    Args:
        data: Serialized service body.
        offset: Start of the salt's validity interval.
    """
    since, offset = decode_int(data, offset)
    until, offset = decode_int(data, offset)
    return FutureSalt(since, until, _unpack_u64(data, offset)), offset + 8


def encode_ping(ping_id: int) -> bytes:
    """Encode an MTProto ``ping`` service body.

    Args:
        ping_id: Caller-chosen 64-bit ping correlation ID.

    Returns:
        Constructor-prefixed ``ping`` body bytes.
    """
    return _PING_PREFIX + _pack_i64(ping_id)


def encode_ping_delay_disconnect(ping_id: int, disconnect_delay: int) -> bytes:
    """Encode an MTProto ``ping_delay_disconnect`` service body.

    Args:
        ping_id: Caller-chosen 64-bit ping correlation ID.
        disconnect_delay: Requested disconnect-delay seconds.

    Returns:
        Constructor-prefixed service-body bytes.
    """
    return _PING_DELAY_DISCONNECT_PREFIX + _pack_i64(ping_id) + encode_int(disconnect_delay)


def gzip_pack(body: ByteBuffer | object) -> GzipPacked:
    """Compress an encodable MTProto body into a ``gzip_packed`` service object.

    Args:
        body: Raw or supported encodable body.

    Returns:
        Service object containing gzip-compressed body bytes.
    """
    return GzipPacked(packed_data=gzip.compress(encode_message_body(body)))


def _validate_statuses(info: bytes, *, expected: int | None = None) -> None:
    """Check status counts and the low three bits while preserving all five flags.

    Args:
        info: One status byte per message.
        expected: Explicit ID count for unsolicited ``msgs_all_info``, or ``None`` for a state reply.
    """
    if expected is None:
        if len(info) > MAX_SERVICE_MESSAGE_IDS:
            raise ValueError("MTProto state info cannot exceed 8192 bytes")
    elif len(info) != expected:
        raise ValueError("msgs_all_info requires one status byte per message ID")
    if 0 in info.translate(_VALID_STATUS_BYTES):
        raise ValueError("MTProto message status byte is invalid")


def _encode_message_ids(constructor_id: int, msg_ids: tuple[int, ...]) -> bytes:
    """Encode a bounded acknowledgement, state or resend vector.

    Args:
        constructor_id: Service constructor before the boxed vector.
        msg_ids: IDs in request or acknowledgement order.
    """
    if len(msg_ids) > MAX_SERVICE_MESSAGE_IDS:
        raise ValueError("MTProto service vector cannot exceed 8192 message IDs")
    return encode_fast(constructor_id, (msg_ids,)) or encode_constructor_id(constructor_id) + encode_vector(
        msg_ids, "long"
    )


def _decode_long_vector(data: ByteBuffer, offset: int) -> tuple[tuple[int, ...], int]:
    """Decode a bounded acknowledgement, state or resend vector.

    Args:
        data: Service-body wire bytes.
        offset: Offset at the vector constructor.
    """
    count, _ = decode_int(data, offset + 4)
    if count > MAX_SERVICE_MESSAGE_IDS:
        raise ValueError("MTProto service vector cannot exceed 8192 message IDs")
    return decode_vector(data, offset, "long")


def _validate_container_count(count: int) -> None:
    """Check a bare container vector's count before materializing any messages.

    Args:
        count: Number of messages declared in the container.
    """
    if count < 0:
        raise ValueError("MTProto container count cannot be negative")
    if count > MAX_CONTAINER_MESSAGES:
        raise ProtocolValidationError("container_message_limit", context={"maximum": MAX_CONTAINER_MESSAGES})


def _encode_message_fields(message: MessageContainerItem) -> tuple[int, int, bytes]:
    """Encode the body shared by bare container items and boxed message copies.

    Args:
        message: Original message with a boxed TL body.
    """
    if message.seq_no < 0:
        raise ValueError("MTProto sequence number cannot be negative")
    body = encode_message_body(message.body)
    if len(body) < 4 or len(body) % 4:
        raise ValueError("MTProto container item length is invalid")
    return message.msg_id, message.seq_no, body


def _encode_container_fields(encoded_messages: tuple[tuple[int, int, bytes], ...]) -> bytes:
    """Assemble a bounded container from validated, pre-serialized messages.

    Args:
        encoded_messages: Message IDs, sequence numbers and boxed TL bodies from ``_encode_message_fields``.
    """
    _validate_container_count(len(encoded_messages))
    native = encode_fast(_MSG_CONTAINER_ID, (encoded_messages,))
    if native is not None:
        return native
    prefix = _CONTAINER_HEADER.pack(_MSG_CONTAINER_ID, len(encoded_messages))
    pack = _MESSAGE_HEADER.pack
    messages = iter(encoded_messages)
    # A long list of tiny service messages costs more in temporary headers and join buffers than in payload
    if len(encoded_messages) >= 64:
        output = BytesIO()
        write = output.write
        write(prefix)
        for msg_id, seq_no, body in messages:
            size = len(body)
            write(pack(msg_id, seq_no, size))
            if size > 256:
                # Join the remaining bulk data once, including this body's already-written header
                parts = [output.getvalue(), body]
                break
            write(body)
        else:
            return output.getvalue()
    else:
        parts = [prefix]
    for msg_id, seq_no, body in messages:
        parts.append(pack(msg_id, seq_no, len(body)))
        parts.append(body)
    return b"".join(parts)


def _materialize_message(msg_id: int, seq_no: int, body: bytes) -> MessageContainerItem:
    """Wrap one native message body as a validated view.

    Args:
        msg_id: Original message ID.
        seq_no: Original message sequence number.
        body: Encoded boxed TL body.
    """
    if seq_no < 0:
        raise ValueError("MTProto sequence number cannot be negative")
    if len(body) < 4 or len(body) % 4:
        raise ValueError("MTProto container item length is invalid")
    return MessageContainerItem(msg_id, seq_no, memoryview(body))


def _decode_message_fields(data: memoryview, offset: int) -> tuple[MessageContainerItem, int]:
    """Read one MTProto message without copying the nested body.

    Args:
        data: Complete message, container or copy body.
        offset: Start of the bare message header.
    """
    _require_length(data, offset, _MESSAGE_HEADER.size)
    msg_id, seq_no, size = _MESSAGE_HEADER.unpack_from(data, offset)
    if seq_no < 0:
        raise ValueError("MTProto sequence number cannot be negative")
    offset += _MESSAGE_HEADER.size
    end = offset + size
    if size < 4 or size % 4 or end > len(data):
        raise ValueError("MTProto container item length is invalid")
    return MessageContainerItem(msg_id, seq_no, data[offset:end]), end


def _pack_i64(value: int) -> bytes:
    """Pack one signed 64-bit MTProto integer.

    Args:
        value: Integer to encode.
    """
    return int(value).to_bytes(8, "little", signed=True)


def _pack_u64(value: int) -> bytes:
    """Pack one masked unsigned 64-bit MTProto integer.

    Args:
        value: Integer whose low 64 bits are encoded.
    """
    return int(value & 0xFFFFFFFFFFFFFFFF).to_bytes(8, "little", signed=False)


def _unpack_i64(data: ByteBuffer, offset: int) -> int:
    """Read one signed 64-bit little-endian field after checking its length.

    Args:
        data: Wire bytes containing the field.
        offset: Starting byte offset.
    """
    _require_length(data, offset, 8)
    return _SIGNED_LONG.unpack_from(data, offset)[0]


def _unpack_u64(data: ByteBuffer, offset: int) -> int:
    """Read one unsigned 64-bit little-endian field after checking its length.

    Args:
        data: Wire bytes containing the field.
        offset: Starting byte offset.
    """
    _require_length(data, offset, 8)
    return _UNSIGNED_LONG.unpack_from(data, offset)[0]


def _require_length(data: ByteBuffer, offset: int, length: int) -> None:
    """Reject a field range that is outside an MTProto payload.

    Args:
        data: Wire bytes being bounds-checked.
        offset: Requested field start offset.
        length: Requested field length in bytes.
    """
    if offset < 0 or offset + length > len(data):
        raise ValueError("MTProto payload ended before the requested field")


def _require_consumed(data: ByteBuffer, offset: int) -> None:
    """Reject recognized MTProto bodies that contain trailing bytes.

    Args:
        data: Complete recognized body bytes.
        offset: First unread byte offset.
    """
    if offset != len(data):
        raise ValueError("MTProto body has trailing bytes")


__all__ = [
    "BadMsgNotification",
    "BadServerSalt",
    "DecodedEncryptedMessage",
    "DestroyAuthKey",
    "DestroyAuthKeyResult",
    "DestroySession",
    "DestroySessionResult",
    "FutureSalt",
    "FutureSalts",
    "GetFutureSalts",
    "GzipPacked",
    "HttpWait",
    "MessageContainer",
    "MessageContainerItem",
    "MessageCopy",
    "MsgDetailedInfo",
    "MsgResendReq",
    "MsgsAck",
    "MsgsAllInfo",
    "MsgsStateInfo",
    "MsgsStateReq",
    "NewSessionCreated",
    "Pong",
    "RpcAnswerDropped",
    "RpcAnswerDroppedRunning",
    "RpcAnswerUnknown",
    "RpcDropAnswer",
    "RpcErrorBody",
    "RpcResult",
    "UnencryptedMessage",
    "decode_encrypted_message",
    "decode_message_body",
    "decode_unencrypted_message",
    "encode_encrypted_message",
    "encode_get_future_salts",
    "encode_message_body",
    "encode_ping",
    "encode_ping_delay_disconnect",
    "encode_unencrypted_message",
    "gzip_pack",
]
