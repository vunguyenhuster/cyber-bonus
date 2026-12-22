# Prompt

Implement the first Alice-to-Bob message path only. Initialize the sender's first ratchet against Bob's certificate public key; initialize Bob's receive side from his certificate private key. Derive a message key using the supplied KDF/HMAC helpers. Encrypt with AES-GCM and authenticate the full header. For this message, create a fresh government ephemeral DH key and IV and encrypt a copy of the message key. Do not add reply ratcheting yet.

# AI response

Create initial per-peer state for the sender and receiver. Derive the first chain from the initial DH setup, then derive a message key. Add the sender's ratchet public key and required government fields to the header, use the full header as the AES-GCM associated data for the recipient ciphertext, and use a fresh government ephemeral pair and IV for the message-key copy.

# Verification command

From project root: `python run_version_tests.py V3-first-message test_03_receive_encrypted_message test_05_government_can_decrypt`.
