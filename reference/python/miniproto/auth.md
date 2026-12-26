# miniproto.auth

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/

## `miniproto.auth`

Telegram authorization, data-center selection, key exchange and SRP helpers.

## Types and constants

- [`TEST_DC_OPTIONS`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/test-dc-options.md) — Public attribute `miniproto.auth.dc.TEST_DC_OPTIONS`.
- [`LoginStage`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/loginstage.md) — Public type alias `miniproto.auth.login.LoginStage`.

## Functions

- [`dc_options_from_env()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/dc-options-from-env.md) — Read local test-DC overrides from environment-style mappings.
- [`dc_options_from_raw()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/dc-options-from-raw.md) — Convert raw Telegram DC options to immutable session-model options.
- [`select_dc_option()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/dc/select-dc-option.md) — Choose the best endpoint for a data center.
- [`build_bind_temp_auth_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/build-bind-temp-auth-key.md) — Build Telegram's binding request for a specific outgoing temporary-key message.
- [`compute_auth_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/compute-auth-key.md) — Compute the 256-byte MTProto key from validated DH peer and private values.
- [`compute_new_nonce_hash()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/compute-new-nonce-hash.md) — Compute Telegram's keyed new-nonce confirmation hash number 1, 2 or 3.
- [`decrypt_server_dh_answer()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/decrypt-server-dh-answer.md) — Decrypt, integrity-check and decode Telegram's encrypted DH inner payload.
- [`derive_tmp_aes_key_iv()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/derive-tmp-aes-key-iv.md) — Derive the temporary AES-256-IGE key and IV defined by MTProto key exchange.
- [`encode_client_dh_inner_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/encode-client-dh-inner-data.md) — Serialize `client_DH_inner_data` before temporary AES-IGE encryption.
- [`encode_pq_inner_data_dc()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/encode-pq-inner-data-dc.md) — Serialize `p_q_inner_data_dc` or `p_q_inner_data_temp_dc` before applying Telegram RSA padding.
- [`factorize_pq()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/factorize-pq.md) — Factor Telegram's small composite `pq` and return its factors in ascending order.
- [`public_rsa_fingerprint()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/public-rsa-fingerprint.md) — Calculate Telegram's signed little-endian 64-bit RSA fingerprint.
- [`rsa_pad()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsa-pad.md) — Apply Telegram's randomized RSA_PAD encryption to a small inner payload.
- [`select_rsa_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/select-rsa-key.md) — Select the first server-offered fingerprint present in trusted `keys`.
- [`server_salt()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/server-salt.md) — Derive the MTProto server salt by XORing the first nonce bytes.
- [`compute_check_password()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/password/compute-check-password.md) — Build the request payload required to verify an account password.
- [`compute_password_settings()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/password/compute-password-settings.md) — Prepare new 2FA settings for `account.updatePasswordSettings` or `auth.recoverPassword`.

## Classes

- [`AuthKeyExchange`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchange.md) — Perform Telegram's RSA- and DH-protected MTProto authorization handshake.
- [`AuthKeyExchangeResult`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult.md) — Authenticated MTProto key material and metadata produced by an exchange.
- [`AuthKeyTransport`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeytransport.md) — Transport capability required for Telegram's unencrypted handshake.
- [`ClientDHInnerData`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/clientdhinnerdata.md) — Client DH public value encrypted into `set_client_DH_params`.
- [`DHGenFail`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenfail.md) — `dh_gen_fail` response containing the third new-nonce hash.
- [`DHGenOk`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenok.md) — `dh_gen_ok` response containing the first new-nonce hash.
- [`DHGenRetry`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/dhgenretry.md) — `dh_gen_retry` response containing the second new-nonce hash.
- [`PQInnerDataDC`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/pqinnerdatadc.md) — Permanent or temporary key request encrypted into `req_DH_params`.
- [`RSAKey`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md) — Telegram RSA public key used to encrypt the `req_DH_params` payload.
- [`ReqDHParams`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqdhparams.md) — Serialized `req_DH_params` request containing RSA-encrypted inner data.
- [`ReqPQMulti`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/reqpqmulti.md) — Serialized `req_pq_multi` request carrying a client nonce.
- [`ResPQ`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/respq.md) — Decoded `resPQ` response received at the start of key exchange.
- [`ServerDHInnerData`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhinnerdata.md) — Decoded plaintext DH parameters, validated separately by the key exchange.
- [`ServerDHParamsFail`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsfail.md) — Decoded `server_DH_params_fail` response reporting a rejected request.
- [`ServerDHParamsOk`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsok.md) — Successful `server_DH_params_ok` wrapper for encrypted DH parameters.
- [`SetClientDHParams`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/setclientdhparams.md) — Serialized `set_client_DH_params` request carrying AES-IGE ciphertext.
- [`PhoneLogin`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin.md) — An interactive authorization started by `Client.begin_phone_login`.
- [`AuthService`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice.md) — Run sign-in and data-center authorization flows for one client session.
