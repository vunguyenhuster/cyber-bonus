# AI response — A1 reconstruction

**Generated:** 2026-12-26T23:58:12+07:00[Asia/Bangkok]
**Provenance:** Newly generated answer to the recorded prompt; not the original historical coding-session completion and not a verbatim transcript.

When the remote ratchet public key changes, save the previous sending-chain length into `PN`, reset the new chain counters, and derive the receive chain using the current local ratchet private key and the new remote public key. Then generate a fresh local ratchet keypair and derive the sending chain from a second DH result. Put current message number `n` and previous-chain count `pn` in the header. Keep required delivery in order; test the normal two-way conversation and infrequent-reply path.
