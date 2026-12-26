//! Native encoding and decoding of encrypted MTProto 2.0 message envelopes.
//!
//! These exports use the Python fallback's argument and result layout. PyO3 conversion errors propagate unchanged, and protocol validation returns `ValueError`. Large workloads detach from Python, releasing the GIL on GIL-enabled builds.

use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::types::{PyBytes, PyModule};
use pyo3::wrap_pyfunction;
use subtle::ConstantTimeEq;

use crate::crypto::{
    AES_BLOCK_SIZE, aes_256_ige_encrypt_in_place, build_bytes, mtproto_auth_key_id_raw,
    mtproto_decrypt_payload_into, mtproto_derive_aes_key_iv_raw, mtproto_message_key_large_raw,
    validate_auth_key,
};
use crate::tl::read_fixed;

/// Bytes preceding ciphertext in an encrypted MTProto packet: auth-key id plus message key.
const ENCRYPTED_PACKET_HEADER_LEN: usize = 24;
/// Bytes in an unencrypted inner envelope before its application body.
const ENVELOPE_HEADER_LEN: usize = 32;
/// Smallest MTProto 2.0 random-padding length, in bytes.
const MIN_PADDING_LEN: usize = 12;
/// Largest accepted MTProto 2.0 random-padding length, in bytes.
const MAX_PADDING_LEN: usize = 1024;

/// Authenticated envelope fields and the body boundary in the decrypted buffer
#[derive(Debug, PartialEq, Eq)]
pub(crate) struct DecodedEncryptedMessage {
    /// Eight-byte identifier derived from the packet's authentication key.
    pub auth_key_id: [u8; 8],
    /// Server salt carried by the envelope.
    pub server_salt: u64,
    /// Session identifier carried by the envelope.
    pub session_id: u64,
    /// MTProto message identifier carried by the envelope.
    pub msg_id: i64,
    /// MTProto sequence number carried by the envelope.
    pub seq_no: i32,
    /// End of the body and start of the validated padding
    pub padding_offset: usize,
}

/// Borrowed inputs used to build one encrypted MTProto envelope without Python interaction.
pub(crate) struct EnvelopeEncodeInput<'a> {
    /// The 256-byte MTProto authentication key.
    pub auth_key: &'a [u8],
    /// Salt to serialize in the envelope.
    pub server_salt: u64,
    /// Session identifier to serialize in the envelope.
    pub session_id: u64,
    /// Message identifier to serialize in the envelope.
    pub msg_id: i64,
    /// Sequence number to serialize in the envelope.
    pub seq_no: i32,
    /// Four-byte-aligned application body to serialize.
    pub body: &'a [u8],
    /// Whether the packet direction is client-to-server for MTProto key derivation.
    pub client_to_server: bool,
    /// Optional caller-selected padding; `None` requests securely random valid padding.
    pub padding: Option<&'a [u8]>,
}

/// Python envelope fields followed by separate body and padding bytes or a plaintext buffer and padding offset
type PyDecodedEnvelope<'py, T> = ([u8; 8], u64, u64, i64, i32, Bound<'py, PyBytes>, T);

/// Adds the Python-visible MTProto envelope functions to `miniproto._native`.
///
/// Returns a Python exception when PyO3 cannot register a callable.
///
/// # Arguments
///
/// - `m`: The Python extension module to receive the envelope callables.
pub fn register(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(mtproto_encode_message, m)?)?;
    m.add_function(wrap_pyfunction!(mtproto_decode_message, m)?)?;
    m.add_function(wrap_pyfunction!(mtproto_decode_message_view, m)?)?;
    m.add_function(wrap_pyfunction!(mtproto_encode_message_with_ack, m)?)?;
    Ok(())
}

/// Encodes one encrypted MTProto envelope as Python `mtproto_encode_message`.
///
/// Serializes the salt, session ID, message ID, sequence number, body length, body and padding, then encrypts them with `auth_key`. Returns the auth-key ID, message key and ciphertext in wire order. `client_to_server` selects the key schedule, and explicit `padding` replaces generated randomness. Invalid key, body or padding values raise `ValueError`, while integer conversion errors propagate from PyO3. Large workloads detach from Python.
///
/// # Arguments
///
/// - `py`: Attached Python thread allocating the packet and detaching large encryption work.
/// - `auth_key`: The 256-byte authorization key used to encrypt, but not serialize, the envelope.
/// - `server_salt`: The salt serialized at the start of the inner envelope.
/// - `session_id`: The session identifier serialized in the inner envelope.
/// - `msg_id`: The MTProto message identifier serialized in the inner envelope.
/// - `seq_no`: The MTProto sequence number serialized in the inner envelope.
/// - `body`: Four-byte-aligned application bytes serialized before the padding.
/// - `client_to_server`: Selects the directional MTProto key schedule.
/// - `padding`: Optional explicit padding; `None` requests operating-system random padding.
#[pyfunction(signature = (
    auth_key,
    server_salt,
    session_id,
    msg_id,
    seq_no,
    body,
    client_to_server = true,
    padding = None
))]
#[allow(clippy::too_many_arguments)]
fn mtproto_encode_message<'py>(
    py: Python<'py>,
    auth_key: std::borrow::Cow<'_, [u8]>,
    server_salt: u64,
    session_id: u64,
    msg_id: i64,
    seq_no: i32,
    body: std::borrow::Cow<'_, [u8]>,
    client_to_server: bool,
    padding: Option<std::borrow::Cow<'_, [u8]>>,
) -> PyResult<Bound<'py, PyBytes>> {
    Ok(mtproto_encode_message_with_ack(
        py,
        auth_key,
        server_salt,
        session_id,
        msg_id,
        seq_no,
        body,
        client_to_server,
        padding,
    )?
    .0)
}

/// Encodes one envelope and returns the receipt token derived with its message key.
///
/// # Arguments
///
/// - `py`: Attached Python thread allocating the packet and detaching large encryption work.
/// - `auth_key`: 256-byte authorization key for the envelope.
/// - `server_salt`: Unsigned 64-bit server salt.
/// - `session_id`: Unsigned 64-bit session identifier.
/// - `msg_id`: Signed MTProto message identifier.
/// - `seq_no`: Message sequence number.
/// - `body`: Four-byte-aligned TL body.
/// - `client_to_server`: Selects the directional MTProto key schedule.
/// - `padding`: Explicit MTProto padding, or None to generate it.
#[pyfunction(signature = (
    auth_key,
    server_salt,
    session_id,
    msg_id,
    seq_no,
    body,
    client_to_server = true,
    padding = None
))]
#[allow(clippy::too_many_arguments)]
fn mtproto_encode_message_with_ack<'py>(
    py: Python<'py>,
    auth_key: std::borrow::Cow<'_, [u8]>,
    server_salt: u64,
    session_id: u64,
    msg_id: i64,
    seq_no: i32,
    body: std::borrow::Cow<'_, [u8]>,
    client_to_server: bool,
    padding: Option<std::borrow::Cow<'_, [u8]>>,
) -> PyResult<(Bound<'py, PyBytes>, u32)> {
    let work_bytes = auth_key.len() + body.len() + padding.as_ref().map_or(0, |p| p.len());
    let input = EnvelopeEncodeInput {
        auth_key: &auth_key,
        server_salt,
        session_id,
        msg_id,
        seq_no,
        body: &body,
        client_to_server,
        padding: padding.as_deref(),
    };
    build_bytes(py, packet_size(&input)?, work_bytes, |packet| {
        encode_with_ack(input, packet)
    })
}

/// Decodes Python `mtproto_decode_message` packet bytes into its seven-element envelope tuple.
///
/// `client_to_server` selects the direction used to verify and decrypt `packet`.  Returns
/// `(auth_key_id, server_salt, session_id, msg_id, seq_no, body, padding)` or `ValueError` if
/// the wire packet, keys, body length, message key or padding is invalid.  Large workloads run
/// with the GIL released.
///
/// # Arguments
///
/// - `py`: Attached Python thread allocating the result and detaching large decryption work.
/// - `auth_key`: The 256-byte authorization key used to verify and decrypt `packet`.
/// - `packet`: Full encrypted MTProto packet including auth-key id and message key.
/// - `client_to_server`: Selects the directional MTProto key schedule used for verification.
#[pyfunction(signature = (auth_key, packet, client_to_server = false))]
fn mtproto_decode_message<'py>(
    py: Python<'py>,
    auth_key: std::borrow::Cow<'_, [u8]>,
    packet: std::borrow::Cow<'_, [u8]>,
    client_to_server: bool,
) -> PyResult<PyDecodedEnvelope<'py, Bound<'py, PyBytes>>> {
    let (auth_key_id, salt, session, msg_id, seq_no, plaintext, padding_offset) =
        mtproto_decode_message_view(py, auth_key, packet, client_to_server)?;
    let (inner, padding) = plaintext.as_bytes().split_at(padding_offset);
    Ok((
        auth_key_id,
        salt,
        session,
        msg_id,
        seq_no,
        PyBytes::new(py, &inner[ENVELOPE_HEADER_LEN..]),
        PyBytes::new(py, padding),
    ))
}

/// Authenticate and parse one packet without copying its body out of the plaintext buffer
///
/// Returns the five envelope fields, the complete immutable inner envelope and the validated padding offset. The body starts at byte 32.
///
/// # Arguments
///
/// - `py`: Attached Python thread allocating the private decryption buffer.
/// - `auth_key`: The 256-byte authorization key expected by the packet.
/// - `packet`: Complete encrypted MTProto packet.
/// - `client_to_server`: Selects the directional key schedule.
#[pyfunction(signature = (auth_key, packet, client_to_server = false))]
fn mtproto_decode_message_view<'py>(
    py: Python<'py>,
    auth_key: std::borrow::Cow<'_, [u8]>,
    packet: std::borrow::Cow<'_, [u8]>,
    client_to_server: bool,
) -> PyResult<PyDecodedEnvelope<'py, usize>> {
    validate_packet(&auth_key, &packet)?;
    let work_bytes = auth_key.len() + packet.len();
    let (plaintext, decoded) = build_bytes(
        py,
        packet.len() - ENCRYPTED_PACKET_HEADER_LEN,
        work_bytes,
        |output| mtproto_decode_message_raw(&auth_key, &packet, client_to_server, output),
    )?;
    Ok((
        decoded.auth_key_id,
        decoded.server_salt,
        decoded.session_id,
        decoded.msg_id,
        decoded.seq_no,
        plaintext,
        decoded.padding_offset,
    ))
}

/// Builds and encrypts an MTProto envelope from already borrowed Rust inputs.
///
/// Returns the complete encrypted packet or a Python `ValueError` for invalid protocol inputs or
/// unavailable operating-system randomness.  Callers must provide a body that is four-byte
/// aligned; this function does not interact with the GIL.
///
/// # Arguments
///
/// - `input`: Borrowed authorization key and envelope fields to serialize and encrypt.
#[cfg(test)]
pub(crate) fn mtproto_encode_message_raw(input: EnvelopeEncodeInput<'_>) -> PyResult<Vec<u8>> {
    let mut packet = vec![0; packet_size(&input)?];
    encode_with_ack(input, &mut packet)?;
    Ok(packet)
}

/// Validate fields before allocating the exact output size
///
/// # Arguments
///
/// - `input`: Borrowed envelope fields and key material for this packet.
fn packet_size(input: &EnvelopeEncodeInput<'_>) -> PyResult<usize> {
    validate_auth_key(input.auth_key)?;
    validate_seq_no(input.seq_no)?;
    if !input.body.len().is_multiple_of(4) {
        return Err(PyValueError::new_err(
            "MTProto message body length must be divisible by 4",
        ));
    }
    i32::try_from(input.body.len())
        .map_err(|_| PyValueError::new_err("MTProto message body is too large"))?;
    let inner_len = ENVELOPE_HEADER_LEN + input.body.len();
    let padding_size = match input.padding {
        Some(value) => {
            validate_padding(inner_len, value)?;
            value.len()
        }
        None => padding_len(inner_len),
    };
    Ok(ENCRYPTED_PACKET_HEADER_LEN + inner_len + padding_size)
}

/// Build and encrypt the envelope directly in the final packet buffer
///
/// # Arguments
///
/// - `input`: Envelope fields validated by `packet_size`.
/// - `packet`: Private destination of the validated packet size.
fn encode_with_ack(input: EnvelopeEncodeInput<'_>, packet: &mut [u8]) -> PyResult<u32> {
    let (header, plaintext) = packet.split_at_mut(ENCRYPTED_PACKET_HEADER_LEN);
    header[..8].copy_from_slice(&mtproto_auth_key_id_raw(input.auth_key)?);
    plaintext[..8].copy_from_slice(&input.server_salt.to_le_bytes());
    plaintext[8..16].copy_from_slice(&input.session_id.to_le_bytes());
    plaintext[16..24].copy_from_slice(&input.msg_id.to_le_bytes());
    plaintext[24..28].copy_from_slice(&input.seq_no.to_le_bytes());
    plaintext[28..32].copy_from_slice(&(input.body.len() as i32).to_le_bytes());
    let (body, padding) = plaintext[ENVELOPE_HEADER_LEN..].split_at_mut(input.body.len());
    body.copy_from_slice(input.body);
    match input.padding {
        Some(value) => padding.copy_from_slice(value),
        None => getrandom::fill(padding)
            .map_err(|error| PyValueError::new_err(format!("OS random failed: {error}")))?,
    }
    let digest = mtproto_message_key_large_raw(input.auth_key, plaintext, input.client_to_server);
    let msg_key = &digest[8..24];
    header[8..].copy_from_slice(msg_key);
    let (key, iv) = mtproto_derive_aes_key_iv_raw(input.auth_key, msg_key, input.client_to_server);
    aes_256_ige_encrypt_in_place(plaintext, &key, &iv)?;
    let token = u32::from_le_bytes([digest[0], digest[1], digest[2], digest[3]]) | 0x8000_0000;
    Ok(token)
}

/// Validate fixed packet dimensions before allocating the plaintext buffer
///
/// # Arguments
///
/// - `auth_key`: Expected authorization key.
/// - `packet`: Complete incoming encrypted packet.
fn validate_packet(auth_key: &[u8], packet: &[u8]) -> PyResult<()> {
    validate_auth_key(auth_key)?;
    if packet.len() < ENCRYPTED_PACKET_HEADER_LEN + AES_BLOCK_SIZE
        || !(packet.len() - ENCRYPTED_PACKET_HEADER_LEN).is_multiple_of(AES_BLOCK_SIZE)
    {
        return Err(PyValueError::new_err("MTProto msg_key verification failed"));
    }
    Ok(())
}

/// Verifies, decrypts and parses an encrypted MTProto packet for Rust callers.
///
/// Returns envelope fields and the padding offset after checking the key identifiers, message key, body length and padding bounds. Failures return `ValueError`. Callers validate session IDs, message IDs and sequence semantics separately.
///
/// # Arguments
///
/// - `auth_key`: Valid 256-byte authorization key expected by the packet.
/// - `packet`: Complete encrypted MTProto packet with dimensions checked by `validate_packet`.
/// - `client_to_server`: Selects the directional MTProto key schedule.
/// - `plaintext`: Private destination matching the ciphertext length.
fn mtproto_decode_message_raw(
    auth_key: &[u8],
    packet: &[u8],
    client_to_server: bool,
    plaintext: &mut [u8],
) -> PyResult<DecodedEncryptedMessage> {
    let auth_key_id = read_fixed::<8>(packet, 0)?;
    let key_id_matches = auth_key_id.ct_eq(&mtproto_auth_key_id_raw(auth_key)?);
    let msg_key = &packet[8..24];
    let ciphertext = &packet[24..];
    mtproto_decrypt_payload_into(auth_key, msg_key, ciphertext, client_to_server, plaintext)?;
    // Authenticate every decryptable packet before reporting either integrity failure
    if !bool::from(key_id_matches) {
        return Err(PyValueError::new_err("MTProto msg_key verification failed"));
    }
    if plaintext.len() < ENVELOPE_HEADER_LEN {
        return Err(PyValueError::new_err(
            "encrypted MTProto plaintext is too short",
        ));
    }
    let server_salt = u64::from_le_bytes(read_fixed::<8>(plaintext, 0)?);
    let session_id = u64::from_le_bytes(read_fixed::<8>(plaintext, 8)?);
    let msg_id = i64::from_le_bytes(read_fixed::<8>(plaintext, 16)?);
    let seq_no = i32::from_le_bytes(read_fixed::<4>(plaintext, 24)?);
    validate_seq_no(seq_no)?;
    let body_len = i32::from_le_bytes(read_fixed::<4>(plaintext, 28)?);
    if body_len < 0 {
        return Err(PyValueError::new_err(
            "encrypted MTProto body length is invalid",
        ));
    }
    let body_len = body_len as usize;
    if !body_len.is_multiple_of(4) {
        return Err(PyValueError::new_err(
            "encrypted MTProto body length must be divisible by 4",
        ));
    }
    let body_offset = ENVELOPE_HEADER_LEN;
    let padding_offset = body_offset + body_len;
    if padding_offset > plaintext.len() {
        return Err(PyValueError::new_err(
            "encrypted MTProto body length is invalid",
        ));
    }
    validate_padding(padding_offset, &plaintext[padding_offset..])?;
    Ok(DecodedEncryptedMessage {
        auth_key_id,
        server_salt,
        session_id,
        msg_id,
        seq_no,
        padding_offset,
    })
}

/// Reject negative message counters after authentication or before encryption
///
/// # Arguments
///
/// - `seq_no`: The signed TL integer holding twice the content count plus the content flag
fn validate_seq_no(seq_no: i32) -> PyResult<()> {
    if seq_no < 0 {
        return Err(PyValueError::new_err(
            "MTProto sequence number cannot be negative",
        ));
    }
    Ok(())
}

/// Computes the minimum valid padding length for an inner plaintext length.
///
/// # Arguments
///
/// - `plaintext_len`: Inner-envelope byte length before padding; callers must ensure
///   `plaintext_len + MIN_PADDING_LEN` cannot overflow `usize`, because this arithmetic helper
///   deliberately has no fallible return path.
fn padding_len(plaintext_len: usize) -> usize {
    MIN_PADDING_LEN
        + (AES_BLOCK_SIZE - ((plaintext_len + MIN_PADDING_LEN) % AES_BLOCK_SIZE)) % AES_BLOCK_SIZE
}

/// Validates MTProto 2.0 padding bounds and the resulting AES block alignment.
///
/// Returns `ValueError` instead of panicking when the padding length is invalid. Callers must
/// ensure `plaintext_len + padding.len()` is representable; that sum is evaluated directly before
/// the modulus check.
///
/// # Arguments
///
/// - `plaintext_len`: Inner-envelope byte length before padding.
/// - `padding`: Candidate trailing random padding to validate.
fn validate_padding(plaintext_len: usize, padding: &[u8]) -> PyResult<()> {
    if !(MIN_PADDING_LEN..=MAX_PADDING_LEN).contains(&padding.len()) {
        return Err(PyValueError::new_err(
            "MTProto 2.0 padding must be between 12 and 1024 bytes",
        ));
    }
    if !(plaintext_len + padding.len()).is_multiple_of(AES_BLOCK_SIZE) {
        return Err(PyValueError::new_err(
            "MTProto padded payload length must be a multiple of 16 bytes",
        ));
    }
    Ok(())
}

/// Unit tests for encrypted MTProto envelope encoding and validation.
#[cfg(test)]
mod tests {
    use super::*;
    use crate::crypto::mtproto_auth_key_id_raw;

    /// Stable server-salt fixture for deterministic envelope tests.
    const SERVER_SALT: u64 = 0x0102_0304_0506_0708;
    /// Stable session-id fixture for deterministic envelope tests.
    const SESSION_ID: u64 = 0x1112_1314_1516_1718;
    /// Stable message-id fixture for deterministic envelope tests.
    const MSG_ID: i64 = 0x2122_2324_2526_2728;
    /// Stable sequence-number fixture for deterministic envelope tests.
    const SEQ_NO: i32 = 3;

    #[test]
    /// Ensures an explicitly padded envelope survives native encrypt/decrypt round-tripping.
    fn envelope_roundtrips_with_explicit_padding() {
        let auth_key = auth_key();
        let body = b"body".to_vec();
        let padding = vec![0; 12];
        let packet = mtproto_encode_message_raw(EnvelopeEncodeInput {
            auth_key: &auth_key,
            server_salt: SERVER_SALT,
            session_id: SESSION_ID,
            msg_id: MSG_ID,
            seq_no: SEQ_NO,
            body: &body,
            client_to_server: true,
            padding: Some(&padding),
        })
        .unwrap();
        assert_eq!(
            &packet[..8],
            mtproto_auth_key_id_raw(&auth_key).unwrap().as_slice()
        );
        let mut plaintext = vec![0; packet.len() - ENCRYPTED_PACKET_HEADER_LEN];
        let decoded = mtproto_decode_message_raw(&auth_key, &packet, true, &mut plaintext).unwrap();
        assert_eq!(
            &plaintext[ENVELOPE_HEADER_LEN..decoded.padding_offset],
            body
        );
        assert_eq!(&plaintext[decoded.padding_offset..], padding);
        assert_eq!(
            decoded,
            DecodedEncryptedMessage {
                auth_key_id: mtproto_auth_key_id_raw(&auth_key).unwrap(),
                server_salt: SERVER_SALT,
                session_id: SESSION_ID,
                msg_id: MSG_ID,
                seq_no: SEQ_NO,
                padding_offset: ENVELOPE_HEADER_LEN + body.len(),
            }
        );
    }

    #[test]
    /// Ensures generated random padding meets MTProto bounds and AES alignment.
    fn envelope_generates_valid_random_padding() {
        let auth_key = auth_key();
        let body = vec![0xab; 128];
        let packet = mtproto_encode_message_raw(EnvelopeEncodeInput {
            auth_key: &auth_key,
            server_salt: SERVER_SALT,
            session_id: SESSION_ID,
            msg_id: MSG_ID,
            seq_no: SEQ_NO,
            body: &body,
            client_to_server: true,
            padding: None,
        })
        .unwrap();
        let mut plaintext = vec![0; packet.len() - ENCRYPTED_PACKET_HEADER_LEN];
        let decoded = mtproto_decode_message_raw(&auth_key, &packet, true, &mut plaintext).unwrap();
        assert_eq!(
            &plaintext[ENVELOPE_HEADER_LEN..decoded.padding_offset],
            body
        );
        assert!((12..=1024).contains(&(plaintext.len() - decoded.padding_offset)));
        assert_eq!(plaintext.len() % AES_BLOCK_SIZE, 0);
    }

    #[test]
    /// Ensures caller-provided padding is rejected before encryption when invalid.
    fn explicit_padding_is_validated() {
        Python::initialize();
        let auth_key = auth_key();
        let error = mtproto_encode_message_raw(EnvelopeEncodeInput {
            auth_key: &auth_key,
            server_salt: SERVER_SALT,
            session_id: SESSION_ID,
            msg_id: MSG_ID,
            seq_no: SEQ_NO,
            body: b"body",
            client_to_server: true,
            padding: Some(&[0; 11]),
        })
        .unwrap_err();
        assert!(error.to_string().contains("padding"));
    }

    #[test]
    /// Rejects message bodies that the decoder cannot accept because they are not TL-word aligned.
    fn envelope_rejects_unaligned_body_before_encryption() {
        Python::initialize();
        let auth_key = auth_key();
        let error = mtproto_encode_message_raw(EnvelopeEncodeInput {
            auth_key: &auth_key,
            server_salt: SERVER_SALT,
            session_id: SESSION_ID,
            msg_id: MSG_ID,
            seq_no: SEQ_NO,
            body: b"abc",
            client_to_server: true,
            padding: None,
        })
        .unwrap_err();
        assert!(error.to_string().contains("divisible by 4"));
    }

    #[test]
    /// Exercises padding-length boundary and alignment failures.
    fn padding_predicate_rejects_boundary_and_isolated_invalid_lengths() {
        Python::initialize();
        for padding_len in [8, 11, 1025, 1028] {
            let error = validate_padding(ENVELOPE_HEADER_LEN, &vec![0; padding_len]).unwrap_err();
            assert!(error.to_string().contains("padding"));
        }
    }

    /// Returns a deterministic 256-byte authentication-key fixture.
    fn auth_key() -> Vec<u8> {
        (0..=255).collect()
    }
}
