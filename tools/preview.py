#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Run a Lua application through EmberDuet's supplied PC host."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
from urllib.request import urlopen


KIT_ROOT = Path(__file__).resolve().parents[1]
LUA_VERSION = '5.4.9'
ARCHIVE_NAME = f'lua-{LUA_VERSION}.tar.gz'


def prepare_lua(work_dir, lock_path, archive_path):
    lock = json.loads(lock_path.read_text(encoding='utf-8'))
    if archive_path is None:
        with urlopen(f'https://www.lua.org/ftp/{ARCHIVE_NAME}', timeout=20) as response:
            contents = response.read(1024 * 1024)
    else:
        contents = archive_path.read_bytes()
    if hashlib.sha256(contents).hexdigest() != lock['archive_sha256']:
        raise ValueError(f'{ARCHIVE_NAME} 的 SHA-256 与 EmberDuet 的锁定值不同')

    lua_root = work_dir / f'lua-{LUA_VERSION}'
    source_dir = lua_root / 'src'
    source_dir.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(contents), mode='r:gz') as archive:
        for name in lock['files']:
            if Path(name).name != name:
                raise ValueError(f'Lua 源码清单包含非法文件名 {name!r}')
            member = archive.getmember(f'{lua_root.name}/src/{name}')
            if not member.isfile():
                raise ValueError(f'Lua 归档成员 {name!r} 应为普通文件')
            with archive.extractfile(member) as source:
                (source_dir / name).write_bytes(source.read())
    return lua_root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emberduet-root', type=Path, default=KIT_ROOT.parent / 'EmberDuet')
    parser.add_argument('--profile', choices=('passport', 'r42'), default='passport')
    parser.add_argument('--source', type=Path, default=KIT_ROOT / 'templates/lua-app/main.lua')
    parser.add_argument('--lua-archive', type=Path, help=f'本地 {ARCHIVE_NAME} 路径')
    parser.add_argument('--resource', type=Path, help='应用的可选只读资源文件')
    parser.add_argument('--event', action='append', default=[], metavar='MS:INPUT')
    output = parser.add_mutually_exclusive_group()
    output.add_argument('--frames', type=Path, help='保存 PNG 的新目录')
    output.add_argument('--window', action='store_true', help='打开可操作的窗口')
    args = parser.parse_args()

    firmware = args.emberduet_root.resolve() / 'firmware'
    preview = firmware / 'tools/pc_host/preview.py'
    lock = firmware / f'runtimes/lua/lua-{LUA_VERSION}-inputs.json'
    if not preview.is_file() or not lock.is_file():
        parser.error('请用 --emberduet-root 指定带 Lua v1 PC 宿主的 EmberDuet 源码目录')

    command = [sys.executable, '-B', str(preview)]
    try:
        with tempfile.TemporaryDirectory(prefix='emberduet-app-preview-') as scratch:
            work_dir = Path(scratch)
            host = work_dir / 'preview.so'
            lua_root = prepare_lua(work_dir, lock, args.lua_archive)
            subprocess.run(command + ['build', '--lua-root', str(lua_root), '--out', str(host)],
                           stdout=subprocess.DEVNULL, check=True)
            run = command + ['run', '--profile', args.profile, '--host', str(host),
                             '--source', str(args.source)]
            if args.resource is not None:
                run += ['--resource', str(args.resource)]
            if args.frames is not None:
                run += ['--frames', str(args.frames)]
            if args.window:
                run.append('--window')
            for event in args.event:
                run += ['--event', event]
            return subprocess.run(run).returncode
    except subprocess.CalledProcessError as error:
        return error.returncode
    except (OSError, ValueError, KeyError, tarfile.TarError) as error:
        print(f'无法准备 Lua 预演环境：{error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
