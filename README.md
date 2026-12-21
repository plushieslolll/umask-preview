# umask-preview

Preview Linux file and directory permissions from a umask.

Models requests for 0666 files and 0777 directories without default ACLs. Applications can request more restrictive permissions.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 umask-preview.py 027
```

```text
file 0640 rw-r-----
directory 0750 rwxr-x---
```

## JSON Lines

Write requested and effective modes as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 umask-preview.py --jsonl 027
```

First output record

```json
{"kind": "file", "requested": "0666", "mode": "0640", "permissions": "rw-r-----"}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
