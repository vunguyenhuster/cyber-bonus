# AI answer to V5 prompt — new A1 reconstruction (2026-12-27)

```python
def dh_ratchet(self, state, remote_public):
    state["PN"] = state["Ns"]
    state["Ns"] = 0
    state["Nr"] = 0
    state["remote_ratchet_public"] = remote_public

    recv_dh = compute_dh(state["ratchet_private"], remote_public)
    state["rk"], state["recv_ck"] = hkdf(state["rk"], recv_dh, "DoubleRatchet")

    local = generate_eg()
    send_dh = compute_dh(local["private"], remote_public)
    state["rk"], state["send_ck"] = hkdf(state["rk"], send_dh, "DoubleRatchet")
    state["ratchet_private"] = local["private"]
    state["ratchet_public"] = local["public"]
```

For each outgoing message put the current `Ns` in header `n` and `PN` in `pn`, then increment `Ns` after send. Required delivery stays in order; this does not add skipped-key recovery. Newly generated A1 answer on 2026-12-27; not the historical original.