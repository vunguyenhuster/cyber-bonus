# AI answer to V3 prompt — new A1 reconstruction (2026-12-27)

I would implement these first-message operations in `send_message()` after locating the peer certificate:

```python
root0 = compute_dh(self._identity["private"], peer_public)
ratchet = generate_eg()
rk, send_ck = hkdf(
    root0,
    compute_dh(ratchet["private"], peer_public),
    "DoubleRatchet",
)
mk = hmac_to_aes_key(send_ck, "message key")
receiver_iv = gen_random_salt()

gov_pair = generate_eg()
gov_secret = compute_dh(gov_pair["private"], self.gov_public_key)
gov_key = hmac_to_aes_key(gov_secret, gov_encryption_data_str)
iv_gov = gen_random_salt()
c_gov = encrypt_with_gcm(gov_key, mk, iv_gov)

header = {
    "ratchet_pub": ratchet["public"],
    "receiver_iv": receiver_iv,
    "v_gov": gov_pair["public"],
    "c_gov": c_gov,
    "iv_gov": iv_gov,
    "n": 0,
    "pn": 0,
}
ciphertext = encrypt_with_gcm(mk, plaintext, receiver_iv, str(header))
```

On Bob's first receive, use Bob's certificate pair as the initial local ratchet keypair, combine it with Alice's header public key to derive the matching receive chain, then authenticate/decrypt using the same header serialization. This step is only Alice's first send and Bob's first receive; it does not implement the reply DH ratchet. Newly generated A1 answer on 2026-12-27; not the historical original.