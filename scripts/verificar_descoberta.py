"""Consulta a descoberta real do Codex via protocolo app-server, sem gerar turnos."""
import json
from pathlib import Path
import queue
import shutil
import subprocess
import threading

root = Path(__file__).resolve().parents[1]
proc = subprocess.Popen([shutil.which('codex'), 'app-server', '--stdio'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding='utf-8')
messages = queue.Queue()
def read():
    for line in proc.stdout:
        messages.put(json.loads(line))
threading.Thread(target=read, daemon=True).start()
def request(i, method, params):
    proc.stdin.write(json.dumps({'id': i, 'method': method, 'params': params})+'\n'); proc.stdin.flush()
    while True:
        result = messages.get(timeout=60)
        if result.get('id') == i:
            if 'error' in result:
                raise RuntimeError(result['error'])
            return result['result']
try:
    request(1, 'initialize', {'clientInfo': {'name': 'animador-validation', 'version': '1.0.0'}})
    proc.stdin.write('{"method":"initialized"}\n'); proc.stdin.flush()
    result = request(2, 'skills/list', {'cwds': [str(root)], 'forceReload': True})
    expected = {p.parent.name for p in (root / '.agents/skills').glob('*/SKILL.md')}
    found = [s for item in result['data'] for s in item['skills'] if s['name'] in expected]
    report = {'expected': sorted(expected), 'found': found, 'errors': [e for item in result['data'] for e in item.get('errors', [])]}
    (root / 'docs/descoberta-codex.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    assert {s['name'] for s in found} == expected, report
    assert all(s.get('enabled', True) for s in found)
    print('Codex descobriu as 11 skills:', ', '.join(sorted(expected)))
finally:
    proc.terminate(); proc.wait(timeout=10)
