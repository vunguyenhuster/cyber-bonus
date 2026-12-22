# A1 prompt (recorded task prompt)

Implement the first Alice-to-Bob message path only. Initialize the sender's first ratchet against Bob's certificate public key; initialize Bob's receive side from his certificate private key. Derive a message key using the supplied KDF/HMAC helpers. Encrypt with AES-GCM and authenticate the full header. For this message, create a fresh government ephemeral DH key and IV and encrypt a copy of the message key. Do not add reply ratcheting yet.

The newly generated AI response for this prompt is in `AI_RESPONSE.md`. It is labelled as a new A1 reconstruction, not the historical completion.