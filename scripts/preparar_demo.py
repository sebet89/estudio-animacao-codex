"""Briefing e roteiro de demonstração; usa o fluxo e os motores originais."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
runtime = root / '.animador'
py = runtime / 'venv' / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
project = root / 'demo'
def run(script, *args):
    subprocess.run([str(py), str(runtime / 'scripts' / script), *map(str, args)], check=True)
run('estado.py', project, 'init', '--fluxo', 'animador', '--formato', 'vertical')
c = project / '_CODEX'
(c / 'roteiro').mkdir()
(c / 'briefing.md').write_text('Demonstração fictícia: Da ideia ao movimento. Público: criadores. Vertical 1080x1920, 30 fps, ~15 s. Cartoon SVG original, narrador Antônio, legendas dinâmicas, trilha instrumental e efeitos locais. Duas cenas, mesma personagem; criação integral autorizada. Sem fatos externos a pesquisar.\n', encoding='utf-8')
(c / 'aprendizados.md').write_text('', encoding='utf-8')
(c / 'creditos.md').write_text('Motor e arte-base: luizflb, https://github.com/luizflb/estudio-animado, commit c047a9b. Roteiro, trilha e efeitos de teste gerados localmente nesta portabilidade; voz Microsoft via edge-tts.\n', encoding='utf-8')
script = '''c01 · ~0:00 · parte 1 "Da ideia"
Narração: Uma ideia sai do papel. Ganha voz, personagem e um mundo inteiro para explorar.
Tela: DA IDEIA
Ideia visual: Apresentador caminha na rua comercial, acena e aponta para o título.
Fonte: ficção criada para demonstração técnica

c02 · ~0:08 · parte 2 "Ao movimento"
Narração: Cada palavra vira movimento. E o Estúdio Animado transforma tudo em vídeo, aqui no Codex.
Tela: AO MOVIMENTO
Ideia visual: Mesmo personagem no quarto, comemora; câmera se aproxima e título aparece.
Fonte: demonstração técnica do projeto
'''
p = c / 'roteiro/roteiro_v01.md';p.write_text(script, encoding='utf-8')
run('roteiro_cenas.py', project, p, '--gravar')
profile = runtime / 'perfil'
(profile / 'identidade.md').write_text('Demo: cartoon SVG de contorno escuro, paleta azul e amarelo, detalhes urbanos; fonte Nunito; público criador. Perfil original preservado como base.\n', encoding='utf-8')
(profile / 'estilo-animacao.md').write_text('Gestos após caminhada; planos de 7–9 s; câmera suave, legenda na área inferior segura; cenários verticais nativos.\n', encoding='utf-8')
rig = profile / 'pecas/rig2/pessoas_svg_def.js'
with rig.open('a', encoding='utf-8') as f:
    f.write('\nwindow.RIGS["principal_svg"] = {tipo:"svg", pele:"media", cabelo:{estilo:"curto",cor:"#352721"}, roupa:{tipo:"camiseta",cor:"#247BA0"}, calca:{tipo:"calca",cor:"#29394D"}, sapato:{tipo:"tenis",cor:"#F5C542"}};\n')
for stage in ('iniciar', 'estilo', 'personagem', 'roteiro'):
    run('estado.py', project, '--etapa', stage+'=concluido')
run('narrar_edge.py', project, '--voz', 'pt-BR-AntonioNeural')
run('narracao_juntar.py', project, '--pausa', '0.4', '--pausa-parte', '0.4')
run('estado.py', project, '--etapa', 'narracao=concluido')
