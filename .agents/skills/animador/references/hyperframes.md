# Contrato de render preservado
O motor original usa hyperframes@0.9.23, GSAP 3.15.0 e SVG. Node >=22. Sem API de vídeo.
Leia ANIMADOR_HOME/perfil/pecas/MOTOR.md e os cabeçalhos de motor_planos.py e motor_shorts.py para o esquema ampliado. Não troque de motor.
Gere ficha com duração arredondada a 30 fps e áudio/tempos absolutos. Vertical nativo: `mundo: vertical`, cenários como ruaComercioV e quartoV, coordenadas 1080x1920; use motor_shorts.py.
HTML: root com data-composition-id, data-duration, data-width e data-height; GSAP pausado registrado em window.__timelines.main, envolvido em Seguro(tl), seek_fix.js. Não use relógio real, aleatoriedade sem semente nem CSS animation para movimento renderizado.
Comandos na pasta gerada: `npx --yes hyperframes@0.9.23 --help`, `snapshot --help`, `render --help`. Verifique opções nessa versão, não invente flags. O script motor_* --render --previa cria versões, registra frames no estado e executa pisca.py.
Capture momentos relevantes e veja as imagens; execute pisca.py, investigue alertas; decodifique MP4 inteiro com ffmpeg e confira 30 fps, dimensões e áudio com ffprobe. A primeira execução baixa o pacote e o navegador; CDNs de GSAP/fontes também exigem rede. Isso não usa créditos de geração de vídeo.
Legendas verticais: legendas_ass.py --largura 1080 --altura 1920 --y 1600 --dinamica. Para palavra fixa com zoom, use --destaque e --arquivo_fonte apontando para a mesma fonte disponível ao libass.
