#!/usr/bin/env bash
# Normalise math in lesson files before a Jekyll build.
# Usage: tools/fix_math.sh contents/*/chapter04/_posts/*.md
# - fix_display_math.py: puts a blank line before and after every $$...$$ block,
#   otherwise kramdown renders it inline.
# - fix_inline_math.py: protects \{ \} \\ \| \# inside $...$ from kramdown's escape
#   handling and keeps ' as a prime (\' ). Idempotent.
# - fix_lists.py: <details> -> <details markdown="1"> so answers render as markdown,
#   and {: start="N"} after numbered lists that do not start at 1. Idempotent.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
[ $# -gt 0 ] || { echo "usage: $0 FILE.md..." >&2; exit 1; }
python3 "$here/fix_display_math.py" "$@"
python3 "$here/fix_inline_math.py" "$@"
python3 "$here/fix_lists.py" "$@"
