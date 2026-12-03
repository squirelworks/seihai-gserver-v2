"""Authored offline package acceptance controls; no server binaries are run."""
import hashlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
import zipfile

from check_release_package import RECEIPT, REQUIRED, check_archive, check_checksums, check_source_archive, check_checksum_continuity

IDENTITY = {'server_commit': '1' * 40, 'gs2lib_declared': '2' * 40, 'gs2lib_resolved': '2' * 40, 'platform': 'authored'}


class ReleasePackage(unittest.TestCase):
    def make_archive(self, root, extension, omit=None, receipt=None):
        contents = {name: b'authored ordinary fixture\n' for name in (*REQUIRED, 'gs2emu')}
        contents[RECEIPT] = json.dumps(receipt or {**IDENTITY, 'binary': 'gs2emu'}).encode()
        if omit:
            contents.pop(omit)
        path = root / ('authored.' + extension)
        if extension == 'zip':
            with zipfile.ZipFile(path, 'w') as archive:
                for name, data in contents.items():
                    archive.writestr('authored/' + name, data)
        else:
            with tarfile.open(path, 'w:gz') as archive:
                for name, data in contents.items():
                    info = tarfile.TarInfo('authored/' + name)
                    info.size = len(data)
                    archive.addfile(info, io.BytesIO(data))
        return path

    def test_zip_and_tar_required_members_and_identity(self):
        with tempfile.TemporaryDirectory() as temporary:
            for extension in ('zip', 'tar.gz'):
                with self.subTest(extension=extension):
                    check_archive(self.make_archive(Path(temporary), extension), 'authored', IDENTITY, 'gs2emu')

    def test_missing_required_member_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            for extension in ('zip', 'tar.gz'):
                with self.subTest(extension=extension), self.assertRaises(KeyError):
                    check_archive(self.make_archive(Path(temporary), extension, omit='LICENSE.md'), 'authored', IDENTITY, 'gs2emu')

    def test_wrong_receipt_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.make_archive(Path(temporary), 'zip', receipt={**IDENTITY, 'server_commit': '3' * 40, 'binary': 'gs2emu'})
            with self.assertRaises(ValueError):
                check_archive(path, 'authored', IDENTITY, 'gs2emu')

    def test_checksum_success_mismatch_and_coverage(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            payload = b'authored release file'
            (root / 'authored.tar.gz').write_bytes(payload)
            sums = root / 'SHA256SUMS'
            sums.write_text(hashlib.sha256(payload).hexdigest() + '  authored.tar.gz\n')
            check_checksums(root)
            (root / 'authored.tar.gz').write_bytes(b'changed ordinary fixture')
            with self.assertRaises(ValueError):
                check_checksums(root)
            (root / 'authored.tar.gz').write_bytes(payload)
            (root / 'second.zip').write_bytes(b'another file')
            with self.assertRaises(ValueError):
                check_checksums(root)

    def test_git_source_tar_identity_and_pin(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / 'source.tar.gz'
            pin = IDENTITY['gs2lib_declared']
            members = {'README.md': b'authored readme', 'LICENSE.md': b'authored licence',
                       'server/CMakeLists.txt': ('FetchContent_Declare(gs2lib\n GIT_TAG ' + pin + '\n)\n').encode()}
            with tarfile.open(path, 'w:gz', format=tarfile.PAX_FORMAT,
                              pax_headers={'comment': IDENTITY['server_commit']}) as archive:
                for name, data in members.items():
                    info = tarfile.TarInfo('source/' + name)
                    info.size = len(data)
                    archive.addfile(info, io.BytesIO(data))
            check_source_archive(path, 'source', IDENTITY['server_commit'], pin)
            with self.assertRaises(ValueError):
                check_source_archive(path, 'source', '3' * 40, pin)
            with self.assertRaises(ValueError):
                check_source_archive(path, 'source', IDENTITY['server_commit'], '4' * 40)

    def test_mac_checksum_continuity_and_new_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            previous = root / 'previous'
            dist = root / 'dist'
            dist.mkdir()
            retained = '1' * 64 + '  linux.tar.gz\n'
            previous.write_text(retained)
            data = b'authored mac archive'
            (dist / 'mac.tar.gz').write_bytes(data)
            new = hashlib.sha256(data).hexdigest() + '  mac.tar.gz\n'
            sums = dist / 'SHA256SUMS'
            sums.write_text(retained + new)
            check_checksum_continuity(previous, dist)
            sums.write_text('2' * 64 + '  linux.tar.gz\n' + new)
            with self.assertRaises(ValueError):
                check_checksum_continuity(previous, dist)
            sums.write_text(retained + new)
            (dist / 'mac.tar.gz').write_bytes(b'changed authored bytes')
            with self.assertRaises(ValueError):
                check_checksum_continuity(previous, dist)


if __name__ == '__main__':
    unittest.main()
