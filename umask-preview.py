#!/usr/bin/env python3
"""Preview Linux file and directory permissions from a umask"""
import json
import sys
import stat
import re

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 umask-preview.py [--jsonl] OCTAL_MASK [REQUESTED_MODE]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Models requests for 0666 files and 0777 directories without default ACLs. Applications can request more restrictive permissions.')
    print('Example: python3 umask-preview.py 027')
    sys.exit(0)

if len(sys.argv) not in (2, 3):
    sys.exit('Expected a mask and optional requested mode')
mask = sys.argv[1]
if not re.fullmatch(r'0?[0-7]{3}',mask):
    sys.exit('Use a three-digit octal mask with optional leading zero')
modes = [('file', 0o666), ('directory', 0o777)]
if len(sys.argv) == 3:
    if not re.fullmatch(r'0?[0-7]{3}', sys.argv[2]):
        sys.exit('Expected an octal requested mode')
    modes = [('custom', int(sys.argv[2], 8))]
for label, requested in modes:
    result = requested & ~int(mask,8)
    if jsonl:
        print(json.dumps({
            'kind': label,
            'requested': f'{requested:04o}',
            'mode': f'{result:04o}',
            'permissions': stat.filemode(result)[1:],
        }, allow_nan=False))
    else:
        print(f'{label} {result:04o} {stat.filemode(result)[1:]}')
