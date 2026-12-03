"""Test argv forwarding and mocked initialization argument flow.

The shipped linux-musl image uses Alpine BusyBox ash. Other Dockerfiles do
not install this entrypoint. An explicit ENTRYPOINT_TEST_SHELL override is
for supplemental host checks only; it does not validate the Alpine image.
Configuration tests use verified no-op find/cp mocks; they do not access
server directories or validate mounted volumes.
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


@unittest.skipUnless(SHELL, 'use /bin/sh or an explicit supplemental ENTRYPOINT_TEST_SHELL')
class ConfigurationArguments(unittest.TestCase):
    def invoke(self, server, use_env='true', empty=True):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tools = root / 'tools'
            tools.mkdir()
            log = root / 'commands.txt'
            for name in ('find', 'cp'):
                body = '#!/bin/sh\n'
                body += 'printf "' + name + '\\n" >> "$AUDIT_LOG"\n'
                body += 'printf "<%s>\\n" "$@" >> "$AUDIT_LOG"\n'
                if name == 'find':
                    if empty:
                        body += 'printf "/gserver/servers/%s\\n" "$SERVER"\n'
                target = tools / name
                target.write_text(body, encoding='ascii')
                target.chmod(0o755)
            env = dict(os.environ, USE_ENV=use_env, SERVER=server,
                       AUDIT_LOG=log.as_posix(), MSYS='noglob')
            wrapper = ('#!/bin/sh\nPATH="$PWD/tools:$PATH"; export PATH; '
                       '[ "$(command -v find)" = "$PWD/tools/find" ] || exit 90; '
                       '[ "$(command -v cp)" = "$PWD/tools/cp" ] || exit 91; '
                       'script=$1; shift; . "$script"')
            wrapper_path = root / 'wrapper.sh'
            wrapper_path.write_text(wrapper, encoding='ascii')
            interpreter = [SHELL, *([SHELL_ARG] if SHELL_ARG else [])]
            result = subprocess.run([*interpreter, str(wrapper_path), str(SCRIPT),
                                     'printf', 'done\\n'],
                                    cwd=root, env=env, text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return log.read_text(encoding='ascii').splitlines() if log.exists() else []

    def check_server(self, server):
        commands = self.invoke(server)
        expected = ['find', '</gserver/servers/' + server + '>', '<-prune>', '<-empty>',
                    'cp', '<-fr>', '</gserver/servers/default/*>',
                    '</gserver/servers/' + server + '/>']
        self.assertEqual(commands, expected)

    def test_plain_directory(self):
        self.check_server('ordinary')

    def test_directory_with_space(self):
        self.check_server('my server')

    def test_initialization_disabled(self):
        self.assertEqual(self.invoke('my server', use_env='false'), [])

    def test_nonempty_directory_is_not_copied(self):
        self.assertEqual(self.invoke('ordinary', empty=False),
                         ['find', '</gserver/servers/ordinary>', '<-prune>', '<-empty>'])

if __name__ == '__main__':
    unittest.main()
