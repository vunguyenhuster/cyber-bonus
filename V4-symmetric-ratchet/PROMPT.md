# A1 prompt (recorded task prompt)

Add the symmetric chain-key update to the current sender/receiver path. For every send, derive one message key and the next chain key with the provided HMAC helpers. Advance the sender chain after encryption and the receiver chain only after successful decryption. Do not implement a new DH ratchet in this step. Run the repeated-send test.

The newly generated AI response for this prompt is in `AI_RESPONSE.md`. It is labelled as a new A1 reconstruction, not the historical completion.