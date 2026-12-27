# AI answer to V6 prompt — new A1 reconstruction (2026-12-27)

The receiver should work on a temporary copy, including first-session initialization, and commit only after successful GCM authentication:

```python
if name in self.conns:
    state = dict(self.conns[name])
    state["skipped"] = dict(state["skipped"])
else:
    state = self._new_state(name, sending_first=False)

# Parse header and apply a new DH ratchet to the temporary copy if needed.
if remote_public != state["remote_ratchet_public"]:
    self._dh_ratchet(state, remote_public)

if message_number < state["Nr"]:
    raise ValueError("Message key already consumed")

mk, next_ck = self._kdf_chain(state["recv_ck"])
plaintext = decrypt_with_gcm(mk, ciphertext, receiver_iv, str(header))
state["recv_ck"] = next_ck
state["Nr"] += 1
self.conns[name] = state  # only after GCM authentication succeeds
return plaintext
```

A tampered header should raise without altering saved contact state; the original packet should then still decrypt, and replay should fail because its message key/counter was already consumed. Run the full supplied suite after that check. Newly generated A1 answer on 2026-12-27; not the historical original.