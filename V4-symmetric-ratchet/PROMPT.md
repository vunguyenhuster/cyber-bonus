# Prompt

Add the symmetric chain-key update to the current sender/receiver path. For every send, derive one message key and the next chain key with the provided HMAC helpers. Advance the sender chain after encryption and the receiver chain only after successful decryption. Do not implement a new DH ratchet in this step. Run the repeated-send test.

# AI response

Use different HMAC labels to derive a one-time AES message key and the next HMAC chain key. On send, encrypt first and then save the next sending chain key. On receive, authenticate/decrypt first and only then save the next receiving chain key. This step does not create new DH ratchet keys.

# Verification command

From project root: `python run_version_tests.py V4-symmetric-ratchet test_09_alice_send_bob_stream_messages_with_no_response test_03_receive_encrypted_message`.
