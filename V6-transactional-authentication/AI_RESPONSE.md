# AI response — A1 reconstruction

**Generated:** 2026-12-26T23:58:12+07:00[Asia/Bangkok]
**Provenance:** Newly generated answer to the recorded prompt; not the original historical coding-session completion and not a verbatim transcript.

Copy the saved per-contact state before processing a packet. If a new DH key arrives, perform both DH-ratchet updates on the copy. Derive the receiving message key and attempt AES-GCM decryption with the complete header as AAD. If authentication fails, discard the copy so no root, chain, counter, or first-session state is consumed. If it succeeds, advance the receive chain and commit the copy. Reject counters for already-consumed messages. Test a modified header, compare state before and after failure, retry the original packet, replay it, then run the full supplied suite.
