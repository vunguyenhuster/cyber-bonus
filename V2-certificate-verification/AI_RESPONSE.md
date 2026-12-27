# AI answer to V2 prompt — newly generated on 2026-12-27T09:41:06+07:00[Asia/Bangkok]

Below is an implementation for the requested method only. It uses the starter helper `verify_with_ecdsa()` and the same `str(certificate)` representation that the lab tests sign.

```python
def receive_certificate(self, certificate: dict, signature: bytes) -> None:
    if (
        not isinstance(certificate, dict)
        or not isinstance(certificate.get("username"), str)
        or not certificate.get("username")
        or not isinstance(certificate.get("public_key"), bytes)
        or not isinstance(signature, bytes)
    ):
        raise ValueError("Tampering detected!")

    valid = verify_with_ecdsa(
        self.ca_public_key, str(certificate), signature
    )
    if not valid:
        raise ValueError("Tampering detected!")

    self.certs[certificate["username"]] = dict(certificate)
```

Only a well-formed certificate with a valid CA signature is stored. Messaging remains unimplemented in this version. This is a new A1 answer, not a claim to reproduce the historical completion.