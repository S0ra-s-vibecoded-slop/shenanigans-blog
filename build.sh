#!/bin/sh
# zola build, plus the ANSI copy under public/ansi/.
set -e
cd "$(dirname "$0")"
zola build "$@"
python3 scripts/ansi.py