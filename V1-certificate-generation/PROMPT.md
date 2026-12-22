# Prompt

Implement only `generate_certificate()`. Use `generate_eg()` to create the client's long-term key pair. Return a dictionary with the requested `username` and public key, and retain the private key on the client for later DH use. Leave certificate reception and messaging unfinished.

# AI response

Store the generated key pair on the client. Return only the username and public part in the certificate; keep the private part local for future Diffie-Hellman operations. Do not implement the other three methods in this step.

# Verification commands

- Direct field check: `python -c "import sys; sys.path.insert(0, 'src'); from messenger import MessengerClient; from lib import generate_ecdsa, generate_eg; ca=generate_ecdsa(); gov=generate_eg(); c=MessengerClient(ca['public'], gov['public']); cert=c.generate_certificate('alice'); assert cert['username']=='alice' and isinstance(cert['public_key'], bytes) and isinstance(c._identity['private'], bytes); print('V1 direct check PASS')"` (project root).
- Combined test attempt: `python -c "...unittest test_01_import_certificate..."` (see `test-output.txt`). It fails later at the still-unimplemented receive method, so it is not a generation-only test.
