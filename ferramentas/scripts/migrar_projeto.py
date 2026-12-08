"""Copia metadados legados para _CODEX, sem alterar o projeto original."""
import argparse
import json
import shutil
from pathlib import Path


def migrate(project):
    project = Path(project).resolve()
    src, dst = project / '_CLAUDE', project / '_CODEX'
    if not (src / 'projeto.json').is_file():
        raise ValueError('Projeto legado não encontrado')
    if dst.exists():
        raise FileExistsError('Destino já existe; não sobrescrevo')
    json.loads((src / 'projeto.json').read_text(encoding='utf-8-sig'))
    shutil.copytree(src, dst)
    for p in dst.rglob('*'):
        if p.is_file() and p.suffix in ('.json', '.md', '.html', '.txt', '.ass'):
            p.write_text(p.read_text(encoding='utf-8-sig').replace('_CLAUDE', '_CODEX'), encoding='utf-8')
    return dst


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('pasta')
    print(migrate(ap.parse_args().pasta))
