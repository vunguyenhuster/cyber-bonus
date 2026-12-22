"""Run supplied lab tests against a selected version snapshot on Windows.

Run from the project root:
  python run_version_tests.py V0-starter
  python run_version_tests.py V2-certificate-verification test_01_import_certificate test_06_invalid_certificates_are_rejected

The supplied timeout_decorator uses SIGALRM, unavailable on Windows. This
runner replaces only the timeout decorator with an identity decorator; the
provided test methods and assertions are unchanged. Timeout enforcement is
therefore not tested by this runner.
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

# lib.py and the supplied tests are the lab files at the repository root.
src_dir = root / "src"
tests_dir = root / "tests"
shim = types.ModuleType("timeout_decorator")
shim.timeout = lambda seconds: (lambda function: function)
sys.modules["timeout_decorator"] = shim
# Version messenger must win over any previously imported module.
sys.path.insert(0, str(version_dir))
sys.path.insert(1, str(tests_dir))
sys.path.insert(2, str(src_dir))

import test_messenger  # noqa: E402
names = sys.argv[2:]
if names:
    suite = unittest.TestSuite(test_messenger.TestFramework(name) for name in names)
else:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_messenger.TestFramework)
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful())
