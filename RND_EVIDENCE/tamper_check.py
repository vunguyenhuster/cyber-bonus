import sys, types
shim = types.ModuleType('timeout_decorator')
shim.timeout = lambda seconds: (lambda f: f)
sys.modules['timeout_decorator'] = shim
sys.path.insert(0, 'work/project2/tests')
from test_messenger import TestFramework
from lib import generate_ecdsa, generate_eg, sign_with_ecdsa
from messenger import MessengerClient

ca = generate_ecdsa(); gov = generate_eg()
alice = MessengerClient(ca['public'], gov['public']); bob = MessengerClient(ca['public'], gov['public'])
ac = alice.generate_certificate('alice'); bc = bob.generate_certificate('bob')
alice.receive_certificate(bc, sign_with_ecdsa(ca['private'], str(bc)))
bob.receive_certificate(ac, sign_with_ecdsa(ca['private'], str(ac)))
packet = alice.send_message('bob', 'hello')
header, ciphertext = packet
bad_header = dict(header)
bad_header['receiver_iv'] = bytes([header['receiver_iv'][0] ^ 1]) + header['receiver_iv'][1:]
before = dict(bob.conns)
try: bob.receive_message('alice', (bad_header, ciphertext))
except Exception as e: print('tampered header rejected:', type(e).__name__)
else: raise AssertionError('tampered header accepted')
print('state unchanged:', bob.conns == before)
print('original still decrypts:', bob.receive_message('alice', packet))
try: bob.receive_message('alice', packet)
except Exception as e: print('replay rejected:', type(e).__name__)
else: raise AssertionError('replay accepted')
