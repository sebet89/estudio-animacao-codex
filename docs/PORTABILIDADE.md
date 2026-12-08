# Auditoria e decisões de portabilidade

Base: 62 arquivos, commit c047a9bda9974a4bcf5b50271d29dee7e5fe6c6b, consultado em 08/12/2026. Inventário por arquivo em INVENTARIO.md; hashes em upstream-manifest.json. Todos os scripts, biblioteca SVG, rig, guias e catálogos foram mantidos. As skills foram movidas, não recriadas como outro produto.

## Integração com o agente

| Original | Codex |
|---|---|
| 1 skill raiz + 10 em etapas, instalação ~/.claude/skills | 11 diretórios em .agents/skills, escopo projeto ou usuário |
| /animador e /anim-* | $animador e $anim-* ou seleção/linguagem natural |
| /clear | nova conversa opcional; estado persistente permite retomada |
| instrução para abrir Claude Code | Codex autenticado com conta ChatGPT |
| caminhos ~/.animador fixos | runtime relativo aos scripts ou ANIMADOR_HOME explícito; instalacao.json para o agente |
| _CLAUDE | _CODEX; migração por cópia para preservar projetos existentes |
| skill hyperframes externa ausente | contrato local em animador/references/hyperframes.md |
| aprovação obrigatória a cada etapa | modo assistido preservado; pedido completo encadeia com revisão interna |
| sugestões de modelos | sugestões de capacidade; nenhuma API de troca de modelo inventada |

Não existiam agentes declarados, subagentes executáveis, hooks, allowed-tools, manifestos de permissões ou SDK/API Anthropic na base. Não há equivalentes artificiais a instalar: o Codex lê as skills e usa shell, arquivos, busca e visão disponíveis. AGENTS.md roteia e conserva os padrões de produção. Nenhuma configuração de permissões do usuário é alterada.

## Ferramentas e serviços preservados

Pesquisa: tendencias.py + yt-dlp; roteiro e mapa: Codex e guia roteiro_viral.md; estado: estado.py; narração: narrar_edge.py e narrar.py opcional; transcrição: transcrever_auto.py, faster-whisper CPU ou WhisperX CUDA opcional; quadros/frases: quadros.py e frases.py.

Arte: estilo.js, pessoas_svg_def.js, pessoa_svg.js, rig2.js, gestos.json, seek_fix.js; importação/vetorização: vetorizar_auto.py, rec_vetorizar_cabeca.py, rec_folha_pecas.py. Cenários horizontais e verticais, objetos e efeitos quadro a quadro permanecem.

Animação: motor_cena.py, motor_planos.py, motor_shorts.py. Preservados corpo, poses, gestos, expressões, boca por palavra, caminhada, câmera, luz/noite, partículas, objetos móveis, transições e cenas manuais. Render HyperFrames 0.9.23, GSAP 3.15.0; FFmpeg para concatenação, voz, loudness e exportação. Nenhuma tecnologia substituída.

Som: catálogos e downloads Mixkit/Kevin MacLeod, sons_indice.py, musicas_indice.py, eventos.py, rec_eventos.py, sfx.py, rec_musica.py, rec_mix.py. Mantidos níveis, alinhamento, fades, ducking e créditos. A demo usa áudio procedural para não redistribuir catálogos; ambos os downloads foram testados separadamente com uma amostra.

Legenda: legendas_ass.py, estática ou dinâmica, palavra destacada e zoom; exportar_final.py gera horizontal/vertical e versão leve. tempo30.py mantém 30 fps; pisca.py verifica instabilidade.

## Correções comprovadas por leitura/teste

- baixar_sons.py e baixar_musicas.py tinham strings multilinha inválidas: não compilavam. Corrigidas sem mudar catálogos ou termos.
- Node 18 documentado era insuficiente: engines do HyperFrames 0.9.23 exige >=22.
- estado.py ignorava --formato no fluxo animador: corrigido e testado vertical.
- instalador original preservava somente três arquivos do perfil: agora preserva qualquer personalização.
- PyAV 19.0.2 rejeitou metadata_errors usado pelo faster-whisper 1.2.1. Restrição av>=11,<17 validada com 16.1.0.
- fallback CUDA do faster-whisper cobria só construção do modelo; agora inclui consumo do gerador. --device cpu permite execução explícita; contexto do transcritor automático também é repassado à reserva CPU.
- sfx.py falhava com lista vazia no cálculo min/max: saída vazia agora aceita.

## Limitações e equivalência

O código original não é um compilador autônomo de qualquer ideia: as skills orientam o agente a criar roteiro, desenho e fichas. A portabilidade preserva esse modelo, agora executado pelo Codex. A demo é um teste reprodutível, não um gerador universal de vídeos.

Plus não significa síntese de fala local, todas as ferramentas em todas as interfaces ou acesso ilimitado. Edge-tts usa Microsoft online. CDNs/fontes/primeiro download do navegador exigem rede. Whisper exige download inicial. Imagens podem usar ferramenta nativa quando exposta; caso contrário, o usuário fornece imagem do ChatGPT como no fluxo original. ElevenLabs permanece pago e opcional; não testado com credenciais.

WhisperX não foi instalado nesta máquina; a alternativa CPU foi testada. Nenhuma alegação de testes nativos em Linux/macOS ou Windows 10: instalador compartilhado e wrapper Bash foram verificados no Windows; CI pode completar a matriz. Não existe licença explícita para o código original: ver NOTICE.md.

HyperFrames renderizou mesmo com um erro de lint template_literal_selector e avisos de fromTo/baseline e estrutura aninhada no HTML/rig herdados. O GSAP já recebe immediateRender:false via objeto F; o linter não resolve esse spread. Não foram removidos rigs/efeitos para satisfazer lint. Decodificação, inspeção visual e pisca são verificações separadas; não afirmamos lint limpo.

Documentação oficial consultada: https://learn.chatgpt.com/docs/build-skills.md e https://learn.chatgpt.com/docs/agent-configuration/agents-md.md. As localizações .agents/skills, metadados name/description e AGENTS.md seguem esses contratos. A evidência de descoberta é do próprio app-server instalado, não somente de um validador local.
