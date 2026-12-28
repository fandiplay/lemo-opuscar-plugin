[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · **🇪🇸 ES**

# Lemo-Opuscar — Crea videos animados con Claude

Elige el estilo visual, cuenta tu idea y Claude crea el video por ti.

Hay **99 estilos** para elegir: dibujo infantil con crayones, acuarela,
pintura al óleo, cómic, anime de los 80, noticiero de TV, pizarra
y muchos más.

Mira ejemplos de todos los estilos aquí:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

En esa página de vista previa, el idioma de la interfaz se puede cambiar a
**Indonesia / English** con el botón de idioma de la parte superior.
Allí también hay un enlace a este repositorio de GitHub.

> Esta guía es para **Claude en el navegador** (claude.ai). No necesitas
> saber programar ni instalar nada en tu teléfono/computadora.

---

## Cómo usarlo (5 pasos)

### Paso 1 — Instala la skill en Claude (solo una vez)

1. Prepara el archivo de la skill: **`lemo-opuscar.skill`** (el archivo
   compartido junto con esta guía / por la comunidad).
2. Abre **claude.ai**, entra en **Settings → Capabilities** y activa
   **Code execution and file creation** (en la interfaz nueva se llama
   **Create and edit files**).
3. Abre **Customize → Skills**, toca el botón **+**, elige **Create skill**
   y luego **Upload a skill**.
4. Elige el archivo `lemo-opuscar.skill` y asegúrate de que la skill esté
   **activada (ON)**.

Listo. La skill ahora queda vinculada a tu cuenta de Claude.

### Paso 2 — Pide un video a Claude

Abre un chat nuevo y envía un mensaje como este (solo cambia el contenido):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Historia: Un bebé que llora durante la noche
Duración: 10 segundos
```

- **Style** = el estilo visual. Mira las opciones de estilo en el enlace de
  vista previa de arriba y escribe su nombre. ¿No sabes cuál? Escribe solo
  `Style: elige el que encaje`.
- **Format** = `9:16` para video vertical (TikTok/Reels/Shorts),
  `16:9` para video horizontal (YouTube).
- **Historia** = la idea de tu video, una sola frase basta.
- **Duración** = más o menos cuántos segundos debe durar el video.

### Paso 3 — Claude te da el texto de narración

Claude responderá con el **texto de narración** (las palabras que se dirán
en el video) en un solo bloque listo para copiar, junto con una descripción
de las escenas.

En esta etapa, Claude se detiene primero. Es normal, no es un error.

### Paso 4 — Crea la voz de narración (VO)

1. Copia el texto de narración de Claude.
2. Pégalo en tu aplicación/web de **texto a voz (TTS)** favorita.
3. Genera el audio y descarga la voz como archivo **WAV o MP3**.

No cambies el texto a escondidas. Si cambias el texto en el TTS, después
envía la nueva versión del texto a Claude.

### Paso 5 — Envíalo de vuelta a Claude y recibe tu video

En el mismo chat:

1. Pega otra vez el texto de narración.
2. Adjunta el archivo de voz (VO) que descargaste.
3. Envía.

Claude creará las escenas, te mostrará primero **imágenes de ejemplo
(vista previa)** para que las apruebes y luego lo renderizará como un
**archivo de video MP4** que puedes descargar y subir a TikTok/Reels/YouTube.

Nota pequeña: la duración final del video sigue la longitud de tu voz VO
(más aproximadamente 1 segundo al final), así que puede diferir un poco de
la duración que pediste al principio. Es normal.

---

## Otros ejemplos

```text
/lemo-opuscar
Style: impasto
Format: 16:9
Historia: Una ciudad pequeña bajo la lluvia, luego sale el sol
Duración: 20 segundos
```

```text
/lemo-opuscar
Style: elige el que encaje
Format: 9:16
Historia: Por qué el cielo es azul, explicado para un niño de primaria
Duración: 30 segundos
```

¿Ya tienes tu propio texto de narración y tu propia voz? Envía ambos en el
primer mensaje y se saltará la etapa de narración.

---

## Si algo sale mal

- **La skill no aparece / no funciona** — asegúrate de que **Code execution**
  esté activado (Paso 1, punto 2) y de que la skill esté **ON** en
  Customize → Skills. Luego empieza un chat nuevo.
- **La subida de la skill falló** — asegúrate de que el archivo subido sea
  `lemo-opuscar.skill` y no otro archivo. Si lo descargas de GitHub como ZIP,
  la carpeta dentro debe llamarse `lemo-opuscar`.
- **Claude se detuvo después de dar la narración** — así es el flujo.
  Continúa con los Pasos 4 y 5.
- **El resultado es distinto al ejemplo del estilo** — algunos estilos usan
  originalmente fotos/recursos específicos, así que el resultado para tu
  historia puede ser un poco diferente. Pide a Claude que lo revise en el
  mismo chat, por ejemplo: "haz los colores más vivos" o
  "cambia la última escena por un bebé sonriendo".
- **Claude dice que no puede renderizar** — pide el archivo `scene.html` y
  los pasos para renderizar localmente. No aceptes un video vacío.

---

## Licencia (importante, versión corta)

- Los videos que **tú creas** con esta skill son tuyos y pueden usarse
  comercialmente.
- Esta skill/paquete en sí **no puede revenderse**. Las guías de estilo que
  contiene están licenciadas en CC BY-NC 4.0 por Lemo-Opuscar by Lemomo
  (LemoLab). ¿Quieres una licencia comercial? Escribe a lemomo.studio@gmail.com.
- Detalles completos: el archivo `LICENSE` y la carpeta `LICENSES/` en este
  repositorio.

Fuente de los estilos: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Empaquetado del plugin + flujo de VO: Arfan Arfandi.
