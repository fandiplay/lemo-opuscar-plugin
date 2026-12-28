[🇺🇸 EN](../../README.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · **🇮🇩 ID** · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — Bikin Video Animasi Pakai Claude

Pilih gaya gambarnya, ceritakan idemu, Claude yang membuatkan videonya.

Ada **99 gaya** yang bisa dipilih: gambar crayon anak, lukisan cat air, lukisan
minyak, komik, anime 80-an, gaya berita TV, papan tulis, dan banyak lagi.

Lihat contoh semua gaya di sini:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

Di halaman preview itu, bahasa tampilan bisa diganti **Indonesia / English**
pakai tombol bahasa di bagian atas. Di sana juga ada link ke repo GitHub ini.

> Panduan ini untuk **Claude di browser** (claude.ai). Tidak perlu bisa coding,
> tidak perlu install apa-apa di HP/komputer kamu.

---

## Cara pakai (5 langkah)

### Langkah 1 — Pasang skill-nya di Claude (sekali saja)

1. Siapkan file skill-nya: **`lemo-opuscar.skill`** (file yang dibagikan bersama
   panduan ini / dari komunitas).
2. Buka **claude.ai**, masuk ke **Settings → Capabilities**, nyalakan
   **Code execution and file creation** (di tampilan baru namanya
   **Create and edit files**).
3. Buka **Customize → Skills**, tekan tombol **+**, pilih **Create skill**,
   lalu **Upload a skill**.
4. Pilih file `lemo-opuscar.skill`, lalu pastikan skill-nya **menyala (ON)**.

Selesai. Skill ini sekarang nempel di akun Claude kamu.

### Langkah 2 — Minta video ke Claude

Buka chat baru, lalu kirim pesan seperti ini (tinggal ganti isinya):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Cerita: Bayi yang lagi menangis di malam hari
Durasi: 10 detik
```

- **Style** = gaya gambarnya. Lihat pilihan gaya di link preview di atas,
  lalu tulis namanya. Bingung? Tulis saja `Style: pilihkan yang cocok`.
- **Format** = `9:16` untuk video tegak (TikTok/Reels/Shorts),
  `16:9` untuk video melebar (YouTube).
- **Cerita** = ide videomu, satu kalimat saja cukup.
- **Durasi** = kira-kira berapa detik videonya.

### Langkah 3 — Claude memberi teks narasi

Claude akan membalas dengan **teks narasi** (kata-kata yang akan diucapkan
di video) dalam satu blok siap copy, plus gambaran adegannya.

Di tahap ini Claude memang berhenti dulu. Itu normal, bukan error.

### Langkah 4 — Buat suara narasinya (VO)

1. Copy teks narasi dari Claude.
2. Paste ke aplikasi/web **text-to-speech (TTS)** favoritmu.
3. Generate, lalu download suaranya sebagai file **WAV atau MP3**.

Jangan mengubah teksnya diam-diam. Kalau kamu mengubah teks di TTS,
nanti kirim teks versi barunya ke Claude.

### Langkah 5 — Kirim balik ke Claude, terima videonya

Di chat yang sama:

1. Paste lagi teks narasinya.
2. Lampirkan file suara (VO) yang tadi kamu download.
3. Kirim.

Claude akan membuatkan adegannya, menunjukkan **gambar contoh (preview)**
dulu untuk kamu setujui, lalu me-render jadi **file video MP4** yang bisa
kamu download dan upload ke TikTok/Reels/YouTube.

Catatan kecil: durasi video final mengikuti panjang suara VO kamu
(ditambah sekitar 1 detik di akhir), jadi bisa sedikit beda dari durasi
yang kamu minta di awal. Itu normal.

---

## Contoh lain

```text
/lemo-opuscar
Style: impasto
Format: 16:9
Cerita: Kota kecil yang kehujanan, lalu matahari terbit
Durasi: 20 detik
```

```text
/lemo-opuscar
Style: pilihkan yang cocok
Format: 9:16
Cerita: Kenapa langit berwarna biru, jelaskan untuk anak SD
Durasi: 30 detik
```

Sudah punya teks narasi dan suara sendiri? Kirim keduanya sekalian di
pesan pertama, tahap narasi akan dilewati.

---

## Kalau ada masalah

- **Skill tidak muncul / tidak jalan** — pastikan **Code execution** menyala
  (Langkah 1 nomor 2) dan skill-nya **ON** di Customize → Skills.
  Lalu mulai chat baru.
- **Upload skill gagal** — pastikan file yang diupload adalah
  `lemo-opuscar.skill`, bukan file lain. Kalau kamu download dari GitHub
  sebagai ZIP, nama folder di dalamnya harus `lemo-opuscar`.
- **Claude berhenti setelah memberi narasi** — memang begitu alurnya.
  Lanjutkan ke Langkah 4 dan 5.
- **Hasilnya beda dari contoh gaya** — beberapa gaya aslinya memakai foto/
  aset khusus, jadi hasil untuk ceritamu bisa sedikit berbeda. Minta Claude
  revisi di chat yang sama, misalnya: "warnanya dibuat lebih cerah" atau
  "adegan terakhir diganti bayi tersenyum".
- **Claude bilang tidak bisa render** — minta file `scene.html`-nya dan
  langkah render lokalnya. Jangan terima video kosong.

---

## Lisensi (penting, versi singkat)

- Video yang **kamu buat** pakai skill ini adalah milikmu, boleh dipakai
  komersial.
- Skill/paket ini sendiri **tidak boleh dijual lagi**. Panduan gaya di
  dalamnya berlisensi CC BY-NC 4.0 dari Lemo-Opuscar by Lemomo (LemoLab).
  Mau lisensi komersial? Hubungi lemomo.studio@gmail.com.
- Detail lengkap: file `LICENSE` dan folder `LICENSES/` di repo ini.

Sumber gaya: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Pengemasan plugin + alur VO: Arfan Arfandi.
