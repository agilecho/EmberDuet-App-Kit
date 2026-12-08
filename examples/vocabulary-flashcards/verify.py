#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the flashcard interactions on the two supported PC hosts."""

import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile


SOURCE = Path(__file__).with_name('main.lua').resolve()
PREVIEW = SOURCE.parents[2] / 'tools/preview.py'
PROFILES = {
    'passport': ((240, 320), {'activate': 'OK_SHORT', 'next': 'DOWN', 'previous': 'UP'}),
    'r42': ((400, 300), {'activate': 'KEY_SHORT', 'next': 'BOOT_SHORT', 'previous': 'BOOT_LONG'}),
}
CARDS = (('TRACE', 'FOLLOW A TRAIL'), ('MEND', 'FIX A TEAR'), ('GLIDE', 'MOVE SMOOTHLY'))
# The first row is startup. Every later row describes the result of one input.
REPLAY = (
    (None, 1, False, 'primary'),
    ('activate', 1, True, 'primary'),
    ('next', 1, True, 'secondary'),
    ('activate', 2, False, 'secondary'),
    ('previous', 2, False, 'primary'),
    ('activate', 2, True, 'primary'),
    ('activate', 2, False, 'primary'),
    ('next', 2, False, 'secondary'),
    ('activate', 3, False, 'secondary'),
    ('previous', 3, False, 'primary'),
    ('activate', 3, True, 'primary'),
    ('next', 3, True, 'secondary'),
    ('activate', 1, False, 'secondary'),
)


def verify_profile(profile, frames_dir, options):
    screen, keys = PROFILES[profile]
    cmd = [sys.executable, '-B', str(PREVIEW), '--source', str(SOURCE),
           '--profile', profile, '--frames', str(frames_dir / profile), *options]
    for step, (event, *_expected) in enumerate(REPLAY[1:], start=1):
        cmd.extend(('--event', f'{100 * step}:{keys[event]}'))
    completed = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, check=True)
    frames = [json.loads(line) for line in completed.stdout.splitlines()]
    assert len(frames) == len(REPLAY), (profile, len(frames))
    source_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    for step, (frame, (_, card, back, focus)) in enumerate(zip(frames, REPLAY)):
        word, meaning = CARDS[card - 1]
        side = 'MEANING' if back else 'WORD'
        expected_view = {
            'title': word if back else 'FLASHCARDS',
            'value': meaning if back else word,
            'status': f'{side} {card} OF {len(CARDS)}',
            'progress': card * 1000 // len(CARDS),
            'primary': 'SHOW WORD' if back else 'SHOW MEANING',
            'secondary': 'FIRST CARD' if card == len(CARDS) else 'NEXT CARD',
        }
        assert frame['view'] == expected_view, (profile, step, frame['view'], expected_view)
        assert frame['focus'] == focus, (profile, step, frame['focus'], focus)
        assert frame['scope'] == 'pc' and frame['profile'] == profile
        assert frame['source_sha256'] == source_hash
        with Path(frame['png']).open('rb') as png:
            header = png.read(24)
        assert header[:8] == b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II', header[16:24]) == screen
    print(f'{profile}: {len(frames)} frames verified, source SHA-256 {source_hash}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emberduet-root', type=Path)
    parser.add_argument('--lua-archive', type=Path)
    parser.add_argument('--frames', type=Path, help='Save the two sets of screenshots under this directory')
    args = parser.parse_args()
    options = []
    for name in ('emberduet_root', 'lua_archive'):
        value = getattr(args, name)
        if value is not None:
            options.extend((f'--{name.replace("_", "-")}', str(value)))
    with tempfile.TemporaryDirectory(prefix='flashcard-verify-') as temporary:
        frames_dir = args.frames or Path(temporary)
        for profile in PROFILES:
            verify_profile(profile, frames_dir, options)


if __name__ == '__main__':
    main()
