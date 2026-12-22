# Prompt

When a received header contains a new peer ratchet public key, derive the receiving chain using the current local ratchet private key, then generate a new local ratchet pair and derive a sending chain. Track current and previous chain lengths in header fields `n` and `pn`. Focus on in-order two-way conversations. Run the conversation and infrequent-response tests.

# AI response

On a new peer ratchet key, first derive a receiving chain with the existing local private ratchet key. Then generate a fresh local DH pair and derive the sending chain from its DH shared secret. Reset the message counters for the new chain and include the current and previous chain lengths in the header.

# Verification command

From project root: `python run_version_tests.py V5-dh-ratchet test_04_conversation test_10_alice_send_bob_stream_messages_with_infrequent_response`.
