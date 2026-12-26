# miniproto_native::crypto

Source: https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/

## Provenance

- Rust visibility: `crate`
- Source: [`rust/miniproto/src/crypto.rs`](https://github.com/EDM115/miniproto/blob/master/rust/miniproto/src/crypto.rs#L1)
- Python exposure: Not evidenced by static PyO3 attributes.

## Documented items

- [`miniproto_native::crypto::aes_256_cbc_decrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-cbc-decrypt.md)
- [`miniproto_native::crypto::aes_256_cbc_encrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-cbc-encrypt.md)
- [`miniproto_native::crypto::aes_256_ctr_crypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-ctr-crypt.md)
- [`miniproto_native::crypto::aes_256_gcm_decrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-gcm-decrypt.md)
- [`miniproto_native::crypto::aes_256_gcm_encrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-gcm-encrypt.md)
- [`miniproto_native::crypto::aes_256_ige_decrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-ige-decrypt.md)
- [`miniproto_native::crypto::aes_256_ige_encrypt()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/aes-256-ige-encrypt.md)
- [`miniproto_native::crypto::mtproto_auth_key_id()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/mtproto-auth-key-id.md)
- [`miniproto_native::crypto::mtproto_decrypt_payload()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/mtproto-decrypt-payload.md)
- [`miniproto_native::crypto::mtproto_derive_aes_key_iv()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/mtproto-derive-aes-key-iv.md)
- [`miniproto_native::crypto::mtproto_encrypt_payload()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/mtproto-encrypt-payload.md)
- [`miniproto_native::crypto::mtproto_message_key()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/mtproto-message-key.md)
- [`miniproto_native::crypto::native_available()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/native-available.md)
- [`miniproto_native::crypto::pq_factorize()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/pq-factorize.md)
- [`miniproto_native::crypto::register()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/register.md)
- [`miniproto_native::crypto::scrypt_derive()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/scrypt-derive.md)
- [`miniproto_native::crypto::sha1_digest()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/sha1-digest.md)
- [`miniproto_native::crypto::sha256_digest()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/sha256-digest.md)
- [`miniproto_native::crypto::xor_bytes()`](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto/xor-bytes.md)

*miniproto_native / [crypto](https://edm115.github.io/miniproto/reference/rust/miniproto-native/crypto.md)*

---

Registers cryptographic Python callables.
Native cryptographic primitives used by MTProto and its Python fallback-compatible API.

Each `#[pyfunction]` is exported under its Rust name in `miniproto._native`. Selected wrappers detach for large workloads, while `*_raw` functions operate without Python objects. PyO3 conversion errors propagate unchanged, and algorithm or byte-shape validation returns `ValueError`. Python wrappers may select a fallback even when these native exports are available.

## Functions

### `detach_if_large()`

```rust
fn detach_if_large<T, F>(py: Python<'_>, work_bytes: usize, f: F) -> T
where
    T: Ungil,
    F: Ungil + FnOnce() -> T
```

*Defined in `rust/miniproto/src/crypto.rs:50-60`*

Runs `f` without the GIL when its input work estimate exceeds the native threshold.

`work_bytes` controls thread detachment, and `f` must satisfy PyO3's `Ungil` requirements. Detachment releases the GIL on GIL-enabled builds. The computation remains synchronous.

#### Arguments

- `T`: The GIL-independent result type returned by `f`.
- `F`: The one-shot GIL-independent closure performing the native operation.
- `py`: The acquired GIL token that can detach `f`.
- `work_bytes`: Conservative byte-work estimate compared with the detach threshold.
- `f`: The native computation to run attached or detached.

### `build_bytes()`

```rust
fn build_bytes<T, F>(py: Python<'_>, len: usize, work_bytes: usize, fill: F) -> PyResult<(Bound<'_, pyo3::types::PyBytes>, T)>
where
    PyResult<T>: Ungil,
    F: Send + FnOnce(&mut [u8]) -> PyResult<T>
```

*Defined in `rust/miniproto/src/crypto.rs:74-90`*

Fill a fresh, unpublished Python bytes object and return any associated metadata

The callback sees only the exclusive byte slice. On error the bytes are discarded, so unauthenticated plaintext cannot escape to Python.

#### Arguments

- `T`: Metadata produced alongside the bytes.
- `F`: Native operation filling the buffer before publication.
- `py`: Attached Python thread allocating the result.
- `len`: Exact returned byte length.
- `work_bytes`: Input work estimate for GIL release.
- `fill`: Native operation to run attached or detached.

### `register()`

```rust
fn register(m: &Bound<'_, pyo3::types::PyModule>) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:99-119`*

Registers this module's fallback-compatible Python callables on `miniproto._native`.

Returns a PyO3 exception if a callable cannot be added to `m`.

#### Arguments

- `m`: The Python extension module receiving the crypto callables.

### `native_available()`

```rust
fn native_available() -> bool
```

*Defined in `rust/miniproto/src/crypto.rs:124-126`*

Implements Python `native_available`, which always returns `true` while this compiled callable
is importable. Python fallback selection happens before this function can be called.

### `__pyfunction_native_available`

```rust
unsafe fn __pyfunction_native_available<'py>(py: ::pyo3::Python<'py>, _slf: *mut ::pyo3::ffi::PyObject) -> ::pyo3::PyResult<*mut ::pyo3::ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:123`*

### `sha1_digest()`

```rust
fn sha1_digest(py: Python<'_>, data: std::borrow::Cow<'_, [u8]>) -> Vec<u8>
```

*Defined in `rust/miniproto/src/crypto.rs:137-139`*

Computes Python `sha1_digest(data)` and returns the 20-byte SHA-1 digest.

Large inputs are hashed with the GIL released.

#### Arguments

- `py`: The acquired GIL token used to detach a large hash operation.
- `data`: Bytes to hash.

### `__pyfunction_sha1_digest`

```rust
unsafe fn __pyfunction_sha1_digest<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:136`*

### `sha256_digest()`

```rust
fn sha256_digest(py: Python<'_>, data: std::borrow::Cow<'_, [u8]>) -> Vec<u8>
```

*Defined in `rust/miniproto/src/crypto.rs:150-152`*

Computes Python `sha256_digest(data)` and returns the 32-byte SHA-256 digest.

Large inputs are hashed with the GIL released.

#### Arguments

- `py`: The acquired GIL token used to detach a large hash operation.
- `data`: Bytes to hash.

### `__pyfunction_sha256_digest`

```rust
unsafe fn __pyfunction_sha256_digest<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:149`*

### `mtproto_auth_key_id()`

```rust
fn mtproto_auth_key_id(auth_key: &[u8]) -> PyResult<[u8; 8]>
```

*Defined in `rust/miniproto/src/crypto.rs:162-164`*

Computes Python `mtproto_auth_key_id(auth_key)` from a validated 256-byte key.

Returns `ValueError` when `auth_key` has the wrong length.

#### Arguments

- `auth_key`: The 256-byte MTProto authorization key.

### `__pyfunction_mtproto_auth_key_id`

```rust
unsafe fn __pyfunction_mtproto_auth_key_id<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:161`*

### `mtproto_message_key()`

```rust
fn mtproto_message_key(py: Python<'_>, auth_key: std::borrow::Cow<'_, [u8]>, plaintext_with_padding: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<[u8; 16]>
```

*Defined in `rust/miniproto/src/crypto.rs:178-193`*

Computes Python `mtproto_message_key` for padded plaintext and one MTProto direction.

Returns a 16-byte message key; rejects an invalid authorization key and releases the GIL for
large inputs.

#### Arguments

- `py`: The acquired GIL token used to detach a large hash operation.
- `auth_key`: The 256-byte MTProto authorization key.
- `plaintext_with_padding`: Inner plaintext including padding, with no alignment or padding validation here
- `client_to_server`: Selects the directional MTProto key offset.

### `__pyfunction_mtproto_message_key`

```rust
unsafe fn __pyfunction_mtproto_message_key<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:177`*

### `mtproto_derive_aes_key_iv()`

```rust
fn mtproto_derive_aes_key_iv(py: Python<'_>, auth_key: std::borrow::Cow<'_, [u8]>, msg_key: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<([u8; 32], [u8; 32])>
```

*Defined in `rust/miniproto/src/crypto.rs:206-222`*

Derives the AES-256 key and IV used by Python `mtproto_derive_aes_key_iv`.

Returns `(key, iv)` after validating both inputs. Valid inputs total 272 bytes (`auth_key` 256 plus `msg_key` 16), so successful derivations run below the detach threshold.

#### Arguments

- `py`: The acquired GIL token retained by this bounded-size operation.
- `auth_key`: The 256-byte MTProto authorization key.
- `msg_key`: The 16-byte MTProto message key.
- `client_to_server`: Selects the directional MTProto key offset.

### `__pyfunction_mtproto_derive_aes_key_iv`

```rust
unsafe fn __pyfunction_mtproto_derive_aes_key_iv<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:205`*

### `mtproto_encrypt_payload()`

```rust
fn mtproto_encrypt_payload<'py>(py: Python<'py>, auth_key: std::borrow::Cow<'_, [u8]>, plaintext_with_padding: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<([u8; 8], [u8; 16], Bound<'py, pyo3::types::PyBytes>)>
```

*Defined in `rust/miniproto/src/crypto.rs:236-251`*

Encrypts padded MTProto plaintext for Python `mtproto_encrypt_payload`.

Returns `(auth_key_id, msg_key, ciphertext)` or `ValueError` for invalid key or block input;
large work runs without the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `auth_key`: The 256-byte MTProto authorization key.
- `plaintext_with_padding`: AES-block-aligned inner plaintext to encrypt.
- `client_to_server`: Selects the directional MTProto key schedule.

### `__pyfunction_mtproto_encrypt_payload`

```rust
unsafe fn __pyfunction_mtproto_encrypt_payload<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:235`*

### `mtproto_decrypt_payload()`

```rust
fn mtproto_decrypt_payload<'py>(py: Python<'py>, auth_key: std::borrow::Cow<'_, [u8]>, msg_key: std::borrow::Cow<'_, [u8]>, ciphertext: std::borrow::Cow<'_, [u8]>, client_to_server: bool) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:266-281`*

Decrypts and verifies Python `mtproto_decrypt_payload` ciphertext.

Returns padded plaintext or `ValueError` for invalid lengths, key material or message-key
verification; large work runs without the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large decryption work.
- `auth_key`: The 256-byte MTProto authorization key.
- `msg_key`: The 16-byte message key to verify.
- `ciphertext`: AES-IGE ciphertext whose length must be an AES-block multiple.
- `client_to_server`: Selects the directional MTProto key schedule.

### `__pyfunction_mtproto_decrypt_payload`

```rust
unsafe fn __pyfunction_mtproto_decrypt_payload<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:265`*

### `xor_bytes()`

```rust
fn xor_bytes(left: &[u8], right: &[u8]) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:292-294`*

Returns the bytewise exclusive-or of Python `xor_bytes(left, right)` inputs.

Returns `ValueError` unless both inputs have equal length.

#### Arguments

- `left`: First equal-length byte sequence.
- `right`: Second equal-length byte sequence.

### `__pyfunction_xor_bytes`

```rust
unsafe fn __pyfunction_xor_bytes<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:291`*

### `aes_256_ige_encrypt()`

```rust
fn aes_256_ige_encrypt<'py>(py: Python<'py>, plaintext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:308-322`*

Encrypts block-aligned bytes with Python `aes_256_ige_encrypt`.

Requires a 32-byte key and IV; returns `ValueError` for invalid lengths and releases the GIL
for large plaintexts.

#### Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.

### `__pyfunction_aes_256_ige_encrypt`

```rust
unsafe fn __pyfunction_aes_256_ige_encrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:307`*

### `aes_256_ige_decrypt()`

```rust
fn aes_256_ige_decrypt<'py>(py: Python<'py>, ciphertext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:336-349`*

Decrypts block-aligned bytes with Python `aes_256_ige_decrypt`.

Requires a 32-byte key and IV; returns `ValueError` for invalid lengths and releases the GIL
for large ciphertexts.

#### Arguments

- `py`: The acquired GIL token used to detach large decryption work.
- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.

### `__pyfunction_aes_256_ige_decrypt`

```rust
unsafe fn __pyfunction_aes_256_ige_decrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:335`*

### `aes_256_cbc_encrypt()`

```rust
fn aes_256_cbc_encrypt<'py>(py: Python<'py>, plaintext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:363-376`*

Encrypts block-aligned bytes with Python `aes_256_cbc_encrypt` without padding.

Requires 32-byte key and 16-byte IV inputs; invalid lengths become `ValueError` and large
plaintexts release the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large encryption work.
- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.

### `__pyfunction_aes_256_cbc_encrypt`

```rust
unsafe fn __pyfunction_aes_256_cbc_encrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:362`*

### `aes_256_cbc_decrypt()`

```rust
fn aes_256_cbc_decrypt<'py>(py: Python<'py>, ciphertext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:390-403`*

Decrypts block-aligned bytes with Python `aes_256_cbc_decrypt` without padding.

Requires 32-byte key and 16-byte IV inputs; invalid lengths become `ValueError` and large
ciphertexts release the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large decryption work.
- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.

### `__pyfunction_aes_256_cbc_decrypt`

```rust
unsafe fn __pyfunction_aes_256_cbc_decrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:389`*

### `aes_256_ctr_crypt()`

```rust
fn aes_256_ctr_crypt<'py>(py: Python<'py>, data: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, iv: std::borrow::Cow<'_, [u8]>) -> PyResult<Bound<'py, pyo3::types::PyBytes>>
```

*Defined in `rust/miniproto/src/crypto.rs:417-429`*

Applies Python `aes_256_ctr_crypt` to data using AES-CTR keystream XOR.

The same routine encrypts and decrypts; it validates the 32-byte key and 16-byte counter IV,
and releases the GIL for large data.

#### Arguments

- `py`: The acquired GIL token used to detach large counter-mode work.
- `data`: Bytes to encrypt or decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte initial counter block.

### `__pyfunction_aes_256_ctr_crypt`

```rust
unsafe fn __pyfunction_aes_256_ctr_crypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:416`*

### `aes_256_gcm_encrypt()`

```rust
fn aes_256_gcm_encrypt(py: Python<'_>, plaintext: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, nonce: std::borrow::Cow<'_, [u8]>, associated_data: std::borrow::Cow<'_, [u8]>) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:444-455`*

Authenticated-encrypts Python `aes_256_gcm_encrypt` plaintext and associated data.

Returns ciphertext followed by its GCM tag or `ValueError` for a bad 32-byte key, 12-byte
nonce or encryption failure; large work releases the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large authenticated-encryption work.
- `plaintext`: Bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `nonce`: The 12-byte GCM nonce.
- `associated_data`: Authenticated bytes that are not encrypted.

### `__pyfunction_aes_256_gcm_encrypt`

```rust
unsafe fn __pyfunction_aes_256_gcm_encrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:443`*

### `aes_256_gcm_decrypt()`

```rust
fn aes_256_gcm_decrypt(py: Python<'_>, ciphertext_and_tag: std::borrow::Cow<'_, [u8]>, key: std::borrow::Cow<'_, [u8]>, nonce: std::borrow::Cow<'_, [u8]>, associated_data: std::borrow::Cow<'_, [u8]>) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:470-481`*

Authenticated-decrypts Python `aes_256_gcm_decrypt` ciphertext-and-tag bytes.

Returns plaintext or `ValueError` for invalid key/nonce material or authentication failure;
large work releases the GIL.

#### Arguments

- `py`: The acquired GIL token used to detach large authenticated-decryption work.
- `ciphertext_and_tag`: GCM ciphertext followed by its authentication tag.
- `key`: The 32-byte AES-256 key.
- `nonce`: The 12-byte GCM nonce.
- `associated_data`: Authenticated bytes that are not encrypted.

### `__pyfunction_aes_256_gcm_decrypt`

```rust
unsafe fn __pyfunction_aes_256_gcm_decrypt<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:469`*

### `scrypt_derive()`

```rust
fn scrypt_derive(py: Python<'_>, password: std::borrow::Cow<'_, [u8]>, salt: std::borrow::Cow<'_, [u8]>, n: u32, r: u32, p: u32, length: usize) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:499-516`*

Derives Python `scrypt_derive` bytes from password, salt and scrypt cost parameters.

`n` must be a power of two above one and `length` is limited to 1..=1024; invalid parameters
return `ValueError`. Estimated memory is capped at 256 MiB and aggregate work at 1 GiB. The
GIL is released when the `128 * n * r * p` work estimate exceeds 4 KiB.

#### Arguments

- `py`: The acquired GIL token used to detach only sufficiently large scrypt work.
- `password`: Password bytes accepted by scrypt.
- `salt`: Salt bytes accepted by scrypt.
- `n`: CPU/memory cost, required to be a power of two greater than one.
- `r`: scrypt block-size cost parameter.
- `p`: scrypt parallelization cost parameter.
- `length`: Requested derived-key length in the inclusive range 1..=1024.

### `__pyfunction_scrypt_derive`

```rust
unsafe fn __pyfunction_scrypt_derive<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:498`*

### `pq_factorize()`

```rust
fn pq_factorize(py: Python<'_>, pq: u64) -> PyResult<(u64, u64)>
```

*Defined in `rust/miniproto/src/crypto.rs:528-530`*

Factorizes Python `pq_factorize(pq)` into ordered nontrivial `u64` factors.

Returns `ValueError` for non-composite values and runs the potentially expensive search with
the GIL released.

#### Arguments

- `py`: The acquired GIL token used to detach the factorization search.
- `pq`: Composite MTProto handshake value to split into ordered factors.

### `__pyfunction_pq_factorize`

```rust
unsafe fn __pyfunction_pq_factorize<'py>(py: Python<'py>, _slf: *mut ffi::PyObject, _args: *const *mut ffi::PyObject, _nargs: ffi::Py_ssize_t, _kwargs: *mut ffi::PyObject) -> PyResult<*mut ffi::PyObject>
```

*Defined in `rust/miniproto/src/crypto.rs:527`*

### `sha1_digest_raw()`

```rust
fn sha1_digest_raw(data: &[u8]) -> Vec<u8>
```

*Defined in `rust/miniproto/src/crypto.rs:537-539`*

Computes SHA-1 for Rust callers without Python or GIL interaction.

#### Arguments

- `data`: Bytes to hash.

### `sha256_digest_raw()`

```rust
fn sha256_digest_raw(data: &[u8]) -> Vec<u8>
```

*Defined in `rust/miniproto/src/crypto.rs:546-548`*

Computes SHA-256 for Rust callers without Python or GIL interaction.

#### Arguments

- `data`: Bytes to hash.

### `mtproto_auth_key_id_raw()`

```rust
fn mtproto_auth_key_id_raw(auth_key: &[u8]) -> PyResult<[u8; 8]>
```

*Defined in `rust/miniproto/src/crypto.rs:557-561`*

Derives the trailing eight SHA-1 bytes that identify a validated MTProto authorization key.

Returns `ValueError` if the key is not exactly 256 bytes; does not acquire the GIL.

#### Arguments

- `auth_key`: Authorization key whose SHA-1 tail supplies the identifier.

### `mtproto_message_key_raw()`

```rust
fn mtproto_message_key_raw(auth_key: &[u8], plaintext_with_padding: &[u8], client_to_server: bool) -> [u8; 16]
```

*Defined in `rust/miniproto/src/crypto.rs:573-581`*

Derives an MTProto 2.0 message key from a validated authorization key and padded plaintext.

Callers must validate the authorization-key length before use because this internal primitive
slices its fixed protocol ranges directly.

#### Arguments

- `auth_key`: Previously validated 256-byte authorization key.
- `plaintext_with_padding`: Padded inner plaintext to include in the SHA-256 derivation.
- `client_to_server`: Selects the directional key offset.

### `mtproto_message_key_large_raw()`

```rust
fn mtproto_message_key_large_raw(auth_key: &[u8], plaintext_with_padding: &[u8], client_to_server: bool) -> [u8; 32]
```

*Defined in `rust/miniproto/src/crypto.rs:590-600`*

Computes the directional digest shared by the message key and quick acknowledgement.

#### Arguments

- `auth_key`: Previously validated 256-byte authorization key.
- `plaintext_with_padding`: Entire unencrypted MTProto body including padding.
- `client_to_server`: Selects the sender's key offset.

### `mtproto_derive_aes_key_iv_raw()`

```rust
fn mtproto_derive_aes_key_iv_raw(auth_key: &[u8], msg_key: &[u8], client_to_server: bool) -> ([u8; 32], [u8; 32])
```

*Defined in `rust/miniproto/src/crypto.rs:611-631`*

Derives the MTProto 2.0 AES-IGE key and IV from validated fixed-width key material.

Callers must validate `auth_key` and `msg_key` before calling; the function has no GIL use.

#### Arguments

- `auth_key`: Previously validated 256-byte authorization key.
- `msg_key`: Previously validated 16-byte message key.
- `client_to_server`: Selects the directional key offset.

### `mtproto_encrypt_payload_in_place()`

```rust
fn mtproto_encrypt_payload_in_place(auth_key: &[u8], plaintext_with_padding: &mut [u8], client_to_server: bool) -> PyResult<([u8; 8], [u8; 16])>
```

*Defined in `rust/miniproto/src/crypto.rs:642-653`*

Encrypts padded plaintext in place, returning the auth-key identifier and message key.

Returns `ValueError` for malformed keys or non-block-aligned plaintext; no GIL interaction.

#### Arguments

- `auth_key`: 256-byte authorization key used for id, message key and AES derivation.
- `plaintext_with_padding`: AES-block-aligned inner plaintext replaced with the ciphertext.
- `client_to_server`: Selects the directional MTProto key schedule.

### `mtproto_decrypt_payload_raw()`

```rust
fn mtproto_decrypt_payload_raw(auth_key: &[u8], msg_key: &[u8], ciphertext: &[u8], client_to_server: bool) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:665-683`*

Decrypts and authenticates an MTProto payload using validated directional key derivation.

Returns `ValueError` for malformed inputs or a message-key mismatch; no GIL interaction.

#### Arguments

- `auth_key`: 256-byte authorization key used for directional AES derivation.
- `msg_key`: 16-byte message key expected after decryption.
- `ciphertext`: AES-block-aligned encrypted payload.
- `client_to_server`: Selects the directional MTProto key schedule.

### `mtproto_decrypt_payload_into()`

```rust
fn mtproto_decrypt_payload_into(auth_key: &[u8], msg_key: &[u8], ciphertext: &[u8], client_to_server: bool, plaintext: &mut [u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:694-708`*

Decrypts and authenticates a payload into an unpublished output slice

#### Arguments

- `auth_key`: Validated 256-byte authorization key.
- `msg_key`: Validated 16-byte message key expected after decryption.
- `ciphertext`: AES-block-aligned encrypted payload.
- `client_to_server`: Selects the directional MTProto key schedule.
- `plaintext`: Destination matching the ciphertext length, usable only after success.

### `xor_bytes_raw()`

```rust
fn xor_bytes_raw(left: &[u8], right: &[u8]) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:718-725`*

Computes bytewise XOR for equal-length Rust byte slices.

Returns `ValueError` for unequal lengths and does not use the GIL.

#### Arguments

- `left`: First equal-length byte slice.
- `right`: Second equal-length byte slice.

### `aes_256_ige_encrypt_in_place()`

```rust
fn aes_256_ige_encrypt_in_place(data: &mut [u8], key: &[u8], iv: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:734-756`*

Encrypts the padded payload in its final MTProto packet buffer.

#### Arguments

- `data`: Block-aligned payload replaced in place with ciphertext.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte IGE initialization vector.

### `aes_256_ige_decrypt_into()`

```rust
fn aes_256_ige_decrypt_into(ciphertext: &[u8], key: &[u8], iv: &[u8], output: &mut [u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:768-800`*

Decrypts a block-aligned AES-256 IGE ciphertext for Rust callers.

Returns `ValueError` unless the key, IV and ciphertext lengths meet AES-IGE requirements.

#### Arguments

- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 32-byte AES-IGE initialization vector.
- `output`: Destination with the same length as the ciphertext.

### `aes_256_cbc_encrypt_into()`

```rust
fn aes_256_cbc_encrypt_into(plaintext: &[u8], key: &[u8], iv: &[u8], output: &mut [u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:812-834`*

Encrypts a block-aligned byte slice with unpadded AES-256 CBC.

The caller checks the key, IV, plaintext and destination lengths before allocation.

#### Arguments

- `plaintext`: AES-block-aligned bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.
- `output`: Destination matching the plaintext length.

### `aes_256_cbc_decrypt_into()`

```rust
fn aes_256_cbc_decrypt_into(ciphertext: &[u8], key: &[u8], iv: &[u8], output: &mut [u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:846-877`*

Decrypts a block-aligned unpadded AES-256 CBC ciphertext.

The caller checks the key, IV, ciphertext and destination lengths before allocation.

#### Arguments

- `ciphertext`: AES-block-aligned bytes to decrypt.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte CBC initialization vector.
- `output`: Destination matching the ciphertext length.

### `aes_256_ctr_crypt_into()`

```rust
fn aes_256_ctr_crypt_into(data: &[u8], key: &[u8], iv: &[u8], output: &mut [u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:889-918`*

XORs bytes with an AES-256 CTR keystream; the same operation encrypts and decrypts.

The caller checks the key, IV and destination lengths before allocation.

#### Arguments

- `data`: Bytes to XOR with the generated CTR keystream.
- `key`: The 32-byte AES-256 key.
- `iv`: The 16-byte initial counter block.
- `output`: Destination matching the input length, including any partial final block.

### `aes_256_gcm_encrypt_raw()`

```rust
fn aes_256_gcm_encrypt_raw(plaintext: &[u8], key: &[u8], nonce: &[u8], associated_data: &[u8]) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:930-951`*

Authenticated-encrypts plaintext with AES-256 GCM and returns ciphertext plus tag.

Returns `ValueError` for an invalid key or nonce or if the cipher rejects the operation.

#### Arguments

- `plaintext`: Bytes to encrypt.
- `key`: The 32-byte AES-256 key.
- `nonce`: The 12-byte GCM nonce.
- `associated_data`: Authenticated bytes that are not encrypted.

### `aes_256_gcm_decrypt_raw()`

```rust
fn aes_256_gcm_decrypt_raw(ciphertext_and_tag: &[u8], key: &[u8], nonce: &[u8], associated_data: &[u8]) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:963-984`*

Authenticated-decrypts AES-256 GCM ciphertext-and-tag data.

Returns `ValueError` for invalid key/nonce material or a failed authentication check.

#### Arguments

- `ciphertext_and_tag`: GCM ciphertext followed by its authentication tag.
- `key`: The 32-byte AES-256 key.
- `nonce`: The 12-byte GCM nonce.
- `associated_data`: Authenticated bytes that are not encrypted.

### `scrypt_derive_raw()`

```rust
fn scrypt_derive_raw(password: &[u8], salt: &[u8], n: u32, r: u32, p: u32, length: usize) -> PyResult<Vec<u8>>
```

*Defined in `rust/miniproto/src/crypto.rs:999-1035`*

Runs scrypt with the library's output and resource limits for Rust callers

Returns `ValueError` for invalid cost parameters, an unsupported output length or derivation
failure.  This is a synchronous, GIL-free primitive.

#### Arguments

- `password`: Password bytes accepted by scrypt.
- `salt`: Salt bytes accepted by scrypt.
- `n`: CPU/memory cost, required to be a power of two greater than one.
- `r`: scrypt block-size cost parameter.
- `p`: scrypt parallelization cost parameter.
- `length`: Requested derived-key length in the inclusive range 1..=1024.

### `pq_factorize_raw()`

```rust
fn pq_factorize_raw(pq: u64) -> PyResult<(u64, u64)>
```

*Defined in `rust/miniproto/src/crypto.rs:1044-1059`*

Finds and orders the two nontrivial factors of an MTProto `pq` value.

Returns `ValueError` for values below four, primes or an exhausted factorization budget

#### Arguments

- `pq`: Candidate composite integer to split into its two ordered factors.

### `validate_auth_key()`

```rust
fn validate_auth_key(auth_key: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1068-1073`*

Validates the fixed 256-byte MTProto authorization-key width.

Returns `ValueError` rather than allowing fixed-offset protocol code to panic.

#### Arguments

- `auth_key`: Candidate authorization key expected to contain 256 bytes.

### `validate_msg_key()`

```rust
fn validate_msg_key(msg_key: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1082-1087`*

Validates the fixed 16-byte MTProto message-key width.

Returns `ValueError` on a malformed input slice.

#### Arguments

- `msg_key`: Candidate message key expected to contain 16 bytes.

### `validate_block_multiple()`

```rust
fn validate_block_multiple(data: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1096-1103`*

Validates that AES block-mode input has a whole-number count of AES blocks.

Returns `ValueError` when the byte length is not divisible by 16.

#### Arguments

- `data`: Candidate AES block-mode input.

### `validate_aes_key()`

```rust
fn validate_aes_key(key: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1110-1115`*

Validates a 32-byte AES-256 key and returns `ValueError` otherwise.

#### Arguments

- `key`: Candidate AES-256 key.

### `validate_ige_iv()`

```rust
fn validate_ige_iv(iv: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1122-1127`*

Validates the two-block, 32-byte IV required by AES-IGE.

#### Arguments

- `iv`: Candidate AES-IGE initialization vector.

### `validate_cbc_ctr_iv()`

```rust
fn validate_cbc_ctr_iv(iv: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1134-1139`*

Validates the one-block IV or counter used by CBC and CTR modes.

#### Arguments

- `iv`: Candidate CBC initialization vector or CTR counter block.

### `validate_gcm_nonce()`

```rust
fn validate_gcm_nonce(nonce: &[u8]) -> PyResult<()>
```

*Defined in `rust/miniproto/src/crypto.rs:1146-1151`*

Validates the 12-byte nonce mandated by this AES-GCM interface.

#### Arguments

- `nonce`: Candidate AES-GCM nonce.

### `direction_offset()`

```rust
fn direction_offset(client_to_server: bool) -> usize
```

*Defined in `rust/miniproto/src/crypto.rs:1158-1160`*

Returns the MTProto key-schedule offset for the requested packet direction.

#### Arguments

- `client_to_server`: Whether the packet travels from client to server.

### `xor_block()`

```rust
fn xor_block(left: &[u8; 16], right: &[u8; 16]) -> [u8; 16]
```

*Defined in `rust/miniproto/src/crypto.rs:1168-1174`*

Computes a fixed-width XOR block used by the AES block-mode loops.

#### Arguments

- `left`: First AES-sized block.
- `right`: Second AES-sized block.

### `gcd()`

```rust
fn gcd(left: u64, right: u64) -> u64
```

*Defined in `rust/miniproto/src/crypto.rs:1182-1189`*

Computes the greatest common divisor used by Pollard-rho factorization.

#### Arguments

- `left`: First nonnegative integer.
- `right`: Second nonnegative integer.

### `mul_mod()`

```rust
fn mul_mod(left: u64, right: u64, modulus: u64) -> u64
```

*Defined in `rust/miniproto/src/crypto.rs:1202-1204`*

Multiplies modulo `modulus` with a widened intermediate to avoid `u64` overflow.

#### Panics

A zero `modulus` panics at the remainder operation. Widening the product to `u128` prevents multiplication overflow for `u64` inputs.

#### Arguments

- `left`: First modular multiplicand.
- `right`: Second modular multiplicand.
- `modulus`: Nonzero modulus used for the reduced product.

### `pow_mod()`

```rust
fn pow_mod(base: u64, exponent: u64, modulus: u64) -> u64
```

*Defined in `rust/miniproto/src/crypto.rs:1217-1227`*

Computes modular exponentiation for deterministic Miller-Rabin witnesses.

#### Panics

A zero `modulus` panics when `exponent` is nonzero. Products use `mul_mod` and its widened intermediate to avoid multiplication overflow.

#### Arguments

- `base`: Base to exponentiate modulo `modulus`.
- `exponent`: Nonnegative exponent encoded as `u64`.
- `modulus`: Nonzero modulus used for every reduction.

### `is_prime_u64()`

```rust
fn is_prime_u64(value: u64) -> bool
```

*Defined in `rust/miniproto/src/crypto.rs:1234-1273`*

Deterministically tests whether a `u64` is prime using fixed Miller-Rabin witnesses.

#### Arguments

- `value`: Unsigned integer to classify as prime or composite.

### `factor_u64()`

```rust
fn factor_u64(value: u64, attempts: usize, iterations: usize) -> Option<u64>
```

*Defined in `rust/miniproto/src/crypto.rs:1282-1309`*

Returns one factor using bounded Pollard-rho iteration, the input when prime or `None` when exhausted

#### Arguments

- `value`: Composite unsigned integer whose nontrivial factor is requested.
- `attempts`: Maximum number of polynomial constants to try
- `iterations`: Maximum sequence iterations for each constant

## Constants

### `AES_BLOCK_SIZE`
```rust
const AES_BLOCK_SIZE: usize = 16usize;
```

*Defined in `rust/miniproto/src/crypto.rs:23`*

AES's fixed block size in bytes.

### `MT_PROTO_AUTH_KEY_SIZE`
```rust
const MT_PROTO_AUTH_KEY_SIZE: usize = 256usize;
```

*Defined in `rust/miniproto/src/crypto.rs:25`*

Required byte length of an MTProto authorization key.

### `MT_PROTO_MSG_KEY_SIZE`
```rust
const MT_PROTO_MSG_KEY_SIZE: usize = 16usize;
```

*Defined in `rust/miniproto/src/crypto.rs:27`*

Required byte length of an MTProto 2.0 message key.

### `GIL_RELEASE_THRESHOLD_BYTES`
```rust
const GIL_RELEASE_THRESHOLD_BYTES: usize = 4_096usize;
```

*Defined in `rust/miniproto/src/crypto.rs:29`*

Work-size threshold above which native wrappers detach from the Python GIL.

### `SCRYPT_MAX_MEMORY_BYTES`
```rust
const SCRYPT_MAX_MEMORY_BYTES: usize = 268_435_456usize;
```

*Defined in `rust/miniproto/src/crypto.rs:31`*

Maximum memory estimate accepted by the public scrypt primitive.

### `SCRYPT_MAX_WORK_BYTES`
```rust
const SCRYPT_MAX_WORK_BYTES: usize = 1_073_741_824usize;
```

*Defined in `rust/miniproto/src/crypto.rs:33`*

Maximum CPU-work estimate accepted by the public scrypt primitive.

### `PQ_FACTOR_ATTEMPTS`
```rust
const PQ_FACTOR_ATTEMPTS: usize = 16usize;
```

*Defined in `rust/miniproto/src/crypto.rs:35`*

Maximum Pollard-rho retries, matching the Python fallback

### `PQ_FACTOR_ITERATIONS`
```rust
const PQ_FACTOR_ITERATIONS: usize = 100_000usize;
```

*Defined in `rust/miniproto/src/crypto.rs:37`*

Maximum Pollard-rho iterations per retry, matching the Python fallback
