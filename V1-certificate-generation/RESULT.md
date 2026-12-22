# V1 — Certificate generation

## Prompt / AI response

The task was to implement only identity-key and certificate creation. AI's implementation summary: keep the private keypair on the client and return a certificate containing username and public key.

## Verification commands

- Direct field check: see `direct-check.txt` (username `alice`, public key is bytes, private key is retained).
- Supplied test attempt: see `test-output.txt`. Test 01 proceeds into `receive_certificate()`, which is deliberately unfinished at V1, and therefore fails there.

## Evaluation / next step

The combined test cannot isolate certificate generation. Next implement CA signature verification and run tests 01 and 06.
