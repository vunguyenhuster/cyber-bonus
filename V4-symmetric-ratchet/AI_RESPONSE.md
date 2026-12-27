# AI answer to V4 prompt — new A1 reconstruction (2026-12-27)

```python
def derive_message_and_next_chain(chain_key: bytes):
    mk = hmac_to_aes_key(chain_key, "message key")
    next_ck = hmac_to_hmac_key(chain_key, "chain key")
    return mk, next_ck
```

The send path derives `mk`/`next_ck`, encrypts the outgoing plaintext under `mk` with header AAD, and saves `next_ck` into the sender chain once encryption succeeds. The receive path derives the same values, calls `decrypt_with_gcm()` with the complete header as AAD, and saves `next_ck` into the receive chain only after authentication/decryption succeeds. This version leaves DH key generation/ratcheting unchanged; the requested repeated-send test checks that the two parties advance matching chains. Newly generated A1 answer on 2026-12-27, not the historical original.