#!/usr/bin/env python3
"""Preview Linux file and directory permissions from a umask"""
import sys
import stat
import re

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 umask-preview.py OCTAL_MASK")
    print(__doc__)
    print('Models requests for 0666 files and 0777 directories without default ACLs. Applications can request more restrictive permissions.')
    print('Example: python3 umask-preview.py 027')
    sys.exit(0)

mask = sys.argv[1]
if not re.fullmatch(r'0?[0-7]{3}',mask):
    sys.exit('Use a three-digit octal mask with optional leading zero')
for label, requested in [('file',0o666),('directory',0o777)]:
    result = requested & ~int(mask,8)
    print(f'{label} {result:04o} {stat.filemode(result)[1:]}')
