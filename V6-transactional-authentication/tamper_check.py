"""Tamper and replay check for the final V6 messenger snapshot."""
import sys
import types
from pathlib import Path

root = Path(__file__).resolve().parent.parent
shim = types.ModuleType("timeout_decorator")
shim.timeout = lambda seconds: (lambda fn: fn)
sys.modules["timeout_decorator"] = shim
sys.path.insert(0, str(root / "src"))
sys.path.insert(1, str(root / "V6-transactional-authentication"))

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

packet = alice.send_message("bob", "hello")
header, ciphertext = packet
bad_header = dict(header)
bad_header["receiver_iv"] = bytes([header["receiver_iv"][0] ^ 1]) + header["receiver_iv"][1:]
before = dict(bob.conns)
try:
    bob.receive_message("alice", (bad_header, ciphertext))
except Exception as exc:
    print("tampered header rejected:", type(exc).__name__)
else:
    raise AssertionError("tampered header accepted")
print("state unchanged:", bob.conns == before)
print("original still decrypts:", bob.receive_message("alice", packet))
try:
    bob.receive_message("alice", packet)
except Exception as exc:
    print("replay rejected:", type(exc).__name__)
else:
    raise AssertionError("replay accepted")
