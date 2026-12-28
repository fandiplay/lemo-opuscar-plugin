# lemo-opuscar-plugin

99 style film [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) dikemas jadi
plugin/skill Claude: slash `/lemo-opuscar`, tiap demo digabung jadi satu file full HTML
(`styles/<slug>.html`, relasi antar file demo hidup via peta file tertanam), Three.js
asli vendored, tanpa `node_modules`, tanpa TTS bawaan. Workflow: narasi -> VO eksternal
user -> align -> scene -> stills -> render MP4 + ffprobe.

Yang dibuang dari repo asal: galeri docs, styleboard, poster/stills, musik/voice/TTS
bawaan, build script demo, README bahasa lain. Yang dipertahankan: 99 style, core yang
dipakai demo, style guide tertanam di tiap HTML.

Keterbatasan jujur: font dan sebagian aset biner demo tidak ditanam (fallback font
sistem; style yang butuh foto/model eksternal bisa tampil beda/kosong).
Pengecualian: Archive Light Table aset teksturnya ditanam (versi ringan dari scan
public-domain Library of Congress + telegram Wikimedia Commons, kredit lengkap di
CREDITS tertanam di styles/archive-lighttable.html), jadi preview-nya tampil penuh. Dua style
(firefly-pointillism, oscilloscope-math) demo aslinya Python, HTML-nya style guide saja.

## Lisensi — baca sebelum jual

Lemo-Opuscar by Lemomo (LemoLab), https://github.com/lemomo-ai/lemo-opuscar.
Perubahan oleh Arfan Arfandi: pengemasan plugin, penggabungan demo jadi satu HTML,
driver render Python, workflow VO. Detail di `LICENSE` + `LICENSES/`:

- Kode: MIT.
- Docs/style guide (termasuk yang tertanam di HTML): **CC BY-NC 4.0 — TIDAK boleh dijual**
  atau dipakai komersial di luar membuat film sendiri. Lisensi komersial:
  lemomo.studio@gmail.com.
- Poster/film demo: CC BY 4.0. Pengecualian: karakter Clawd (milik Anthropic),
  trademark pihak ketiga, 6 voice track TTS tertentu — tidak terlisensi di sini.
- Film yang kamu buat pakai library ini milikmu, boleh komersial, tanpa kredit wajib.
