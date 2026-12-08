---
name: animador
description: "Ponto de entrada do Estúdio Animado: faz vídeos todo animados em SVG, com personagem que fala e anda, cenários detalhados, narração, som e legendas. A pessoa escolhe entre um vídeo NOVO (história completa ou só o tema) ou COPIAR um vídeo de outro canal pelo link. Mostra onde o vídeo está e abre a etapa certa. Use em $animador, ao começar ou retomar um vídeo animado, em uma nova conversa, ou quando perguntarem em que pé está."
---

# animador

> Execução Codex: leia `regras-comuns.md`. O modo de produção e os caminhos ali definidos prevalecem sobre os checkpoints abaixo.


Fluxo: anim-iniciar → anim-estilo → anim-personagem → anim-roteiro → anim-narracao → anim-mapa → anim-assets → anim-animacao → anim-sfx → anim-legendas

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão.

## 0. Instalação e resolução de caminhos
Leia `instalacao.json` nesta pasta, quando existir. `runtime` é ANIMADOR_HOME, `source` é o repositório do instalador. Sem arquivo, a raiz do repositório é três níveis acima desta skill; instale com `python instalar.py --escopo projeto` nessa raiz. Para disponibilizar em todos os projetos: `--escopo global`. Instalações e downloads já pedidos pelo usuário estão autorizados; não peça confirmação repetida.
Execute `PY ANIMADOR_HOME/scripts/diagnostico.py`. Se falhar, corrija as dependências apontadas. Não instale nem autentique outros assistentes. WhisperX é opcional; faster-whisper funciona em CPU.

## 1. Começo: novo ou cópia
Se não existe `_CODEX/projeto.json` na pasta atual:
- Se a pasta já tem outro projeto, peça para abrir o Codex numa pasta vazia, com o nome do vídeo.
- Pergunte (com botões, se der): **"Vamos fazer um vídeo novo ou copiar um vídeo que você já viu?"**
  - **Vídeo novo** → pergunte: "Você já tem a história completa ou quer que eu crie a partir de um tema?"
    - **História completa:** peça para colar o texto ou o prompt inteiro (pode ser um arquivo).
    - **Só o tema:** peça o tema principal e o estilo do conteúdo (ex.: "POV engraçado", "curiosidade com suspense", "história emocionante", "infantil"), o público e a duração alvo (Short de 30–60 s, médio de 3–6 min, longo de 8–15 min).
  - **Copiar um vídeo** → peça o link (YouTube ou outro site que o yt-dlp abre) e o que mudar (ângulo, público, duração).
- Depois, abra a `anim-iniciar` com o modo e as respostas.

## 2. Status
Se o projeto existe: rode `PY <ANIMADOR_HOME>/scripts/estado.py <pasta> status` e mostre, curto:
- o modo (novo ou cópia) e o título;
- as etapas e o que já foi feito por trecho;
- pendências, alertas e quantos aprendizados estão anotados.

## 3. Próximo passo
No modo assistido, diga a próxima etapa e aguarde aprovação. No pedido completo, abra a skill e prossiga.
- Etapa aguardando revisão: continuar nela, nunca pular.
- Alerta de algo desatualizado: mostrar primeiro e esperar a decisão.
- Etapa `aguardando_pessoa`: lembrar o que falta.
- `estilo` e `personagem` já feitos no canal (existem em `<ANIMADOR_HOME>/perfil/`): marcar `nao_precisa`, mostrar numa linha o que vai ser usado e perguntar se quer trocar.

## 4. Execução por etapa
Carregue e execute cada etapa na ordem. No modo completo, encadeie; no assistido, aguarde a revisão. Uma nova conversa é opcional e nunca iniciada automaticamente. Não troque de modelo por conta própria; sugestões de capacidade:

| Etapa | Modelo |
|---|---|
| animador, iniciar, assets, legendas | o mais leve que funcione bem |
| narracao, sfx | intermediário |
| estilo, personagem, roteiro, mapa, animacao | o mais capaz |

## $animador aprendizados
Leia as linhas `- [ ]` do caderno, proponha onde cada uma entra (gosto → `<ANIMADOR_HOME>/perfil/`; ofício → a skill da etapa; geral → `regras-comuns.md`), a pessoa filtra, grave só o aprovado e marque cada linha.

## Regras
- Não editar vídeo nem rodar scripts de etapa aqui: isso é das skills de cada etapa (salvo o instalador e os downloads, com o "sim").
- Nunca mover, renomear ou apagar arquivos do projeto.
