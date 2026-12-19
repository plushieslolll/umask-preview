#!/usr/bin/env python3
"""Preview Linux file and directory permissions from a umask"""
import sys
import stat
import re
mask = sys.argv[1]
if not re.fullmatch(r'0?[0-7]{3}',mask):
    sys.exit('Use a three-digit octal mask with optional leading zero')
for label, requested in [('file',0o666),('directory',0o777)]:
    result = requested & ~int(mask,8)
    print(f'{label} {result:04o} {stat.filemode(result)[1:]}')
