import importlib.util
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'ferramentas/scripts'))
from instalar import install
from migrar_projeto import migrate
import estado


class Portabilidade(unittest.TestCase):
    def test_install_both_scopes_preserve_profile_and_paths(self):
        for scope in ('projeto', 'global'):
            with self.subTest(scope=scope), tempfile.TemporaryDirectory(prefix='anim espaço ') as tmp:
                runtime = install(tmp, scope, False)
                self.assertEqual(len(list((Path(tmp) / '.agents/skills').glob('*/SKILL.md'))), 11)
                custom = runtime / 'perfil/pecas/svg/cenarios.js'
                custom.write_text('personalizado', encoding='utf-8')
                install(tmp, scope, False)
                self.assertEqual(custom.read_text(encoding='utf-8'), 'personalizado')
                script = runtime / 'scripts/caminhos.py'
                spec = importlib.util.spec_from_file_location('installed_paths', script)
                module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
                self.assertEqual(module.animador_home(), runtime)
                self.assertFalse((Path(tmp) / '.claude').exists())

    def test_state_vertical_and_stale_narration(self):
        with tempfile.TemporaryDirectory() as tmp:
            estado.init(tmp, {'fluxo': 'animador', 'formato': 'vertical'})
            data = estado.ler(tmp)
            self.assertEqual(data['formato'], 'vertical')
            self.assertEqual(len(data['etapas']), 10)
            data['narracao'] = {'cenas': {'c01': {'versao': 2}}}
            data['animacao'] = {'narracao_versao': {'c01': 1}}
            self.assertTrue(estado.alertas(data))

    def test_legacy_copy_never_overwrites(self):
        with tempfile.TemporaryDirectory() as tmp:
            legacy = Path(tmp) / '_CLAUDE'; legacy.mkdir()
            original = '{"arquivo": "_CLAUDE/narracao/c01.mp3"}'
            (legacy / 'projeto.json').write_text(original)
            target = migrate(tmp)
            self.assertIn('_CODEX/', (target / 'projeto.json').read_text())
            self.assertEqual((legacy / 'projeto.json').read_text(), original)
            with self.assertRaises(FileExistsError):
                migrate(tmp)

    def test_all_python_compiles(self):
        for p in (ROOT / 'ferramentas/scripts').glob('*.py'):
            compile(p.read_text(encoding='utf-8'), str(p), 'exec')

    def test_skill_resource_references_resolve(self):
        for p in (ROOT / '.agents/skills').glob('*/SKILL.md'):
            text = p.read_text(encoding='utf-8')
            for ref in re.findall(r'`([^`]+\.md)`', text):
                if ref.startswith('../') or ref == 'regras-comuns.md':
                    self.assertTrue((p.parent / ref).is_file(), (p, ref))
            self.assertNotIn('..$animador', text)


if __name__ == '__main__':
    unittest.main()
