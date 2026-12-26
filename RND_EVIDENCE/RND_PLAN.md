# Evidence-first plan — Double Ratchet Lab

## A. What the handout requires

### Required code

Implement only `messenger.py` for the core lab. The four required methods are:
1. `generate_certificate(username)` — create a long-term DH identity and return username/public key.
2. `receive_certificate(certificate, signature)` — verify the trusted CA signature, store only valid certificates, reject invalid ones.
3. `send_message(name, message)` — initialize a session if needed, update the Double Ratchet, encrypt, and include a government copy of the message key.
4. `receive_message(name, message)` — update the receive ratchet, verify/decrypt, and reject altered messages.

The message header must include the sender ratchet public key plus `receiver_iv`, `v_gov`, `c_gov`, and `iv_gov`. The whole header is authenticated as AES-GCM AAD for the recipient ciphertext. Every AES-GCM encryption gets a fresh IV. Use only helpers in the starter `lib.py`, delete old keys, and keep per-contact storage bounded. Required tests assume in-order delivery.

### Optional bonus

The handout separately labels support for lost, late, and out-of-order messages as optional bonus work. Do **not** mix this into the required implementation stages. Add a separate V7 only after required tests pass. The supplied final tests are labelled extra credit; inspect what each actually exercises and do not claim general out-of-order support from a test that does not reorder messages.

### Separate written questions

The handout also has six short-answer questions. They are a separate written deliverable, not part of V5 or any code version:
- Q1: passive eavesdropper if DH ratchets only once per ten messages.
- Q2: never changing DH keys; forward secrecy and break-in recovery.
- Q3: longest sending chains in the five-message Alice/Bob example.
- Q4: property in the stolen-phone/locker-code scenario.
- Q5: why government access may miss criminals and risks to normal users.
- Q6: ECDSA/RSA keygen, signing, signature length, verification; report actual benchmark command and environment.

Keep `Answers.pdf` as its own deliverable/section. Do not answer all six inside a code-version recap. Q3 must define what “sending chain length” means and follow the course interpretation; ask instructor/consult the specification if ambiguous. Q6 is a machine-specific measurement, not a universal comparison.

## B. Starter files and version snapshots

The repository keeps original starter support files in `starter_support/`:
- `lib.py` — provided cryptographic helpers.
- `test_messenger.py` — supplied tests.
- `requirements.txt` — supplied dependencies.

Do not rewrite these support files. Each version folder V0–V6 must contain the **complete `messenger.py` snapshot for that stage**, not only a diff, plus prompt, AI response, result, and test output. A test runner selects that snapshot and invokes the same supplied `test_messenger.py` for every version. V0–V6 therefore use one consistent full-suite command; earlier versions are expected to fail tests for features not implemented yet.

## C. Honest version plan

Run the **same complete test suite** after each snapshot:

```powershell
python run_version_tests.py VERSION_FOLDER
```

Run from the repository root. Save full stdout/stderr and exit code to that version folder. Record `Ran N tests`, `OK` or `FAILED`, and the first meaningful error. Never mark a failing version as passing. A focused test can be supplemental but does not replace the standard full suite for that version.

| Version | Code scope | What full `test_messenger.py` should reveal | Decision / next step |
|---|---|---|---|
| V0 — starter | Unmodified starter snapshot. Review required methods and baseline only. | Baseline failures at the first unimplemented method(s). | Implement local identity and certificate output only. |
| V1 — certificate generation | `generate_certificate()`; retain private identity and return username/public key. | Certificate-receive and all messaging cases still fail because those methods are not implemented. Add a small direct assertion for certificate fields as supplemental evidence. | Implement CA verification/storage. |
| V2 — certificate verification | `receive_certificate()`; validate fields, verify signature with supplied ECDSA helper, store only on success. | Certificate tests should pass; messaging tests still fail. | Initialize and send/receive one message, including government copy. |
| V3 — first message | Initial sender/receiver DH setup, one-use `mk`, AES-GCM + header AAD, government ephemeral DH wrap. | First-message recipient and government tests should pass; repeated sends/replies may fail. | Add symmetric chain advancement. |
| V4 — symmetric ratchet | Derive a fresh `mk` and next `ck` on each send; receive advances only after auth. | One-way repeated-message tests should pass; reply/DH tests may fail. | Add DH ratchet transitions. |
| V5 — DH ratchet | New peer ratchet key creates receive then new local pair/send chain; maintain `n`/`pn`; required path is in-order. | Two-way and multi-contact cases should pass; tamper/replay hardening may still need fixing. | Make receive transactional and test failure handling. |
| V6 — final required behavior | Clone state, ratchet on clone, authenticate, commit only after success; reject replay. | Full required suite should pass. Capture full output. | Run explicit tamper/replay and visible two-way demo. Freeze required code. |
| V7 — optional bonus only | If pursued: skipped-message-key storage and out-of-order handling per signal spec. | Run exactly the supplied extra-credit tests, inspect their actual order, and add direct tests for cases not covered. | Claim only the cases actually verified; otherwise mark bonus incomplete/not attempted. |

## D. Per-version evidence record

Each version has these files:
- `messenger.py`: full source snapshot.
- `PROMPT.md`: one focused prompt actually used, exact text, timestamp with timezone, version ID.
- `AI_RESPONSE.md`: full response text as captured. If it is newly reconstructed rather than a contemporaneous transcript, explicitly label “newly generated on [actual date/time] — not the original historical response.” Do not pass a summary off as verbatim.
- `RESULT.md`: source change, command, output filename, observed result, defect/decision, next step.
- `test_messenger-output.txt`: raw complete test output from the common command, including expected failures.

Capture prompt and response into files immediately when a new step occurs. A1 requires the actual prompt/AI response pair; screenshots may help but should not replace text. A2 is raw command/output. A3 is actual Git history. Never manufacture earlier timestamps or replies.

## E. A1 — prompt / response evidence

One prompt per focused coding question. Keep each prompt small, e.g.:
- V1: “Implement only certificate generation using the provided helper; return the two required public fields and retain private identity.”
- V2: “Implement only CA signature verification and storage; reject invalid signatures.”
- V3: “Make only first sender-to-receiver message and government key copy work.”
- V4: “Add symmetric chain advancement for repeated sends.”
- V5: “Add DH ratchet transition for the peer’s new public key.”
- V6: “Make receive transactional and reject tamper/replay.”

Each must be paired with the answer actually generated in that exchange. For already-finished versions, the AI text in the repo was reconstructed later; it cannot be claimed as an original transcript. If strict A1 is required, recover original chat exports or re-run a clearly labelled A1 reconstruction now with real timestamps. The instructor must be told which case applies.

## F. A2 — experiments and outputs

For every V0–V6, use `python run_version_tests.py VERSION_FOLDER`, capture all output and exit code, and explain why failures are expected or unexpected. Add separate experiments where useful:
- V1 direct certificate-field check.
- V6 header tamper: must reject, state unchanged, original packet still decrypts.
- V6 replay: second receive of same packet must reject.
- Final demo: `python demo_conversation.py`, showing Alice→Bob and Bob→Alice plaintexts.
- Q6 benchmark: run supplied `src/question_6_code.py`, save raw output and environment once; state variance/parameter caveat.

On Windows the supplied `timeout_decorator` uses SIGALRM. `run_version_tests.py` replaces only the timeout decorator with an identity wrapper. Tests/assertions remain the supplied ones, but time-limit enforcement is unverified; record this limitation.

## G. A3 — Git history and tags

After each real version change and its test capture, commit with a clear message such as `V4: advance the symmetric message chain`; add annotated `lab-v4-symmetric-ratchet` tag to that actual commit. Capture:

```powershell
git log --reverse --format="%h %ad %s" --date=iso-strict
git tag --list
```

A3 dates must be real Git timestamps and align with actual A1 run dates. Existing reconstructed V0–V6 commits are clustered in time; do not pretend they were made on the older historical dates in earlier logs. Old unrelated tags should be removed from the final slide appendix or explicitly identified as legacy.

## H. Final slide plan

The sample template expects three core points: understand the problem, show the journey, explain the final solution. Suggested deck:
1. Title and AI-use disclosure.
2. Problem/threat model: passive attacker, key theft, forward secrecy, break-in recovery, government-access tradeoff.
3. Key roles `rk`, `ck`, `mk`; initial session flow.
4. Version map, with real dates only.
5–11. V0–V6: prompt, actual AI answer, code change, full-suite result, interpretation, next step. If no code changed in a validation-only step, state that honestly and do not fabricate a version.
12. Final Double Ratchet/message-header diagram; explain each field and crypto helper.
13. Limits and oral defense.
14 onward. A1 prompt/answer pairs, A2 raw command/output evidence, A3 dated Git log/tag list.

Build slides.pdf only after the evidence record is settled. The Answers.pdf questions may be kept separate; V5 should explain only its coding/test step, not answer the six written questions.