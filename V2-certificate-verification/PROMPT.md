# A1 prompt (recorded task prompt)

Implement only `receive_certificate()`. Validate that the certificate contains a non-empty username and byte public key. Verify the CA signature using `verify_with_ecdsa()` over `str(certificate)`. Store the certificate only when verification succeeds; otherwise raise an exception. Leave messaging unfinished.

The newly generated AI response for this prompt is in `AI_RESPONSE.md`. It is labelled as a new A1 reconstruction, not the historical completion.