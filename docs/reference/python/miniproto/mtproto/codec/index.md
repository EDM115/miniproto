---
title: "miniproto.mtproto.codec"
description: "MTProto encrypted framing and core service-message body codecs."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.mtproto.codec"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py"
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec`

MTProto encrypted framing and core service-message body codecs.

## Classes

- [`DecodedEncryptedMessage`](./decodedencryptedmessage/) — Authenticated encrypted MTProto envelope with decrypted body and padding.
- [`UnencryptedMessage`](./unencryptedmessage/) — Unencrypted MTProto envelope carrying a message ID and raw body.
- [`MsgsAck`](./msgsack/) — MTProto `msgs_ack` body acknowledging received message IDs.
- [`MsgsStateReq`](./msgsstatereq/) — MTProto `msgs_state_req` body requesting message states.
- [`MsgsStateInfo`](./msgsstateinfo/) — MTProto `msgs_state_info` body answering a state request.
- [`MsgResendReq`](./msgresendreq/) — MTProto `msg_resend_req` body requesting retransmission of message IDs.
- [`MessageContainerItem`](./messagecontaineritem/) — One message entry inside an MTProto message container.
- [`MessageContainer`](./messagecontainer/) — MTProto `msg_container` body containing ordered message entries.
- [`MessageCopy`](./messagecopy/) — MTProto `msg_copy` wrapper for a retransmission under a fresh message ID.
- [`GzipPacked`](./gzippacked/) — MTProto `gzip_packed` service body holding compressed message bytes.
- [`Pong`](./pong/) — MTProto `pong` response identifying the original ping request.
- [`BadMsgNotification`](./badmsgnotification/) — MTProto notice that a message ID, sequence number or other field was invalid.
- [`BadServerSalt`](./badserversalt/) — MTProto bad-message notice that additionally carries a replacement server salt.
- [`NewSessionCreated`](./newsessioncreated/) — MTProto notification that establishes a new server session and salt.
- [`MsgDetailedInfo`](./msgdetailedinfo/) — A server answer the client may need to request again.
- [`MsgsAllInfo`](./msgsallinfo/) — Unsolicited status bytes for previously sent messages.
- [`GetFutureSalts`](./getfuturesalts/) — Request future server salts with `get_future_salts`.
- [`FutureSalt`](./futuresalt/) — A server salt valid during a specific time interval.
- [`FutureSalts`](./futuresalts/) — Server reply to get_future_salts, correlated by the request message ID.
- [`DestroySession`](./destroysession/) — Ask the server to forget another session using the same authorization key.
- [`DestroySessionResult`](./destroysessionresult/) — Server reply identifying the session whose deletion was requested.
- [`DestroyAuthKey`](./destroyauthkey/) — Request destruction of a permanent authorization key with `destroy_auth_key`.
- [`DestroyAuthKeyResult`](./destroyauthkeyresult/) — Server result for `destroy_auth_key`.
- [`HttpWait`](./httpwait/) — HTTP-only long-poll parameters, in milliseconds.
- [`RpcDropAnswer`](./rpcdropanswer/) — Request cancellation of delivery of an earlier RPC response.
- [`RpcAnswerUnknown`](./rpcanswerunknown/) — The server has no record of the RPC whose answer was dropped.
- [`RpcAnswerDroppedRunning`](./rpcanswerdroppedrunning/) — The server stopped delivery of the answer while the RPC was running.
- [`RpcAnswerDropped`](./rpcanswerdropped/) — An RPC response removed from the server's outgoing queue.
- [`RpcErrorBody`](./rpcerrorbody/) — Decoded MTProto `rpc_error` result body.
- [`RpcResult`](./rpcresult/) — MTProto `rpc_result` body containing raw or decoded result data.

## Functions

- [`encode_unencrypted_message()`](./encode-unencrypted-message/) — Frame an unencrypted MTProto message with `auth_key_id = 0`.
- [`decode_unencrypted_message()`](./decode-unencrypted-message/) — Validate and decode an unencrypted MTProto envelope.
- [`encode_encrypted_message()`](./encode-encrypted-message/) — Encrypt and frame one MTProto message using the configured authorization key.
- [`decode_encrypted_message()`](./decode-encrypted-message/) — Authenticate, decrypt and parse one MTProto encrypted envelope.
- [`encode_message_body()`](./encode-message-body/) — Encode raw, generated or built-in MTProto service message bodies.
- [`decode_message_body()`](./decode-message-body/) — Decode recognized MTProto service bodies, returning unknown input unchanged.
- [`encode_get_future_salts()`](./encode-get-future-salts/) — Encode an MTProto `get_future_salts` request.
- [`encode_ping()`](./encode-ping/) — Encode an MTProto `ping` service body.
- [`encode_ping_delay_disconnect()`](./encode-ping-delay-disconnect/) — Encode an MTProto `ping_delay_disconnect` service body.
- [`gzip_pack()`](./gzip-pack/) — Compress an encodable MTProto body into a `gzip_packed` service object.
