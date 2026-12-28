---
name: lemo-opuscar
description: Buat film pendek full-code dalam salah satu dari 99 style Lemo-Opuscar (art-deco, watercolor, ukiyoe, risograph, dll). Pakai saat user minta video/film/animasi dengan style tertentu atau minta dipilihkan style. Slash: /lemo-opuscar.
---

# /lemo-opuscar

99 style film, tiap style satu file full HTML di `styles/<slug>.html` (demo asli digabung,
relasi antar file demo hidup via peta file tertanam; style guide tertanam sebagai komentar
di kepala file). Katalog + kategori: `styles/INDEX.md`. Three.js asli rev 170 di
`engine/three.module.js` + `engine/addons/`, core di `core/lib.js` + `core/three/post.js`.
Tanpa `node_modules`, tanpa npm install, tanpa TTS bawaan.

Kontrak scene: `window.render(t)` (atau `window.seekTo(t)`), `window.READY`, `window.DUR`.
Deterministik: visual fungsi murni dari t, tanpa Math.random/Date.now.

## Workflow (jangan lompat tahap)

1. Brief (style, cerita, format, durasi) -> tulis HANYA teks narasi final dalam satu blok
   polos siap copy (tanpa nomor/label/markdown di dalam blok), estimasi durasi
   (~2,5 kata/detik) + storyboard singkat di luar blok, lalu BERHENTI.
2. User kirim narasi ke TTS eksternal.
3. User kembali dengan teks narasi yang sama + file VO (WAV/MP3). Teks+VO menang atas
   naskah awal; perbedaan dilaporkan. VO tidak dipotong/dipercepat/diganti.
   VO senyap/rusak ditolak, minta ulang.
4. Alignment: `python3 scripts/align_vo.py` (offline, timing.json + mouth envelope).
5. Salin `styles/<slug>.html` jadi `scene.html` di root, sesuaikan path
   `../engine/`/`../core/` jadi `engine/`/`core/`, durasi = VO + ~1 detik ekor,
   caption verbatim narasi, satu baris narasi = satu beat visual.
6. Stills preview (awal/tengah/akhir) sebelum render penuh, kecuali user bilang langsung.
   Render: `python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.mp3`
   (Playwright Chromium + ffmpeg). Serahkan MP4 + bukti ffprobe (codec, resolusi, fps,
   durasi, audio ada dan tidak senyap).
7. Kalau sandbox tidak punya Python Playwright/Chromium/ffmpeg: mengaku jujur, serahkan
   scene.html + langkah render lokal. Jangan pura-pura MP4 jadi.

Catatan: 2 style (firefly-pointillism, oscilloscope-math) demo aslinya dirender Python,
bukan HTML; file HTML-nya berisi style guide saja. Font/aset biner demo tidak ditanam;
fallback font sistem dipakai.
