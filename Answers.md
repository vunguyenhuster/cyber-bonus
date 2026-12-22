# Answers — Double Ratchet Chat Lab

> AI-assisted draft based on the lab handout and one local benchmark run. Please review the wording and sign-analysis assumptions with your group/instructor before submission.

## 1. DH ratchet once every ten messages

Yes, an eavesdropper who never steals a key still cannot feasibly distinguish encrypted messages from random under the security assumptions of the encryption and key-derivation functions. Between DH updates, the symmetric chain ratchets to a fresh one-time message key for each message, so the receiver's current message key does not repeat. Less frequent DH updates do not expose plaintext to a passive observer, but they reduce how often the protocol can recover from a later compromise and increase the amount of state exposed if chain state is stolen.

## 2. Never change DH keys

The symmetric ratchet can still provide some forward secrecy for past message keys if old chain/message keys are securely erased. However, without new DH contributions, compromise of the current chain/root state can let an attacker derive future keys on that chain, so break-in recovery is lost. Keeping DH keys forever also makes compromise of long-term material more damaging.

## 3. Longest sending chains

Alice's longest sending chain is 2 messages: messages 1 and 2 are consecutive Alice sends before Bob replies. Bob's longest sending chain is also 2 messages: messages 3 and 5 are both Bob sends, with Alice's message 4 between them. The Double Ratchet's sending chain advances for each of Bob's sends; receiving message 4 triggers a DH ratchet and a fresh sending chain, so message 5 is the first message in that new chain. The question asks for the maximum chain length, not the number of sends in a single unchanged chain key.

## 4. Security property in the locker-code scenario

This is forward secrecy. Bob's message 3 was encrypted with a message key that Alice derived from her receiving chain. As Alice processes later messages, that chain advances and old message keys are discarded. If Mallory steals Alice's current state just before message 4, the current keys do not reveal the already-erased key needed to decrypt message 3. Deleting the message from the user interface is not itself the cryptographic protection.

## 5. Government access risks

Criminals may avoid the monitored application, use a different encryption tool, or exchange information offline, so a government decryption facility may not give access to their communications. For normal users, the government key and the escrow mechanism become high-value targets: compromise or abuse could expose many message keys, create surveillance risk, and reduce confidence in end-to-end privacy.

## 6. ECDSA vs RSA benchmark

The provided `src/question_6_code.py` was run once in this environment (Python 3.12.6, supplied PyCryptodome 3.20.0, same machine). Raw output is saved as `question6-benchmark.txt`.

| Algorithm | Key generation | Signing | Signature length | Verification |
|---|---:|---:|---:|---:|
| ECDSA P-384 (one run) | 1.74 ms | 2.50 ms | 96 bytes | 2.43 ms |
| RSA-4096 PSS (one run) | 1204.53 ms | 20.33 ms | 512 bytes | 1.80 ms |

This one-run microbenchmark is noisy and hardware/runtime dependent. It suggests ECDSA generated keys and signed faster and produced shorter signatures in this run, while RSA verification was slightly faster. The comparison also uses P-384 ECDSA and RSA-4096 PSS, which provide different security levels; these numbers are not an equal-security benchmark or a universal performance guarantee.
