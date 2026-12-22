# V4 — Symmetric ratchet

## Prompt / AI response

The AI guidance was to derive a one-use message key and next chain key using separate HMAC labels; advance the send chain after encryption and the receive chain after authenticated decryption.

## Verification command

`python run_version_tests.py V4-symmetric-ratchet test_09_alice_send_bob_stream_messages_with_no_response test_03_receive_encrypted_message`

## Actual result

Both supplied tests passed; output is in `test-output.txt`.

## Evaluation / next step

The one-way repeated-send case works. Next add DH-ratchet transitions for replies and test two-way conversations.
