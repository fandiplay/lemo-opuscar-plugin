# lemo-opuscar-plugin

Plugin/skill untuk membuat film pendek **full-code** dalam salah satu dari **99 style
film [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)** — impasto, watercolor,
crayon picture book, ukiyo-e, risograph, art deco, satellite briefing, dan lainnya.

Setiap style dikemas sebagai satu file HTML mandiri di `styles/<slug>.html`: demo asli
digabung, relasi antar-file demo tetap hidup lewat peta file tertanam, dan style guide
tertanam sebagai komentar di kepala file. Three.js asli (rev 170) sudah vendored di
`engine/`. **Tanpa `node_modules`, tanpa `npm install`, tanpa TTS bawaan.**

Preview katalog: https://fandiplay.github.io/lemo-opuscar-plugin/
(video demo resmi Lemo-Opuscar, CC BY 4.0 — bukan render live, jadi ringan di HP).

## Cara pakai

### 1. Pasang plugin/skill-nya

- **Claude (chat):** unduh paket `.skill` dari rilis/berkas yang dibagikan, lalu upload
  sebagai skill. Setelah aktif, panggil dengan `/lemo-opuscar`.
- **Coding agent (Claude Code dan sejenisnya):** clone repo ini, buka foldernya sebagai
  workspace, lalu beri brief seperti contoh di bawah. Agent membaca `SKILL.md` di root
  sebagai protokol kerja plugin ini.

```bash
git clone https://github.com/fandiplay/lemo-opuscar-plugin.git
cd lemo-opuscar-plugin
python3 scripts/verify.py   # cek paket: 99 style, di bawah 200 file, tanpa node_modules
```

### 2. Kirim brief

Format yang paling jelas:

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Cerita: Bayi yang lagi menangis di malam hari
Durasi: 10 detik
```

- `Style` boleh nama slug (`crayon-book`), nama Inggris (*Crayon Picture Book*), atau
  minta dipilihkan. Katalog lengkap + kategori ada di `styles/INDEX.md`.
- `Format`: `9:16` (vertikal) atau `16:9` (horizontal).
- `Durasi` adalah target narasi. Durasi final mengikuti VO kamu + sekitar 1 detik ekor.

### 3. Tahap narasi — agent berhenti di sini

Agent menulis **teks narasi final saja** dalam satu blok polos siap copy, plus estimasi
durasi (sekitar 2,5 kata/detik) dan storyboard singkat di luar blok. Agent **tidak**
langsung membuat scene atau render pada tahap ini.

### 4. Buat VO di TTS eksternal

Copy blok narasi apa adanya ke TTS pilihanmu, generate **WAV/MP3**. Jangan mengubah teks
diam-diam — kalau teks diubah, teks yang kamu kirim balik yang dianggap benar.

### 5. Kembali dengan narasi + VO

Tempel lagi teks narasi yang sama dan lampirkan file VO-nya. Setelah itu agent:

1. Mengecek VO tidak senyap/rusak dan melaporkan durasi aslinya.
2. Menyelaraskan baris narasi ke VO secara offline (`scripts/align_vo.py`).
3. Membaca style guide + demo tertanam di `styles/<slug>.html`, lalu menulis scene baru
   untuk ceritamu (bukan menyalin cerita demo).
4. Menunjukkan **stills preview** (awal/tengah/akhir) untuk persetujuanmu.
5. Setelah disetujui, render MP4 dan menyerahkan bukti `ffprobe`
   (codec, resolusi, fps, durasi, audio ada dan tidak senyap).

Kalau kamu sudah punya narasi + VO sejak awal, kirim keduanya bersama brief —
tahap narasi dilewati.

## Render lokal (opsional)

Render membutuhkan Python 3, Playwright Chromium, dan ffmpeg:

```bash
python3 scripts/align_vo.py inputs/voice.wav inputs/narasi.txt -o timing.json
python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.wav --aspect 9:16
```

Kontrak scene: `window.render(t)` (atau `window.seekTo(t)`), `window.READY`,
`window.DUR`. Visual harus fungsi murni dari `t` (deterministik, tanpa
`Math.random`/`Date.now` untuk gerak utama).

## Struktur repo

```text
SKILL.md            protokol plugin (dibaca agent saat /lemo-opuscar dipanggil)
styles/INDEX.md     katalog 99 style + kategori
styles/<slug>.html  satu style = satu file HTML (demo + style guide tertanam)
engine/             Three.js rev 170 vendored + addons yang dipakai
core/               core library yang dipakai demo
scripts/            align_vo.py, render.py, verify.py
index.html          preview katalog (video demo resmi, bukan bagian skill)
LICENSE, LICENSES/  lisensi — baca sebelum memakai/menjual
```

## Keterbatasan jujur

- Font dan sebagian aset biner demo tidak ditanam; fallback font sistem dipakai.
  Style yang bergantung pada foto/model eksternal bisa tampil beda atau kosong
  sebagai demo HTML, walau style guide + teknik kodenya tetap bisa dipelajari agent.
  Pengecualian: Archive Light Table teksturnya ditanam (versi ringan dari scan
  public-domain Library of Congress + telegram Wikimedia Commons, kredit tertanam
  di `styles/archive-lighttable.html`).
- Beberapa style berat saat dibuka langsung sebagai HTML (mis. impasto membangun
  banyak plate lukisan sebelum frame pertama). Untuk melihat contohnya, pakai
  preview katalog yang memutar video demo resmi.
- Dua style (`firefly-pointillism`, `oscilloscope-math`) demo aslinya dirender
  Python, bukan HTML; file HTML-nya berisi style guide saja.
- Kalau sandbox agent tidak punya Python Playwright/Chromium/ffmpeg, agent harus
  mengaku jujur dan menyerahkan `scene.html` + langkah render lokal — bukan
  pura-pura MP4 jadi.

## Lisensi — baca sebelum jual

Lemo-Opuscar by Lemomo (LemoLab), https://github.com/lemomo-ai/lemo-opuscar.
Perubahan oleh Arfan Arfandi: pengemasan plugin, penggabungan demo jadi satu HTML,
driver render Python, workflow VO eksternal. Detail di `LICENSE` + `LICENSES/`:

- Kode: MIT.
- Docs/style guide (termasuk yang tertanam di HTML): **CC BY-NC 4.0 — TIDAK boleh
  dijual** atau dipakai komersial di luar membuat film sendiri. Lisensi komersial:
  lemomo.studio@gmail.com.
- Poster/film demo: CC BY 4.0. Pengecualian: karakter Clawd (milik Anthropic),
  trademark pihak ketiga, 6 voice track TTS tertentu — tidak terlisensi di sini.
- Film yang kamu buat pakai library ini milikmu, boleh komersial, tanpa kredit wajib.
