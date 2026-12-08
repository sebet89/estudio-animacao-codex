# Estúdio Animado para OpenAI Codex

Portabilidade do [Estúdio Animado de luizflb](https://github.com/luizflb/estudio-animado), preservando os motores Python, SVG, rig2, GSAP, HyperFrames e FFmpeg. O histórico Git original foi mantido; a base exata está em `docs/upstream-manifest.json`.

**Créditos:** o projeto original é de **[luizflb](https://github.com/luizflb)**. Este repositório, mantido por **[sebet89](https://github.com/sebet89)**, é uma adaptação para o Codex, não uma criação original do Estúdio Animado. Consulte [NOTICE.md](NOTICE.md) para proveniência e direitos.

Peça ao Codex: **“Crie um vídeo vertical completo de 30 segundos sobre [tema], com personagem, narração gratuita, trilha e legendas dinâmicas. Siga até o MP4.”** O Codex faz pesquisa, roteiro, direção, storyboard, criação e revisão dos assets e executa as ferramentas locais. Não é uma nova aplicação web ou desktop; o HTML gerado é somente a cena renderizável do motor original.

## Instalação

Clone esta portabilidade e entre na pasta:

```bash
git clone https://github.com/sebet89/estudio-animacao-codex.git
cd estudio-animacao-codex
```

Requisitos: Codex autenticado com sua conta ChatGPT; Python 3.10+ (3.11/3.12 recomendados para WhisperX opcional), Node.js **22+**, FFmpeg com ffprobe e filtro subtitles/libass. Chrome/Edge serve para inspeções; HyperFrames pode baixar seu Chromium na primeira execução. Internet para instalação, edge-tts, pesquisa, modelos Whisper e CDNs usados pelo motor.

Abra esta pasta no Codex. Windows 10/11 (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File .\instalar.ps1
```

Linux/macOS:

```bash
bash instalar.sh
```

O padrão é **somente este projeto**: `.agents/skills/` e `.animador/` com venv isolado. Não instala programas de sistema nem modifica a configuração global do Codex. Para outro projeto, use `--raiz /caminho/projeto` ou `-Raiz C:\Videos\Projeto`.

Instalação global, disponível em qualquer projeto:

```powershell
powershell -ExecutionPolicy Bypass -File .\instalar.ps1 -Escopo global
```

```bash
bash instalar.sh --escopo global
```

Global usa `~/.agents/skills` e `~/.animador`. Não precisa instalar os dois escopos. O perfil completo é preservado ao reinstalar, incluindo cenários, objetos e personagens personalizados. Scripts e guias são atualizados; mudanças novas em assets do motor devem ser reconciliadas com seu perfil, sem sobrescrevê-lo.

Opções: `-WhisperX` / `--whisperx` instala o transcritor opcional (CUDA depende dos drivers e de um PyTorch compatível, não é forçada). `-SemDependencias` / `--sem-dependencias` copia arquivos para testes, mas não prepara um runtime executável. `python instalar.py --help` funciona em todas as plataformas.

Se faltar software: Windows `winget install Gyan.FFmpeg`, `winget install OpenJS.NodeJS.LTS`, Python em python.org; macOS `brew install python node ffmpeg`; Debian/Ubuntu `sudo apt install python3 python3-venv ffmpeg` e Node 22+ pelo distribuidor oficial. Esses comandos são exemplos, não executados pelo instalador.

## Uso e continuidade

Use `$animador` ou descreva o vídeo em linguagem natural. No seletor do desktop, escolha a skill; CLI/IDE também aceitam `$animador`. Se não aparecer após instalar, reabra o Codex na pasta do projeto. A descoberta usa [Agent Skills oficiais](https://learn.chatgpt.com/docs/build-skills); a orquestração usa [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

| Skill | Função preservada |
|---|---|
| animador | orquestração, status, retomada e aprendizados |
| anim-iniciar | briefing, tendências, vídeo de referência, transcrição e quadros |
| anim-estilo | direção artística e perfil visual |
| anim-personagem | criação/importação, vetorização, rig e consistência |
| anim-roteiro | roteiro por cenas e guia de retenção |
| anim-narracao | edge-tts ou ElevenLabs opcional; tempo por palavra |
| anim-mapa | storyboard, câmera, ações e fichas JSON |
| anim-assets | cenários, objetos, personagens e efeitos |
| anim-animacao | corpo, caminhada, gestos, boca, luz, transições e render |
| anim-sfx | efeitos, trilha, fades e mixagem |
| anim-legendas | legendas dinâmicas, normalização e MP4 horizontal/vertical |

Pedido completo percorre as etapas com revisão interna. Para aprovar uma a uma, peça “modo assistido”. Preferências já fornecidas não são perguntadas novamente. O projeto guarda versões, pendências e decisões em `_CODEX/`; peça “retome o vídeo da pasta X”. Abra a pasta do repositório ou instale as skills na pasta do vídeo/globalmente.

`instalacao.json` na skill animador indica o runtime. Exemplo local Windows:

```powershell
& .\.animador\venv\Scripts\python.exe .\.animador\scripts\estado.py .\demo status
```

Linux/macOS: `.animador/venv/bin/python .animador/scripts/estado.py demo status`.

Projetos antigos: execute `migrar_projeto.py <pasta>` pelo Python do runtime. Copia `_CLAUDE` para `_CODEX`, atualiza referências textuais e preserva o original; não sobrescreve destino existente.

## Custos e limites

Não usa Claude Code, autenticação Anthropic, chave Anthropic ou chave OpenAI. Trabalho intelectual é feito pelo Codex da sessão autenticada, sujeito aos limites da sua assinatura. Nenhuma API paga de vídeo é necessária. Renderização e áudio são processados localmente.

Edge-tts é gratuito, mas usa serviço online da Microsoft: não é síntese offline nem garantia de disponibilidade. Transcrição faster-whisper funciona localmente após baixar o modelo; WhisperX/NVIDIA é opcional. ElevenLabs continua disponível apenas se você escolher e configurar sua própria chave em `.animador/.env`.

Geração de imagem nativa depende das ferramentas expostas na sessão. Quando indisponível, o fluxo original de fornecer imagem feita no ChatGPT continua disponível. Não prometemos todas as ferramentas em toda interface ou uso ilimitado do Plus. SVG programático não precisa de geração de imagens.

Veja `docs/PORTABILIDADE.md` e `docs/VALIDACAO.md` para diferenças, evidências e cobertura real. A demonstração técnica não substitui a direção artística de cada produção.

## Créditos e licenças

Autor e fonte original: **luizflb**, [estudio-animado](https://github.com/luizflb/estudio-animado). No commit importado não existe arquivo LICENSE nem concessão explícita de licença do código. Esta portabilidade não inventa uma licença nem muda a titularidade: consulte `NOTICE.md` antes de redistribuir.

Sons Mixkit mantêm sua Sound Effects Free License; não redistribua arquivos de som isolados. Músicas Kevin MacLeod/incompetech mantêm CC BY 4.0 com crédito obrigatório por faixa. Downloads são opcionais; scripts e listas originais foram preservados. HyperFrames, GSAP e demais dependências mantêm suas próprias licenças. Referências de outros canais servem à pesquisa; não entram como material copiado no vídeo final.

## Demonstração e testes nesta cópia

Vídeo: `demo/_CODEX/final/Estudio-Animado-Codex_v01.mp4` (1080×1920, 12,93 s); prévia leve no mesmo diretório. A pasta demo e os runtimes não são versionados.

```powershell
python -m unittest discover -s tests -v
python scripts/verificar_descoberta.py
python scripts/validar_demo.py
```

Resultados e limites: [docs/VALIDACAO.md](docs/VALIDACAO.md).
