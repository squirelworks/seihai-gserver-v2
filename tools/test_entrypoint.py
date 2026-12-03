"""Test argv forwarding under the entrypoint shebang interpreter (/bin/sh).

The shipped linux-musl image uses Alpine BusyBox ash. Other Dockerfiles do
not install this entrypoint. An explicit ENTRYPOINT_TEST_SHELL override is
for supplemental host checks only; it does not validate the Alpine image.
Existing initialization syntax/diagnostics are outside this argv oracle.
"""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SHELL = os.environ.get('ENTRYPOINT_TEST_SHELL') or ('/bin/sh' if os.name != 'nt' else None)
SHELL_ARG = os.environ.get('ENTRYPOINT_TEST_SHELL_ARG')
SCRIPT = Path(os.environ.get('ENTRYPOINT_TEST_SCRIPT',
                           Path(__file__).resolve().parents[1] / 'entrypoint.sh'))


@unittest.skipUnless(SHELL, 'use /bin/sh or an explicit supplemental ENTRYPOINT_TEST_SHELL')
class EntrypointArguments(unittest.TestCase):
    def invoke(self, arguments):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'fixture.txt').write_text('authored wildcard match', encoding='ascii')
            result = subprocess.run(
                [SHELL, *([SHELL_ARG] if SHELL_ARG else []), str(SCRIPT), 'printf', '<%s>\\n', *arguments], cwd=root,
                env=dict(os.environ, USE_ENV='false', MSYS='noglob'),
                text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return result.stdout

    def test_simple_argument(self):
        self.assertEqual(self.invoke(['ordinary']), '<ordinary>\n')

    def test_argument_boundaries(self):
        arguments = ['two words', '', '*.txt']
        self.assertEqual(self.invoke(arguments), '<two words>\n<>\n<*.txt>\n')


if __name__ == '__main__':
    unittest.main()
