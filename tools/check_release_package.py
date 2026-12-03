"""Offline acceptance for release archive members, build receipts and checksums."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import zipfile

RECEIPT = 'BUILD-RECEIPT.json'
REQUIRED = ('LICENSE.md', 'README.md', 'CHANGES-SEIHAI.md', 'addons/README.txt')


def declared_pin(root):
    return pin_from_text((root / 'server/CMakeLists.txt').read_text(encoding='utf-8'))


def pin_from_text(text):
    block = re.search(r'FetchContent_Declare\(gs2lib\b(.*?)\n\)', text, re.S)
    match = re.search(r'\bGIT_TAG\s+([0-9a-f]{40})\b', block.group(1) if block else '')
    if not match:
        raise ValueError('No immutable gs2lib pin in selected declaration')
    return match.group(1)


def git_head(path):
    return subprocess.run(['git', '-C', str(path), 'rev-parse', 'HEAD'], check=True,
                          capture_output=True, text=True).stdout.strip()


def build_identity(root, source_path_file):
    resolved = git_head(Path(source_path_file.read_text(encoding='utf-8').strip()))
    pin = declared_pin(root)
    if resolved != pin:
        raise ValueError('Resolved gs2lib checkout does not match declared pin')
    return {'server_commit': git_head(root), 'gs2lib_declared': pin, 'gs2lib_resolved': resolved}


def check_archive(path, top, expected, binary):
    required = (*REQUIRED, binary, RECEIPT)
    if path.suffix == '.zip':
        with zipfile.ZipFile(path) as archive:
            contents = {name: archive.read(top + '/' + name) for name in required}
    else:
        with tarfile.open(path, 'r:gz') as archive:
            contents = {}
            for name in required:
                member = archive.extractfile(top + '/' + name)
                if member is None:
                    raise ValueError('Required package member is not a file: ' + name)
                contents[name] = member.read()
    if any(not body for body in contents.values()):
        raise ValueError('Required package member is empty')
    receipt = json.loads(contents[RECEIPT])
    if receipt != {**expected, 'binary': binary}:
        raise ValueError('Archive build receipt differs from the checked build identity')


def check_checksums(directory):
    manifest = directory / 'SHA256SUMS'
    entries = {}
    for line in manifest.read_text(encoding='ascii').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
        if not match or match[2] in entries:
            raise ValueError('Invalid or duplicate checksum row')
        entries[match[2]] = match[1]
    actual = {p.name: p for p in directory.iterdir() if p.is_file() and p.name != manifest.name}
    if entries.keys() != actual.keys():
        raise ValueError('Checksum coverage differs from the available release files')
    for name, path in actual.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != entries[name]:
            raise ValueError('Checksum mismatch: ' + name)


def check_source_archive(path, top, server_commit, pin):
    with tarfile.open(path, 'r:gz') as archive:
        if archive.pax_headers.get('comment') != server_commit:
            raise ValueError('Source tar Git PAX commit differs from the checked checkout')
        for name in ('README.md', 'LICENSE.md', 'server/CMakeLists.txt'):
            member = archive.extractfile(top + '/' + name)
            if member is None:
                raise ValueError('Missing source member: ' + name)
            body = member.read()
            if not body:
                raise ValueError('Empty source member: ' + name)
            if name == 'server/CMakeLists.txt' and pin_from_text(body.decode('utf-8')) != pin:
                raise ValueError('Source archive gs2lib pin differs from the declared build pin')


def checksum_rows(path):
    rows = {}
    for line in path.read_text(encoding='ascii').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64}) [ *](.+)', line)
        if not match or match[2] in rows:
            raise ValueError('Invalid or duplicate checksum row')
        rows[match[2]] = (match[1], line)
    return rows


def check_checksum_continuity(previous, directory):
    old = checksum_rows(previous)
    if not old:
        raise ValueError('Previous release checksum manifest is empty')
    merged = checksum_rows(directory / 'SHA256SUMS')
    available = {p.name: p for p in directory.iterdir() if p.is_file() and p.name != 'SHA256SUMS'}
    if merged.keys() != old.keys() | available.keys():
        raise ValueError('Merged checksum coverage differs from retained and newly available files')
    for name in old.keys() - available.keys():
        if merged[name][1] != old[name][1]:
            raise ValueError('Retained checksum record changed: ' + name)
    for name, path in available.items():
        if hashlib.sha256(path.read_bytes()).hexdigest() != merged[name][0]:
            raise ValueError('Newly available archive checksum differs: ' + name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('stamp', 'archive'):
        p = sub.add_parser(command)
        p.add_argument('--root', type=Path, default=Path('.'))
        p.add_argument('--source-path-file', type=Path, required=True)
        p.add_argument('--binary', choices=('gs2emu', 'gs2emu.exe'), required=True)
        if command == 'stamp':
            p.add_argument('--stage', type=Path, required=True)
            p.add_argument('--platform', required=True)
        else:
            p.add_argument('--archive', type=Path, required=True)
            p.add_argument('--top', required=True)
    p = sub.add_parser('checksums')
    p.add_argument('directory', type=Path)
    p = sub.add_parser('continuity')
    p.add_argument('--previous', type=Path, required=True)
    p.add_argument('directory', type=Path)
    p = sub.add_parser('source')
    p.add_argument('--root', type=Path, default=Path('.'))
    p.add_argument('--archive', type=Path, required=True)
    p.add_argument('--top', required=True)
    args = parser.parse_args()
    if args.command == 'continuity':
        check_checksum_continuity(args.previous, args.directory)
    elif args.command == 'source':
        check_source_archive(args.archive, args.top, git_head(args.root), declared_pin(args.root))
    elif args.command == 'checksums':
        check_checksums(args.directory)
    else:
        expected = build_identity(args.root, args.source_path_file)
        expected['platform'] = args.platform if args.command == 'stamp' else args.top
        if args.command == 'stamp':
            (args.stage / RECEIPT).write_text(json.dumps({**expected, 'binary': args.binary}, sort_keys=True) + '\n', encoding='utf-8')
        else:
            check_archive(args.archive, args.top, expected, args.binary)


if __name__ == '__main__':
    main()
