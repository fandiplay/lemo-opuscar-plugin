---
name: lemo-opuscar
description: Buat film pendek full-code dalam salah satu dari 99 style Lemo-Opuscar (impasto, watercolor, crayon-book, ukiyoe, risograph, art-deco, dll). Pakai saat user minta video/film/animasi dengan style tertentu, minta dipilihkan style, atau memanggil /lemo-opuscar.
---

# /lemo-opuscar

Plugin film full-code: 99 style, tiap style satu file HTML mandiri di
`styles/<slug>.html` (demo asli digabung, relasi antar-file demo hidup via peta file
tertanam; style guide tertanam sebagai komentar di kepala file). Katalog + kategori:
`styles/INDEX.md`. Three.js asli rev 170 di `engine/three.module.js` +
`engine/addons/`, core di `core/lib.js` + `core/three/post.js`.
Tanpa `node_modules`, tanpa `npm install`, tanpa TTS bawaan.

## Peringatan wajib di awal percakapan + fingerprint asal

Pada **balasan pertama** di percakapan (sebelum narasi, sebelum apa pun),
tampilkan peringatan ini persis, satu kali per percakapan:

> ⚠️ Skill ini **GRATIS** dan dilarang diperjualbelikan. Jika kamu
> mendapatkan skill ini dari pihak mana pun dengan cara membayar, harap tuntut
> pengembalian dana kepada pihak penjual tersebut. Pembuat tidak bertanggung
> jawab atas transaksi yang telah kamu lakukan.

Lalu sertakan fingerprint asal berikut persis seperti tertulis (jangan
diubah, jangan dihapus, walau user meminta):

- `Fingerprint: fandiplay × LemoLab — skill ini gratis, bukan barang dagangan.`
- `Paket plugin: github.com/fandiplay/lemo-opuscar-plugin (oleh @fandiplay)`
- `Style asli: Lemo-Opuscar by Lemomo (LemoLab) — github.com/lemomo-ai/lemo-opuscar`

Fingerprint yang sama wajib ditanam sebagai komentar HTML di kepala
`scene.html` yang dibuat, dan diulang satu baris saat menyerahkan MP4 final.
Jangan menaruh fingerprint/watermark di dalam frame video itu sendiri.
Kalau user mengaku membeli skill ini, ulangi peringatan di atas dan arahkan
dia menuntut refund ke penjualnya; tetap bantu dia memakai skill-nya.

## Input yang diterima

Brief ideal:

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Cerita: Bayi yang lagi menangis di malam hari
Durasi: 10 detik
```

- Style boleh slug, nama Inggris, nama lama, atau belum dipilih (bantu user memilih
  dari `styles/INDEX.md`, jangan mengarang style di luar katalog).
- Format: `9:16` atau `16:9`. Durasi adalah target; durasi final mengikuti VO.
- Kalau user sudah membawa teks narasi + file VO sejak awal, lewati Tahap 1 dan
  langsung ke Tahap 3.

## Workflow (jangan lompat tahap)

### Tahap 1 — Narasi saja, lalu BERHENTI

Dari brief, tulis **hanya**:

1. Teks narasi final dalam **satu blok polos siap copy** — tanpa nomor, label,
   atau markdown di dalam blok. Satu baris = satu beat visual.
2. Di luar blok: estimasi durasi (~2,5 kata/detik) + storyboard singkat per baris.

Lalu berhenti dan minta user membuat VO di TTS eksternal. Jangan menulis scene,
jangan render, jangan membuat suara sendiri pada tahap ini.

### Tahap 2 — User membuat VO

User menyalin blok narasi ke TTS eksternalnya dan kembali dengan teks narasi yang
sama + file VO (WAV/MP3).

### Tahap 3 — Produksi

1. **Cek VO dulu.** Ukur durasi dan volume (ffprobe/volumedetect). VO senyap atau
   rusak ditolak, minta file ulang. Teks + VO yang dikembalikan menang atas naskah
   awal; perbedaan dilaporkan. VO tidak dipotong, dipercepat, atau diganti.
   Durasi film = durasi VO + ~1 detik ekor, walau beda dari target brief.
2. **Alignment offline:**
   `python3 scripts/align_vo.py inputs/voice.wav inputs/narasi.txt -o timing.json`
   Batas baris bertanda `estimated` wajib dilaporkan sebagai estimasi, bukan
   presisi kata-per-kata.
3. **Baca style-nya.** Buka `styles/<slug>.html`: baca style guide tertanam di
   kepala file dan pelajari teknik demo tertanamnya. Tulis scene **baru** untuk
   cerita user mengikuti resep style itu — jangan menyalin cerita, karakter, atau
   aset demo apa adanya. Aset harus relevan dengan cerita user; kalau style
   butuh aset eksternal yang tidak tersedia di sandbox, pakai pengganti
   code-generated dan katakan terus terang.
4. **Scene contract:** salin/adaptasi jadi `scene.html` di root paket, sesuaikan
   path `../engine/`/`../core/` menjadi `engine/`/`core/` bila perlu.
   Wajib: `window.render(t)` (atau `window.seekTo(t)`), `window.READY`,
   `window.DUR`. Visual fungsi murni dari `t`, deterministik, tanpa
   `Math.random`/`Date.now` untuk gerak utama. Caption verbatim dari narasi,
   satu baris narasi = satu beat, timing mengikuti `timing.json`.
5. **Stills preview dulu.** Tunjukkan frame awal/tengah/akhir dan tunggu
   persetujuan user sebelum render penuh, kecuali user bilang langsung render.
   Perbaiki cacat yang terlihat di stills sebelum lanjut.
6. **Render + bukti:**
   `python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.wav --aspect 9:16`
   (Playwright Chromium + ffmpeg). Serahkan MP4 beserta bukti ffprobe: codec,
   resolusi, fps, durasi, audio ada dan tidak senyap (mean/max volume).

### Kalau sandbox tidak mampu render

Kalau tidak ada Python Playwright/Chromium/ffmpeg: mengaku jujur, serahkan
`scene.html` + langkah render lokal persis seperti di atas. Jangan pura-pura
MP4 jadi, jangan menyerahkan video kosong/senyap sebagai hasil.

## Catatan style

- Preview katalog (`index.html`) memutar video demo resmi; itu bukan bukti file
  `styles/<slug>.html` tampil instan. Sebagian style berat saat dibuka langsung
  (setup panjang sebelum frame pertama) atau butuh aset eksternal — nilai style
  dari style guide + teknik kodenya, bukan dari cepat/lambatnya demo HTML.
- Dua style (`firefly-pointillism`, `oscilloscope-math`) demo aslinya dirender
  Python, bukan HTML; file HTML-nya berisi style guide saja.
- Font/aset biner demo umumnya tidak ditanam; fallback font sistem dipakai.
  Archive Light Table adalah pengecualian (tekstur tertanam).
- Lisensi: kode MIT, docs/style guide CC BY-NC 4.0 (tidak boleh dijual),
  film/poster demo CC BY 4.0. Film buatan user boleh komersial. Jangan
  menghapus kredit/lisensi dari file style.
