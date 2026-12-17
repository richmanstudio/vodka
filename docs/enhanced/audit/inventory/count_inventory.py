#!/usr/bin/env python3
"""Count physical text lines in immutable Git blobs, without running repo code."""
import argparse
import collections
import csv
import json
from pathlib import Path
import subprocess

BASELINE = '6a4f304a73eb96a7ba3504a956ec93f4d6527614'
LANG = {'.rs':'Rust','.c':'C','.h':'C/C++ header','.cpp':'C++','.hpp':'C++ header','.hlsl':'HLSL','.hlsli':'HLSL header','.ts':'TypeScript','.tsx':'TSX','.js':'JavaScript','.mjs':'JavaScript','.cjs':'JavaScript','.py':'Python','.ps1':'PowerShell','.sh':'Shell','.css':'CSS','.html':'HTML','.nsi':'NSIS','.mk':'Make','.yml':'YAML','.yaml':'YAML','.toml':'TOML','.json':'JSON','.md':'Markdown'}


def run_git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def count(repo, ref, inventory):
    commit = run_git(repo, 'rev-parse', '--verify', ref + '^{commit}').decode().strip()
    tree = run_git(repo, 'rev-parse', commit + '^{tree}').decode().strip()
    with inventory.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    expected = {r['path']: r for r in rows}
    if len(expected) != len(rows):
        raise ValueError('duplicate inventory path')
    actual = {}
    for entry in run_git(repo, 'ls-tree', '-r', '-l', '-z', commit).split(b'\0'):
        if not entry:
            continue
        header, path = entry.split(b'\t', 1)
        mode, kind, oid, size = header.decode('ascii').split()
        if kind != 'blob':
            raise ValueError(f'unexpected Git object type: {kind}')
        actual[path.decode('utf-8')] = (mode, oid, int(size))
    if actual.keys() != expected.keys():
        raise ValueError('inventory path set does not match commit')
    for path, (mode, oid, size) in actual.items():
        row = expected[path]
        if (row['mode'], row['blob_sha'], int(row['bytes'])) != (mode, oid, size):
            raise ValueError(f'inventory metadata mismatch: {path}')
    files = []
    totals = collections.defaultdict(lambda: dict(files=0, bytes=0, text_files=0, binary_or_non_utf8=0, physical_lines=0, nonblank_lines=0))
    with subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        try:
            for path, (_, oid, size) in sorted(actual.items()):
                proc.stdin.write((oid + '\n').encode('ascii')); proc.stdin.flush()
                if proc.stdout.readline().decode('ascii').strip().split() != [oid, 'blob', str(size)]:
                    raise ValueError(f'wrong blob header: {path}')
                raw = proc.stdout.read(size)
                if len(raw) != size or proc.stdout.read(1) != b'\n':
                    raise ValueError(f'wrong blob length: {path}')
                ext = Path(path).suffix.lower()
                language = LANG.get(ext, 'Other')
                row = expected[path]
                group = '/'.join(path.split('/')[:2]) if path.startswith('crates/') else path.split('/')[0]
                try:
                    if b'\0' in raw:
                        raise UnicodeError('NUL')
                    text = raw.decode('utf-8-sig')
                    lines = text.splitlines()
                    physical, nonblank = len(lines), sum(bool(s.strip()) for s in lines)
                except UnicodeError:
                    physical = nonblank = None
                record = dict(path=path, category=row['category'], group=group, language=language, bytes=size, physical_lines=physical, nonblank_lines=nonblank)
                files.append(record)
                for key in ('all', 'category:'+row['category'], 'language:'+language, 'group:'+group):
                    t = totals[key]; t['files'] += 1; t['bytes'] += size
                    if physical is None:
                        t['binary_or_non_utf8'] += 1
                    else:
                        t['text_files'] += 1; t['physical_lines'] += physical; t['nonblank_lines'] += nonblank
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError('git cat-file failed')
    return dict(schema_version=1, commit=commit, tree=tree, methodology='UTF-8 text blobs, splitlines; nonblank includes comments; binary/non-UTF-8 excluded from lines, not file count; no logical SLOC claim', totals=dict(sorted(totals.items())), files=files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path('.'))
    parser.add_argument('--ref', default=BASELINE)
    parser.add_argument('--inventory', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    data = count(args.repo, args.ref, args.inventory)
    with args.output.open('x', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False); f.write('\n')
    print(json.dumps(data['totals']['all'], sort_keys=True))


if __name__ == '__main__':
    main()
