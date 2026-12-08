# Validação executada — 08/12/2026

Ambiente real: Windows deste computador, Python 3.13, Node 26.1.0, Codex CLI 0.174.0-alpha.17, HyperFrames 0.9.23. Dependências exatas em dependencias-windows.txt. Não foram usadas chaves de IA nem APIs de geração de vídeo.

## 1. Instalação das skills

Instalação completa local em `.animador` concluída. Dois escopos testados em diretórios temporários, incluindo espaços e acentos, reinstalação e preservação de cenário personalizado. Wrapper PowerShell executado com -Raiz; wrapper Bash executado com Git Bash e --raiz. Os dois retornaram sucesso. Cinco testes unitários passaram (instalação/preservação, estado/obsolescência, migração sem sobrescrita, compilação, referências de recursos).

Comando: `python -m unittest discover -s tests -v`.

## 2. Descoberta e execução no Codex

O protocolo nativo do Codex app-server retornou as **11 skills habilitadas**, escopo repo, com nome, descrição e caminho. Evidência: descoberta-codex.json; reprodução: `python scripts/verificar_descoberta.py`. As 11 também passaram no quick_validate.py oficial da skill-creator.

Nesta sessão o fluxo das dez etapas foi executado, com criação de briefing/estilo/personagem/roteiro/mapa e execução dos scripts de narração, render, som e exportação. O orquestrador foi exercitado com retomada pelo estado. Isso não é um benchmark independente de seleção implícita por 11 prompts diferentes; não se afirma acerto universal de roteamento do modelo.

## 3. Scripts e dependências

Todos os scripts Python compilaram; todos os JS originais passaram em `node --check`. `pip check`: sem dependências quebradas. Diagnóstico: oito módulos Python, FFmpeg, ffprobe, Node e npx encontrados. PyAV foi restringido após falha real de compatibilidade; transcrição faster-whisper tiny CPU produziu 14 palavras em português a partir do áudio da cena 1.

Pesquisa real de tendências via yt-dlp produziu resultados (demo/_CODEX/roteiro/tendencias-teste.md). Downloads reais de uma amostra Mixkit e Airport Lounge de Kevin MacLeod, com índices, concluíram. Esses arquivos não entram no vídeo de demonstração nem no Git. Catálogos completos não foram baixados.

## 4. Fluxo de produção

Demo fictícia “Da ideia ao movimento”, duas cenas: rua comercial e quarto. Perfil SVG, mesmo personagem em ambas, caminhada, gestos, expressão, sincronização labial por palavra, câmera e luz; voz pt-BR-AntonioNeural via edge-tts. Mapa/fichas e projeto HyperFrames editáveis preservados. SFX e trilha instrumental gerados como PCM local e processados pelos scripts originais de índice, alinhamento, música e mixagem. Legendas dinâmicas em ASS e exportação via FFmpeg.

Há um aviso de reutilização do mesmo pop em 5,8 segundos: escolha intencional da demo para sinalizar os dois títulos. Não é falha de mixagem; produções podem escolher variações do catálogo. A música ficou 20,1 dB abaixo da voz antes da normalização final.

Scripts de reprodução: `scripts/preparar_demo.py` (exige demo ainda não inicializada) e `scripts/renderizar_demo.py` (retoma renders já registrados). Use o Python do runtime. A preparação escreve um perfil de demonstração no runtime local; não execute sobre um perfil pessoal sem usar instalação isolada. O renderizador pode ser iniciado pelo Python do sistema e relança no venv.

## 5. MP4 vertical

Arquivo: `demo/_CODEX/final/Estudio-Animado-Codex_v01.mp4`, 1080 × 1920, 30 fps, H.264 + AAC, 12,933 s, 6.891.944 bytes. Versão leve: `_v01_leve.mp4`, 720 × 1280. Loudness integrado medido: **-14,0 LUFS**, pico: **-1,0 dBFS**. Decodificação integral: **zero erros**. Áudio e vídeo diferem em 33 ms, um frame; `-shortest` no exportador original produz 387 frames finais a partir dos 388 frames das cenas, diferença temporal de um frame (não foi feita avaliação auditiva humana).

`python scripts/validar_demo.py` verifica dimensões, fps, codecs, diferença de duração e decodificação e mede áudio. Evidências: demo-ffprobe.json e demo-validacao.json. Folha de contato: demo/contato-final.jpg, inspecionada nesta sessão; personagem, cenário, título e legenda legíveis e dentro do quadro. Quadro adicional aos 2 s confirma gesto e boca aberta. Não houve avaliação humana da pronúncia.

pisca.py: **zero suspeitos em duas cenas** (175 e 213 frames). Smoke tests adicionais: motor_cena horizontal de 1 s e motor_planos de 1,5 s com transição chicote, ambos renderizados em demo/renders. Os renders não exigiram login HeyGen. HyperFrames mantém telemetria própria conforme aviso do CLI, não alterada pela instalação.

## 6. Independência do Claude

Nenhuma chamada, binário, SDK ou autenticação Anthropic. Ocorrências restantes de `_CLAUDE` são somente migração, testes e documentação de legado. Trabalho criativo foi realizado no Codex; geração e exportação locais. ElevenLabs não foi acionado.

## 7. Limitações sem equivalência direta e cobertura

Linux, macOS e Windows 10 não foram executados como sistemas nativos; há instalador Python compartilhado e wrappers verificados, não certificação dessas plataformas. WhisperX/CUDA, ElevenLabs pago, clonagem de voz, todas as variantes do rig e vetorização de fotos reais não foram testados ponta a ponta. Código e instruções foram preservados. Geração de imagem por ferramenta nativa depende da sessão e tem alternativa manual documentada.

Lint HyperFrames continua com alertas herdados: template_literal_selector, spreads de immediateRender e estrutura de composição. O render efetivo passou; não se afirma lint limpo. Documentação técnica e licenciamento em PORTABILIDADE.md e NOTICE.md. Limitações de rede do YouTube, Microsoft e catálogos não são removidas pela portabilidade.

## 8. Instruções atualizadas

README.md contém requisitos corrigidos, instalação local/global em três famílias de sistema, uso por linguagem natural/$animador, modo completo/assistido, estado, migração, custos, serviços opcionais, licença e créditos. AGENTS.md e regras comuns contêm a orquestração efetiva. Nenhuma aplicação web/desktop foi criada.
