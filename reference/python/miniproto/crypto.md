# miniproto.crypto

Source: https://edm115.github.io/miniproto/reference/python/miniproto/crypto/

## `miniproto.crypto`

Public cryptographic primitives for MTProto and encrypted session storage.

The optional Rust extension and Python fallback produce the same results for supported inputs. Individual wrappers document input requirements and backend selection.

## Classes

- [`EncryptedPayload`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/encryptedpayload.md) — MTProto payload components produced by :func:`encrypt_payload`.

## Functions

- [`auth_key_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/auth-key-id.md) — Return the MTProto auth-key identifier.
- [`decrypt_payload()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/decrypt-payload.md) — Verify an MTProto message key and decrypt its AES-IGE payload.
- [`derive_aes_key_iv()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/derive-aes-key-iv.md) — Derive the AES-256 key and 32-byte IGE IV required by MTProto 2.0.
- [`encrypt_payload()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/encrypt-payload.md) — Pad and AES-IGE-encrypt one MTProto payload.
- [`media_cbc_decrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/media-cbc-decrypt.md) — Decrypt block-aligned AES-256-CBC media data without unpadding it.
- [`media_cbc_encrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/media-cbc-encrypt.md) — Encrypt block-aligned media data with AES-256-CBC.
- [`media_ctr_crypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/media-ctr-crypt.md) — Apply AES-256-CTR to CDN/media bytes.
- [`message_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/mtproto/message-key.md) — Derive the 16-byte MTProto 2.0 message key.
- [`aes_256_cbc_decrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-cbc-decrypt.md) — Decrypt block-aligned AES-256-CBC bytes without unpadding.
- [`aes_256_cbc_encrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-cbc-encrypt.md) — Encrypt block-aligned bytes with AES-256-CBC.
- [`aes_256_ctr_crypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-ctr-crypt.md) — Apply AES-256-CTR to bytes for encryption or decryption.
- [`aes_256_gcm_decrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-decrypt.md) — Authenticate and decrypt AES-256-GCM session bytes.
- [`aes_256_gcm_decrypt_cryptography()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-decrypt-cryptography.md) — Authenticate and decrypt through the explicit `cryptography` AES-GCM path.
- [`aes_256_gcm_decrypt_native()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-decrypt-native.md) — Authenticate and decrypt with explicit compiled Rust AES-256-GCM.
- [`aes_256_gcm_encrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt.md) — Encrypt and authenticate session bytes with AES-256-GCM.
- [`aes_256_gcm_encrypt_cryptography()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt-cryptography.md) — Encrypt and authenticate with the explicit `cryptography` AES-GCM path.
- [`aes_256_gcm_encrypt_native()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-gcm-encrypt-native.md) — Encrypt with the explicit compiled Rust AES-256-GCM capability.
- [`aes_256_ige_decrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-ige-decrypt.md) — Decrypt block-aligned AES-256-IGE bytes.
- [`aes_256_ige_encrypt()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/aes-256-ige-encrypt.md) — Encrypt block-aligned bytes with AES-256-IGE.
- [`mtproto_decode_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/mtproto-decode-message.md) — Decrypt, authenticate and parse an MTProto encrypted message.
- [`mtproto_encode_message()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/mtproto-encode-message.md) — Build, pad and encrypt a complete MTProto encrypted message.
- [`native_available()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/native-available.md) — Report whether a complete bundled Rust backend was selected.
- [`pq_factorize()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/pq-factorize.md) — Factor the composite integer used by the MTProto handshake.
- [`scrypt_derive()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/scrypt-derive.md) — Derive key material with Scrypt through the available session backend.
- [`scrypt_derive_cryptography()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/scrypt-derive-cryptography.md) — Derive Scrypt key material with the explicit `cryptography` backend.
- [`scrypt_derive_native()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/scrypt-derive-native.md) — Derive Scrypt key material through explicit compiled Rust support.
- [`sha1_digest()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/sha1-digest.md) — Compute a SHA-1 digest for MTProto compatibility.
- [`sha256_digest()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/sha256-digest.md) — Compute a SHA-256 digest.
- [`xor_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/crypto/native/xor-bytes.md) — Return the byte-wise XOR of equal-length inputs.
