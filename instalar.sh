#!/usr/bin/env bash
set -euo pipefail
PAC="$(cd "$(dirname "$0")" && pwd)"
if command -v python3 >/dev/null 2>&1 && python3 -c 'import sys; sys.exit(sys.version_info < (3,10))' 2>/dev/null; then PY=python3
elif command -v python >/dev/null 2>&1 && python -c 'import sys; sys.exit(sys.version_info < (3,10))' 2>/dev/null; then PY=python
else echo "Instale Python 3.10+" >&2; exit 1; fi
exec "$PY" "$PAC/instalar.py" "$@"
