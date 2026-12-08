"""Verificação objetiva da mídia exportada, sem dependências Python extras."""
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
video = root / 'demo/_CODEX/final/Estudio-Animado-Codex_v01.mp4'
probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video)], text=True))
v = next(s for s in probe['streams'] if s['codec_type'] == 'video')
a = next(s for s in probe['streams'] if s['codec_type'] == 'audio')
assert (v['width'], v['height'], v['r_frame_rate']) == (1080, 1920, '30/1')
assert v['codec_name'] == 'h264' and a['codec_name'] == 'aac'
assert abs(float(v['duration']) - float(a['duration'])) < 0.1
decode = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(video), '-f', 'null', '-'], capture_output=True, text=True, check=True)
assert not decode.stderr.strip(), decode.stderr
level = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(video), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, check=True)
summary = level.stderr[level.stderr.rfind('Summary:'):]
report = {'video': str(video.relative_to(root)), 'width': v['width'], 'height': v['height'], 'fps': v['r_frame_rate'],
          'duration': probe['format']['duration'], 'video_frames': v['nb_frames'], 'size': probe['format']['size'],
          'video_codec': v['codec_name'], 'audio_codec': a['codec_name'], 'decode_errors': 0, 'audio_measurement': summary.strip()}
(root / 'docs/demo-validacao.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
