"""Publish a KazumiRules snapshot and independently maintained Triomi rules."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MAX_SIZE = 2 * 1024 * 1024


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def read_blob(commit, name):
    data = git('show', f'{commit}:{name}')
    if len(data) > MAX_SIZE:
        raise ValueError(f'{name}: file exceeds 2 MiB')
    return data


def definition(name, data):
    rule = json.loads(data)
    if (not re.fullmatch(r'[\w-]+', name) or rule['name'] != name
            or not re.fullmatch(r'\d+(?:\.\d+){0,3}', rule['version'])):
        raise ValueError(f'{name}: invalid name or version')
    return rule


def emit(directory, name, data):
    (directory / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')


def sync(ref):
    commit = git('rev-parse', '--verify', f'{ref}^{{commit}}').decode().strip()
    index = json.loads(read_blob(commit, 'index.json'))
    if not isinstance(index, list) or not index:
        raise ValueError('Upstream index is empty or invalid')
    active = {row['name']: row for row in index}
    if len(active) != len(index):
        raise ValueError('Duplicate upstream index entries')
    files = git('ls-tree', '--name-only', '-z', commit).decode().split('\0')
    license_bytes = read_blob(commit, 'LICENSE')
    if license_bytes.replace(b'\r\n', b'\n') != (ROOT / 'LICENSE').read_bytes().replace(b'\r\n', b'\n'):
        raise ValueError('Upstream license changed; review it before syncing')
    current, archived, names = [], [], set()
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp)

        def add(name, data, entry, origin, rule):
            if name.casefold() in names:
                raise ValueError(f'{name}: source name collision')
            names.add(name.casefold())
            (output / f'{name}.json').write_bytes(data)
            entry = {**entry, 'name': name, 'version': rule['version'],
                     'api': int(rule.get('api', 1)), 'origin': origin,
                     'website': rule['baseURL']}
            (archived if rule.get('deprecated') is True else current).append(entry)

        for filename in files:
            if filename == 'index.json' or not filename.endswith('.json'):
                continue
            name = filename[:-5]
            data = read_blob(commit, filename)
            raw = json.loads(data)
            if name not in active and raw.get('deprecated') is not True:
                continue
            rule = definition(name, data)
            entry = active.pop(name, None)
            if entry is not None and (entry['version'] != rule['version'] or rule.get('deprecated') is True):
                raise ValueError(f'{name}: upstream index and rule disagree')
            add(name, data, entry or {'author': rule.get('author', '')}, 'KazumiRules', rule)

        if active:
            raise ValueError(f'Rules missing from upstream tree: {sorted(active)}')
        for path in sorted((ROOT / 'custom').glob('*.json')):
            data = path.read_bytes()
            rule = definition(path.stem, data)
            add(path.stem, data, {'author': rule.get('author', ''), 'useNativePlayer': rule['useNativePlayer']}, 'Triomi', rule)

        emit(output, 'index.json', sorted(current, key=lambda row: row['name'].casefold()))
        emit(output, 'archive.json', sorted(archived, key=lambda row: row['name'].casefold()))
        emit(output, 'upstream.json', {'repository': 'https://github.com/Predidit/KazumiRules', 'commit': commit})
        catalog = ROOT / 'catalog'
        if catalog.exists():
            shutil.rmtree(catalog)
        shutil.copytree(output, catalog)
    print(f'{commit}: {len(current)} current, {len(archived)} archived')


if __name__ == '__main__':
    sync(sys.argv[1])
