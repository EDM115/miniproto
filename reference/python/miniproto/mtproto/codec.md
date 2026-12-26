# miniproto.mtproto.codec

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/

## `miniproto.mtproto.codec`

MTProto encrypted framing and core service-message body codecs.

## Classes

- [`DecodedEncryptedMessage`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decodedencryptedmessage.md) — Authenticated encrypted MTProto envelope with decrypted body and padding.
- [`UnencryptedMessage`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/unencryptedmessage.md) — Unencrypted MTProto envelope carrying a message ID and raw body.
- [`MsgsAck`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsack.md) — MTProto `msgs_ack` body acknowledging received message IDs.
- [`MsgsStateReq`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsstatereq.md) — MTProto `msgs_state_req` body requesting message states.
- [`MsgsStateInfo`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsstateinfo.md) — MTProto `msgs_state_info` body answering a state request.
- [`MsgResendReq`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgresendreq.md) — MTProto `msg_resend_req` body requesting retransmission of message IDs.
- [`MessageContainerItem`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecontaineritem.md) — One message entry inside an MTProto message container.
- [`MessageContainer`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecontainer.md) — MTProto `msg_container` body containing ordered message entries.
- [`MessageCopy`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecopy.md) — MTProto `msg_copy` wrapper for a retransmission under a fresh message ID.
- [`GzipPacked`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzippacked.md) — MTProto `gzip_packed` service body holding compressed message bytes.
- [`Pong`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/pong.md) — MTProto `pong` response identifying the original ping request.
- [`BadMsgNotification`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/badmsgnotification.md) — MTProto notice that a message ID, sequence number or other field was invalid.
- [`BadServerSalt`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/badserversalt.md) — MTProto bad-message notice that additionally carries a replacement server salt.
- [`NewSessionCreated`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/newsessioncreated.md) — MTProto notification that establishes a new server session and salt.
- [`MsgDetailedInfo`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgdetailedinfo.md) — A server answer the client may need to request again.
- [`MsgsAllInfo`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/msgsallinfo.md) — Unsolicited status bytes for previously sent messages.
- [`GetFutureSalts`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/getfuturesalts.md) — Request future server salts with `get_future_salts`.
- [`FutureSalt`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/futuresalt.md) — A server salt valid during a specific time interval.
- [`FutureSalts`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/futuresalts.md) — Server reply to get_future_salts, correlated by the request message ID.
- [`DestroySession`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroysession.md) — Ask the server to forget another session using the same authorization key.
- [`DestroySessionResult`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroysessionresult.md) — Server reply identifying the session whose deletion was requested.
- [`DestroyAuthKey`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroyauthkey.md) — Request destruction of a permanent authorization key with `destroy_auth_key`.
- [`DestroyAuthKeyResult`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroyauthkeyresult.md) — Server result for `destroy_auth_key`.
- [`HttpWait`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/httpwait.md) — HTTP-only long-poll parameters, in milliseconds.
- [`RpcDropAnswer`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcdropanswer.md) — Request cancellation of delivery of an earlier RPC response.
- [`RpcAnswerUnknown`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcanswerunknown.md) — The server has no record of the RPC whose answer was dropped.
- [`RpcAnswerDroppedRunning`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcanswerdroppedrunning.md) — The server stopped delivery of the answer while the RPC was running.
- [`RpcAnswerDropped`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcanswerdropped.md) — An RPC response removed from the server's outgoing queue.
- [`RpcErrorBody`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcerrorbody.md) — Decoded MTProto `rpc_error` result body.
- [`RpcResult`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcresult.md) — MTProto `rpc_result` body containing raw or decoded result data.

## Functions

- [`encode_unencrypted_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-unencrypted-message.md) — Frame an unencrypted MTProto message with `auth_key_id = 0`.
- [`decode_unencrypted_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-unencrypted-message.md) — Validate and decode an unencrypted MTProto envelope.
- [`encode_encrypted_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-encrypted-message.md) — Encrypt and frame one MTProto message using the configured authorization key.
- [`decode_encrypted_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-encrypted-message.md) — Authenticate, decrypt and parse one MTProto encrypted envelope.
- [`encode_message_body()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-message-body.md) — Encode raw, generated or built-in MTProto service message bodies.
- [`decode_message_body()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-message-body.md) — Decode recognized MTProto service bodies, returning unknown input unchanged.
- [`encode_get_future_salts()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-get-future-salts.md) — Encode an MTProto `get_future_salts` request.
- [`encode_ping()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-ping.md) — Encode an MTProto `ping` service body.
- [`encode_ping_delay_disconnect()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-ping-delay-disconnect.md) — Encode an MTProto `ping_delay_disconnect` service body.
- [`gzip_pack()`](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/gzip-pack.md) — Compress an encodable MTProto body into a `gzip_packed` service object.
