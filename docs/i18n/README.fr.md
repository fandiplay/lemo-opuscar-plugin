[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · **🇫🇷 FR** · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — Créez des vidéos animées avec Claude

Choisissez le style visuel, racontez votre idée, et Claude crée la vidéo pour vous.

Il y a **99 styles** au choix : dessin d'enfant au crayon de couleur, aquarelle,
peinture à l'huile, bande dessinée, anime des années 80, journal télévisé,
tableau noir, et bien d'autres.

Voyez des exemples de tous les styles ici :
**https://fandiplay.github.io/lemo-opuscar-plugin/**

Sur cette page d'aperçu, la langue de l'interface peut être changée en
**Indonesia / English** avec le bouton de langue en haut de la page.
Vous y trouverez aussi un lien vers ce dépôt GitHub.

> Ce guide concerne **Claude dans le navigateur** (claude.ai). Pas besoin de
> savoir coder, pas besoin d'installer quoi que ce soit sur votre téléphone
> ou votre ordinateur.

---

## Comment l'utiliser (5 étapes)

### Étape 1 — Installez le skill dans Claude (une seule fois)

1. Préparez le fichier du skill : **`lemo-opuscar.skill`** (le fichier partagé
   avec ce guide / par la communauté).
2. Ouvrez **claude.ai**, allez dans **Settings → Capabilities**, et activez
   **Code execution and file creation** (dans la nouvelle interface, cela
   s'appelle **Create and edit files**).
3. Ouvrez **Customize → Skills**, appuyez sur le bouton **+**, choisissez
   **Create skill**, puis **Upload a skill**.
4. Choisissez le fichier `lemo-opuscar.skill`, puis assurez-vous que le skill
   est **activé (ON)**.

C'est fait. Ce skill est maintenant attaché à votre compte Claude.

### Étape 2 — Demandez une vidéo à Claude

Ouvrez une nouvelle conversation et envoyez un message comme celui-ci
(remplacez simplement le contenu) :

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Histoire : Un bébé qui pleure pendant la nuit
Durée : 10 secondes
```

- **Style** = le style visuel. Regardez les styles disponibles sur le lien
  d'aperçu ci-dessus, puis écrivez son nom. Vous hésitez ? Écrivez simplement
  `Style: choisis celui qui convient`.
- **Format** = `9:16` pour une vidéo verticale (TikTok/Reels/Shorts),
  `16:9` pour une vidéo horizontale (YouTube).
- **Histoire** = l'idée de votre vidéo, une seule phrase suffit.
- **Durée** = environ combien de secondes doit durer la vidéo.

### Étape 3 — Claude vous donne le texte de narration

Claude répondra avec le **texte de narration** (les mots qui seront prononcés
dans la vidéo) dans un seul bloc prêt à copier, accompagné d'une description
des scènes.

À ce stade, Claude s'arrête d'abord. C'est normal, ce n'est pas une erreur.

### Étape 4 — Créez la voix de narration (VO)

1. Copiez le texte de narration de Claude.
2. Collez-le dans votre application/site de **synthèse vocale (TTS)** préféré.
3. Générez l'audio, puis téléchargez la voix sous forme de fichier
   **WAV ou MP3**.

Ne modifiez pas le texte en secret. Si vous modifiez le texte dans le TTS,
envoyez ensuite la nouvelle version du texte à Claude.

### Étape 5 — Renvoyez le tout à Claude, recevez votre vidéo

Dans la même conversation :

1. Collez à nouveau le texte de narration.
2. Joignez le fichier vocal (VO) que vous avez téléchargé.
3. Envoyez.

Claude créera les scènes, vous montrera d'abord des **images d'aperçu**
à approuver, puis fera le rendu en un **fichier vidéo MP4** que vous pourrez
télécharger et publier sur TikTok/Reels/YouTube.

Petite remarque : la durée finale de la vidéo suit la longueur de votre voix
VO (plus environ 1 seconde à la fin), elle peut donc différer légèrement de
la durée demandée au départ. C'est normal.

---

## Autres exemples

```text
/lemo-opuscar
Style: impasto
Format: 16:9
Histoire : Une petite ville sous la pluie, puis le soleil se lève
Durée : 20 secondes
```

```text
/lemo-opuscar
Style: choisis celui qui convient
Format: 9:16
Histoire : Pourquoi le ciel est bleu, expliqué à un enfant d'école primaire
Durée : 30 secondes
```

Vous avez déjà votre propre texte de narration et votre propre voix ?
Envoyez les deux dès le premier message, et l'étape de narration sera sautée.

---

## En cas de problème

- **Le skill n'apparaît pas / ne fonctionne pas** — assurez-vous que
  **Code execution** est activé (Étape 1, point 2) et que le skill est **ON**
  dans Customize → Skills. Puis commencez une nouvelle conversation.
- **L'envoi du skill échoue** — assurez-vous que le fichier envoyé est bien
  `lemo-opuscar.skill`, et non un autre fichier. Si vous le téléchargez depuis
  GitHub sous forme de ZIP, le dossier à l'intérieur doit s'appeler
  `lemo-opuscar`.
- **Claude s'arrête après avoir donné la narration** — c'est bien le
  déroulement prévu. Continuez avec les Étapes 4 et 5.
- **Le résultat diffère de l'exemple du style** — certains styles utilisent
  à l'origine des photos/ressources spécifiques, donc le résultat pour votre
  histoire peut être un peu différent. Demandez à Claude de réviser dans la
  même conversation, par exemple : « rends les couleurs plus vives » ou
  « remplace la dernière scène par un bébé qui sourit ».
- **Claude dit qu'il ne peut pas faire le rendu** — demandez le fichier
  `scene.html` et les étapes de rendu en local. N'acceptez pas une vidéo vide.

---

## Licence (important, version courte)

- Les vidéos que **vous créez** avec ce skill vous appartiennent et peuvent
  être utilisées commercialement.
- Ce skill/pack lui-même **ne peut pas être revendu**. Les guides de style
  qu'il contient sont sous licence CC BY-NC 4.0 de Lemo-Opuscar by Lemomo
  (LemoLab). Vous voulez une licence commerciale ? Contactez
  lemomo.studio@gmail.com.
- Détails complets : le fichier `LICENSE` et le dossier `LICENSES/` dans ce dépôt.

Source des styles : [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Packaging du plugin + flux VO : Arfan Arfandi.
