#!/bin/sh
# Compatibility wrapper; the Python implementation also works on Windows.
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if command -v python3 >/dev/null 2>&1; then
    exec python3 "$SCRIPT_DIR/make_arxiv_pack.py" "$@"
fi
exec python "$SCRIPT_DIR/make_arxiv_pack.py" "$@"
