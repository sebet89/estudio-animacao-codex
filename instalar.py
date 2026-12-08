"""Instalador comum Windows 10/11, Linux e macOS, sem alterar a configuração Codex."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent


def install(base, scope, dependencies=True, whisperx=False):
    base = Path(base).expanduser().resolve()
    runtime = base / '.animador'
    skills = base / '.agents' / 'skills'
    for folder in ('scripts', 'guias', 'perfil'):
        for src in (SOURCE / 'ferramentas' / folder).rglob('*'):
            if not src.is_file() or '__pycache__' in src.parts:
                continue
            dst = runtime / src.relative_to(SOURCE / 'ferramentas')
            # Every profile asset may have been customized, not just three files.
            if folder == 'perfil' and dst.exists():
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    for folder in ('sons', 'musicas', 'perfil/referencias', 'perfil/analises', 'perfil/personagem', 'perfil/biblioteca'):
        (runtime / folder).mkdir(parents=True, exist_ok=True)
    env_file = runtime / '.env'
    if not env_file.exists():
        env_file.write_text('# Opcional: ELEVENLABS_API_KEY=...\n', encoding='utf-8')
    for src in (SOURCE / '.agents/skills').iterdir():
        if not src.is_dir():
            continue
        dst = skills / src.name
        if src.resolve() != dst.resolve():
            shutil.copytree(src, dst, dirs_exist_ok=True)
    config = {'runtime': str(runtime), 'source': str(SOURCE), 'scope': scope}
    (skills / 'animador/instalacao.json').write_text(json.dumps(config, indent=2), encoding='utf-8')
    py = runtime / 'venv' / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
    if dependencies:
        if not py.exists():
            subprocess.run([sys.executable, '-m', 'venv', str(runtime / 'venv')], check=True)
        subprocess.run([str(py), '-m', 'pip', 'install', '-r', str(SOURCE / 'ferramentas/requirements.txt')], check=True)
        if whisperx:
            subprocess.run([str(py), '-m', 'pip', 'install', 'whisperx'], check=True)
        subprocess.run([str(py), str(runtime / 'scripts/diagnostico.py')], check=True)
    print(json.dumps(config, ensure_ascii=False))
    return runtime


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--escopo', choices=['projeto', 'global'], default='projeto')
    ap.add_argument('--raiz', type=Path)
    ap.add_argument('--sem-dependencias', action='store_true')
    ap.add_argument('--whisperx', action='store_true')
    a = ap.parse_args()
    if sys.version_info < (3, 10):
        ap.error('Python 3.10+ necessário')
    install(a.raiz or (Path.home() if a.escopo == 'global' else SOURCE), a.escopo, not a.sem_dependencias, a.whisperx)
