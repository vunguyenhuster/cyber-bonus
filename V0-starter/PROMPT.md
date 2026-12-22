# A1 prompt (recorded task prompt)

Review the lab handout and starter code only. List the four required methods and identify which ones are unfinished. Do not write implementation code in this step.

# AI response (newly generated for A1 on 2026-12-22; not a historical transcript)

All four required methods are unfinished: `generate_certificate()`, `receive_certificate()`, `send_message()`, and `receive_message()`. I would not implement code in this review step. I would first run the supplied test file to establish the baseline and identify where setup fails. The certificate methods are the first dependency because messaging requires a local identity key and a verified peer public key.

# Verification commands

- Standard lab command from the tests folder: `python3 test_messenger.py`.
- Windows wrapper from the project root: `python run_version_tests.py V0-starter`.
