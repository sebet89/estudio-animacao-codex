"""Verifica dependências sem ler chaves ou autenticação."""
import importlib.util
import json
import shutil
import subprocess
import sys


def main():
    checks = {m: importlib.util.find_spec(m) is not None for m in ('numpy', 'PIL', 'scipy', 'matplotlib', 'requests', 'yt_dlp', 'faster_whisper', 'edge_tts')}
    checks.update({x: bool(shutil.which(x)) for x in ('ffmpeg', 'ffprobe', 'node', 'npx')})
    if checks['node']:
        checks['node>=22'] = int(subprocess.check_output(['node', '--version'], text=True).lstrip('v').split('.')[0]) >= 22
    print(json.dumps(checks, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
