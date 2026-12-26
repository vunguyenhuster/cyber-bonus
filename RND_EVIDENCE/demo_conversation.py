"""Run a visible Alice/Bob exchange using the final V6 implementation."""
import sys
import types
from pathlib import Path

# The imported test suite's timeout package uses SIGALRM; use an identity
# decorator here because the demonstration does not need timeouts.
shim = types.ModuleType("timeout_decorator")
shim.timeout = lambda seconds: (lambda fn: fn)
sys.modules["timeout_decorator"] = shim

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root / "src"))
sys.path.insert(0, str(root / "V6-transactional-authentication"))
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa
from messenger import MessengerClient

ca = generate_ecdsa()
gov = generate_eg()
alice = MessengerClient(ca["public"], gov["public"])
bob = MessengerClient(ca["public"], gov["public"])
alice_cert = alice.generate_certificate("alice")
bob_cert = bob.generate_certificate("bob")
alice.receive_certificate(bob_cert, sign_with_ecdsa(ca["private"], str(bob_cert)))
bob.receive_certificate(alice_cert, sign_with_ecdsa(ca["private"], str(alice_cert)))

for sender, recipient, plaintext in [
    ("alice", "bob", "Hi Bob - this is Alice."),
    ("bob", "alice", "Hi Alice - I received your encrypted message."),
]:
    client = alice if sender == "alice" else bob
    peer = bob if sender == "alice" else alice
    packet = client.send_message(recipient, plaintext)
    print(f"{sender} -> {recipient}: {peer.receive_message(sender, packet)}")
