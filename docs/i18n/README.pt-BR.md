[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · **🇧🇷 PT-BR** · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — Crie vídeos animados com o Claude

Escolha o estilo visual, conte sua ideia e o Claude cria o vídeo para você.

São **99 estilos** para escolher: desenho infantil com giz de cera, aquarela,
pintura a óleo, quadrinhos, anime dos anos 80, telejornal, quadro-negro
e muito mais.

Veja exemplos de todos os estilos aqui:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

Nessa página de prévia, o idioma da interface pode ser trocado entre
**Indonesia / English** usando o botão de idioma no topo. Lá também há
um link para este repositório no GitHub.

> Este guia é para o **Claude no navegador** (claude.ai). Você não precisa
> saber programar nem instalar nada no celular/computador.

---

## Como usar (5 passos)

### Passo 1 — Instale a skill no Claude (só uma vez)

1. Prepare o arquivo da skill: **`lemo-opuscar.skill`** (o arquivo
   compartilhado junto com este guia / pela comunidade).
2. Abra o **claude.ai**, entre em **Settings → Capabilities** e ative
   **Code execution and file creation** (na interface nova, o nome é
   **Create and edit files**).
3. Abra **Customize → Skills**, toque no botão **+**, escolha **Create skill**
   e depois **Upload a skill**.
4. Escolha o arquivo `lemo-opuscar.skill` e confirme que a skill está
   **ligada (ON)**.

Pronto. A skill agora fica vinculada à sua conta do Claude.

### Passo 2 — Peça um vídeo ao Claude

Abra uma conversa nova e envie uma mensagem assim (é só trocar o conteúdo):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
História: Um bebê chorando durante a noite
Duração: 10 segundos
```

- **Style** = o estilo visual. Veja as opções de estilo no link de prévia
  acima e escreva o nome dele. Na dúvida? Escreva só
  `Style: escolha um que combine`.
- **Format** = `9:16` para vídeo vertical (TikTok/Reels/Shorts),
  `16:9` para vídeo horizontal (YouTube).
- **História** = a ideia do seu vídeo, uma frase só já basta.
- **Duração** = mais ou menos quantos segundos o vídeo deve ter.

### Passo 3 — O Claude entrega o texto da narração

O Claude vai responder com o **texto da narração** (as palavras que serão
faladas no vídeo) em um único bloco pronto para copiar, junto com uma
descrição das cenas.

Nessa etapa, o Claude para por enquanto. Isso é normal, não é erro.

### Passo 4 — Crie a voz da narração (VO)

1. Copie o texto da narração do Claude.
2. Cole no seu aplicativo/site de **text-to-speech (TTS)** favorito.
3. Gere o áudio e baixe a voz como arquivo **WAV ou MP3**.

Não altere o texto escondido. Se você mudar o texto no TTS, depois envie
a nova versão do texto para o Claude.

### Passo 5 — Envie de volta ao Claude e receba seu vídeo

Na mesma conversa:

1. Cole o texto da narração de novo.
2. Anexe o arquivo de voz (VO) que você baixou.
3. Envie.

O Claude vai criar as cenas, mostrar primeiro **imagens de prévia**
para você aprovar e depois renderizar um **arquivo de vídeo MP4** que você
pode baixar e postar no TikTok/Reels/YouTube.

Observação rápida: a duração final do vídeo acompanha o tamanho da sua voz
VO (mais cerca de 1 segundo no final), então pode ficar um pouco diferente
da duração que você pediu no começo. Isso é normal.

---

## Outros exemplos

```text
/lemo-opuscar
Style: impasto
Format: 16:9
História: Uma cidadezinha debaixo de chuva, depois o sol nasce
Duração: 20 segundos
```

```text
/lemo-opuscar
Style: escolha um que combine
Format: 9:16
História: Por que o céu é azul, explicado para uma criança do ensino fundamental
Duração: 30 segundos
```

Já tem seu próprio texto de narração e sua própria voz? Envie os dois logo
na primeira mensagem, e a etapa da narração será pulada.

---

## Se der problema

- **A skill não aparece / não funciona** — confirme que o **Code execution**
  está ligado (Passo 1, item 2) e que a skill está **ON** em
  Customize → Skills. Depois comece uma conversa nova.
- **O upload da skill falhou** — confirme que o arquivo enviado é o
  `lemo-opuscar.skill`, e não outro arquivo. Se você baixar do GitHub como
  ZIP, a pasta dentro dele precisa se chamar `lemo-opuscar`.
- **O Claude parou depois de entregar a narração** — o fluxo é assim mesmo.
  Continue para os Passos 4 e 5.
- **O resultado ficou diferente do exemplo do estilo** — alguns estilos
  originalmente usam fotos/recursos específicos, então o resultado para a sua
  história pode ficar um pouco diferente. Peça ao Claude para revisar na
  mesma conversa, por exemplo: "deixe as cores mais vivas" ou
  "troque a última cena por um bebê sorrindo".
- **O Claude diz que não consegue renderizar** — peça o arquivo `scene.html`
  e os passos para renderizar localmente. Não aceite um vídeo vazio.

---

## Licença (importante, versão resumida)

- Os vídeos que **você cria** com esta skill são seus e podem ser usados
  comercialmente.
- Esta skill/pacote em si **não pode ser revendida**. Os guias de estilo
  dentro dela são licenciados em CC BY-NC 4.0 pela Lemo-Opuscar by Lemomo
  (LemoLab). Quer uma licença comercial? Fale com lemomo.studio@gmail.com.
- Detalhes completos: o arquivo `LICENSE` e a pasta `LICENSES/` neste
  repositório.

Fonte dos estilos: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Empacotamento do plugin + fluxo de VO: Arfan Arfandi.
