"""Exercita mapa, motores SVG, SFX, música, mixagem, legendas e exportação."""
import json
import math
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
runtime = root / '.animador'
sys.path.insert(0, str(runtime / 'scripts'))
import estado
from tempo30 import frames, segundos
project = root / 'demo'; c = project / '_CODEX'
py = runtime / 'venv' / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python')
if Path(sys.executable).resolve() != py.resolve():
    sys.exit(subprocess.call([str(py), __file__]))
def run(script, *args):
    subprocess.run([str(py), str(runtime / 'scripts' / script), *map(str, args)], check=True)
def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

pj = estado.ler(project)
comp = pj['narracao']['completa']['cenas']
maps = []
for i, (cid, narr) in enumerate(pj['narracao']['cenas'].items()):
    duration = segundos(comp[cid]['fim_f'] - comp[cid]['ini_f']) if 'fim_f' in comp[cid] else round(comp[cid]['fim'] - comp[cid]['ini'], 3)
    # Match the narration master clock including pauses, not an independent estimate.
    duration = segundos(frames(duration) + frames(comp[cid].get('pausa_depois', 0)))
    actor = {'id': 'apresentador', 'rig': 'principal', 'x': 370, 'pes': 1390, 'escala': 0.65, 'fala': True,
             'acoes': [{'t': 0, 'piscar': True}, {'t': 0.15, 'andar_ate': 480, 'dur': 0.7},
                       {'t': 1.1, 'gesto': 'acenar' if i == 0 else 'comemorar', 'lado': 'd', 'dur': 1.1},
                       {'t': 3, 'expressao': 'feliz'}, {'t': 3.2, 'gesto': 'apontar', 'lado': 'e', 'dur': 1.3}]}
    ficha = {'id': cid, 'duracao': duration, 'mundo': 'vertical', 'workers': 1,
             'audio': str(project / narr['audio']), 'palavras': str(project / narr['tempos']),
             'planos': [{'t': 0, 'cenario': {'tipo': 'ruaComercioV' if i == 0 else 'quartoV'},
                         'camera': [{'t': 0, 'zoom': 1, 'x': 540, 'y': 960}, {'t': duration, 'zoom': 1.06, 'x': 540, 'y': 960}],
                         'atores': [actor]}],
             'textos': [{'t': 0.4, 'texto': 'DA IDEIA' if i == 0 else 'AO MOVIMENTO', 'x': 540, 'y': 280, 'tam': 88, 'ate': duration - 0.2}]}
    path = c / 'mapa/fichas' / (cid+'.json'); dump(path, ficha); maps.append(ficha)
    scene = c / 'animacao' / cid
    if cid not in pj.get('animacao', {}).get('cenas', {}):
        run('motor_shorts.py', path, scene, '--render', '--previa')
    dump(scene / ('eventos_'+cid+'.json'), {'cena': cid, 'eventos': [{'t': 0.4, 'tipo': 'pop', 'forca': 'leve', 'desc': 'entrada do título'}]})
(c / 'mapa/mapa_v01.md').write_text('\n'.join(f"{f['id']}: {f['duracao']:.3f}s; {f['planos'][0]['cenario']['tipo']}; caminhada, gesto e fala; título aos 0,4s. Corte para próxima cena; última cena termina com pose feliz." for f in maps), encoding='utf-8')
for stage in ('mapa', 'assets', 'animacao'):
    run('estado.py', project, '--etapa', stage+'=concluido')
run('rec_eventos.py', project)

# Original local PCM for the demo: no external music licenses or paid generation.
import numpy as np
from rec_musica import gravar, SR
total = sum(f['duracao'] for f in maps)
t = np.arange(int((total+3)*SR)) / SR
music = sum(np.sin(2*np.pi*f*t) for f in (130.81, 164.81, 196.0)) / 3
music *= .12 * (.65+.35*np.sin(2*np.pi*.25*t)**2)
music *= np.minimum(t/1.5, 1) * np.minimum((t[-1]-t)/1.5, 1)
mus = runtime / 'musicas/demo'; mus.mkdir(exist_ok=True)
gravar(np.column_stack([music, music]), str(mus/'Ideia.wav'))
t = np.arange(int(.35*SR))/SR
pop = .5*np.sin(2*np.pi*(700*t-600*t*t))*np.exp(-t*20)
sons = runtime / 'sons/pop'; sons.mkdir(exist_ok=True)
gravar(np.column_stack([pop,pop]), str(sons/'demo.wav'))
run('sons_indice.py')
plan = [[f"{f['id']} pop", comp[f['id']]['ini']+.4, 'inicio', 'pop/demo.wav', 'principal', 0] for f in maps]
dump(c/'sfx/rascunho_v01.json', plan)
run('sfx.py', project, c/'sfx/rascunho_v01.json', '--fim', total)
dump(c/'sfx/musica_v01.json', {'distancia_db': 20, 'respiro_db': 3, 'denso_db': 2, 'fade': 1.5, 'trechos': [{'id': 'mu01','faixa':'demo/Ideia.wav','ini':0,'fim':total}]})
run('rec_musica.py', project, c/'sfx/musica_v01.json')
run('rec_mix.py', project, c/'sfx/sons_v01.json', c/'sfx/musica_clipes_v01.json', c/'sfx/mix_sfx_v01.wav')
run('estado.py', project, '--etapa', 'sfx=concluido')
run('legendas_ass.py', project, '--largura', 1080, '--altura', 1920, '--y', 1640, '--tam', 68, '--dinamica', '--maiusculas')
subtitle = sorted((c/'legendas').glob('*.ass'))[-1]
run('exportar_final.py', project, '--titulo', 'Estudio-Animado-Codex', '--legendas', subtitle)
run('estado.py', project, '--etapa', 'legendas=concluido')
