# AI response (newly generated for A1 on 2026-12-22; not a historical transcript)

I would validate the certificate's username and public-key types, then call `verify_with_ecdsa()` using the trusted CA key and `str(certificate)`, matching the format used by the supplied test. If verification returns false or raises an error, I would reject the certificate. I would store a copy only after successful verification. Then I would run the valid-import and invalid-signature tests. Messaging remains outside this step.
