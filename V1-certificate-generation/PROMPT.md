# Prompt

Implement only `generate_certificate()`. Use `generate_eg()` to create the client's long-term key pair. Return a dictionary with the requested `username` and public key, and retain the private key on the client for later DH use. Leave certificate reception and messaging unfinished.

# AI response (implementation summary)

Store the generated key pair on the client and return a certificate with username/public key; do not implement receive or messaging yet.

# Experiment commands (PowerShell, project root)

Direct field check:
`python -c "import sys; sys.path.insert(0,'V1-certificate-generation'); sys.path.insert(1,'starter_support'); from messenger import MessengerClient; from lib import generate_ecdsa,generate_eg; ca=generate_ecdsa(); gov=generate_eg(); c=MessengerClient(ca['public'],gov['public']); cert=c.generate_certificate('alice'); assert cert['username']=='alice' and isinstance(cert['public_key'],bytes) and isinstance(c._identity['private'],bytes); print('V1 direct certificate fields: PASS')"`

Combined supplied test attempt:
`python run_version_tests.py V1-certificate-generation test_01_import_certificate` (expected to fail later at unimplemented `receive_certificate()`; see `test-output.txt`).
