"""Run the original supplied tests against a selected messenger.py snapshot.

Run from the repository root in PowerShell:
  python run_version_tests.py V0-starter
  python run_version_tests.py V2-certificate-verification test_01_import_certificate test_06_invalid_certificates_are_rejected
  python run_version_tests.py V6-transactional-authentication

The repo includes original starter support files under starter_support/: lib.py,
test_messenger.py, and requirements.txt. On Windows, the supplied timeout_decorator uses SIGALRM;
this runner replaces only that timeout wrapper with an identity decorator.
Test methods/assertions are unchanged, but timeout enforcement is not tested.
"""
from pathlib import Path
import sys
import types
import unittest

root = Path(__file__).resolve().parent
if len(sys.argv) < 2:
    raise SystemExit("Usage: python run_version_tests.py VERSION_FOLDER [TEST_NAME ...]")
version_dir = (root / sys.argv[1]).resolve()
version_file = version_dir / "messenger.py"
if not version_file.is_file():
    raise SystemExit(f"No messenger.py found in {version_dir}")

support_dir = root / "starter_support"
sys_dir = root / "src"
tests_dir = root / "tests"
if not (support_dir / "lib.py").is_file() or not (support_dir / "test_messenger.py").is_file():
    raise SystemExit("Missing original lab support files in starter_support/")
shim = types.ModuleType("timeout_decorator")
shim.timeout = lambda seconds: (lambda function: function)
sys.modules["timeout_decorator"] = shim
# Put the version snapshot first. Shared original crypto helpers remain in src.
sys.path.insert(0, str(version_dir))
sys.path.insert(1, str(tests_dir))
sys.path.insert(2, str(support_dir))
sys.path.insert(3, str(sys_dir))
import test_messenger  # noqa: E402

names = sys.argv[2:]
if names:
    suite = unittest.TestSuite(test_messenger.TestFramework(name) for name in names)
else:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_messenger.TestFramework)
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful())
