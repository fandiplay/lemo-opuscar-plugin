#!/usr/bin/env python3
"""Alignment VO offline tanpa Whisper / tanpa internet / tanpa pip.

Memetakan baris narasi ke file VO hasil TTS eksternal memakai jeda
(silence) antar-kalimat di audio + bobot jumlah kata per baris, dan
mengeluarkan envelope energi suara untuk lip-sync kasar (buka-tutup mulut).

Ini BUKAN transkripsi kata-per-kata: tidak ada ASR di sini. Yang diukur
nyata dari audio: kapan suara mulai/berhenti dan jeda antarbaris.
Batas baris yang jatuh di jeda nyata ditandai "pause"; batas yang harus
dibagi proporsional di tengah suara ditandai "estimated" supaya agent
wajib melaporkannya, bukan mengarang presisi.

Hanya butuh: python3 stdlib + ffmpeg (untuk decode MP3/WAV apa pun).

Pakai:
  python3 tools/align_vo.py inputs/voice.mp3 inputs/narasi.txt -o timing.json

narasi.txt: satu baris = satu kalimat/beat, persis teks yang dibacakan.
Output timing.json:
  duration_s, speech_start_s, speech_end_s,
  lines[{index,text,words,start_s,end_s,boundary}],
  mouth_envelope{rate_hz, values[0..1]}  # untuk animasi mulut
  warnings[]
"""
import argparse, array, json, math, pathlib, subprocess, sys, tempfile, wave

FRAME_S = 0.02          # 20 ms per frame analisis
MERGE_GAP_S = 0.28      # jeda lebih pendek dari ini = masih satu ucapan
MIN_SPEECH_S = 0.08     # bunyi lebih pendek dari ini diabaikan (klik/napas)


def decode_pcm(path):
    """Decode audio apa pun jadi PCM s16 mono 16 kHz lewat ffmpeg."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        tmp = tf.name
    r = subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(path),
         "-ac", "1", "-ar", "16000", "-sample_fmt", "s16", tmp],
        capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg gagal decode {path}: {r.stderr.strip()[:300]}")
    with wave.open(tmp) as w:
        sr, n = w.getframerate(), w.getnframes()
        raw = w.readframes(n)
    pathlib.Path(tmp).unlink(missing_ok=True)
    samples = array.array("h")
    samples.frombytes(raw)
    if sys.byteorder == "big":
        samples.byteswap()
    return sr, samples


def frame_rms_db(sr, samples):
    step = int(sr * FRAME_S)
    out = []
    for i in range(0, len(samples) - step + 1, step):
        acc = 0.0
        for v in samples[i:i + step]:
            acc += v * v
        rms = math.sqrt(acc / step) / 32768.0
        out.append(20 * math.log10(rms) if rms > 1e-9 else -120.0)
    return out


def speech_segments(db):
    """Segmen suara [start_s, end_s] dari kurva dB per frame."""
    if not db:
        return [], -120.0
    ordered = sorted(db)
    noise = ordered[len(ordered) // 10]          # persentil 10 ~ lantai bising
    peak = ordered[-1]
    threshold = max(noise + 10.0, peak - 38.0)
    if peak < -50.0:
        return [], peak                          # praktis senyap
    segs, start = [], None
    for i, v in enumerate(db):
        if v >= threshold and start is None:
            start = i
        elif v < threshold and start is not None:
            segs.append([start * FRAME_S, i * FRAME_S])
            start = None
    if start is not None:
        segs.append([start * FRAME_S, len(db) * FRAME_S])
    merged = []
    for s in segs:
        if merged and s[0] - merged[-1][1] < MERGE_GAP_S:
            merged[-1][1] = s[1]
        else:
            merged.append(list(s))
    return [s for s in merged if s[1] - s[0] >= MIN_SPEECH_S], peak


def group_segments(segs, weights):
    """Kelompokkan segmen suara ke len(weights) baris (DP).

    Biaya = selisih durasi suara kelompok vs porsi kata baris itu,
    jadi batas baris jatuh di jeda nyata yang paling masuk akal.
    Mengembalikan daftar (start, end) per baris, atau None bila segmen
    lebih sedikit daripada baris.
    """
    n, m = len(weights), len(segs)
    if m < n:
        return None
    total_speech = sum(e - s for s, e in segs)
    total_w = float(sum(weights))
    # prefix durasi suara
    pref = [0.0]
    for s, e in segs:
        pref.append(pref[-1] + (e - s))
    INF = float("inf")
    # dp[i][j] = biaya min menaruh i baris pertama ke j segmen pertama
    dp = [[INF] * (m + 1) for _ in range(n + 1)]
    cut = [[0] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for i in range(1, n + 1):
        expected = total_speech * weights[i - 1] / total_w
        for j in range(i, m - (n - i) + 1):
            for k in range(i - 1, j):
                if dp[i - 1][k] == INF:
                    continue
                dur = pref[j] - pref[k]
                cost = dp[i - 1][k] + (dur - expected) ** 2
                if cost < dp[i][j]:
                    dp[i][j], cut[i][j] = cost, k
    bounds, j = [], m
    for i in range(n, 0, -1):
        k = cut[i][j]
        bounds.append((segs[k][0], segs[j - 1][1]))
        j = k
    return list(reversed(bounds))


def proportional_bounds(segs, weights):
    """Cadangan: bagi rentang suara total proporsional kata. Estimasi."""
    start, end = segs[0][0], segs[-1][1]
    total_w = float(sum(weights))
    bounds, acc = [], 0.0
    for w in weights:
        s = start + (end - start) * acc / total_w
        acc += w
        e = start + (end - start) * acc / total_w
        bounds.append((s, e))
    return bounds


def mouth_envelope(db):
    """Envelope 20 Hz ternormalisasi 0..1 untuk buka-tutup mulut."""
    if not db:
        return {"rate_hz": 20, "values": []}
    ordered = sorted(db)
    floor, peak = ordered[len(ordered) // 10], ordered[-1]
    span = max(peak - floor, 1.0)
    vals = []
    total_s = len(db) * FRAME_S
    for k in range(int(total_s * 20) + 1):       # tepat 20 nilai/detik
        lo = int(k * 0.05 / FRAME_S)
        hi = max(lo + 1, int((k + 1) * 0.05 / FRAME_S))
        chunk = db[lo:hi]
        if not chunk:
            break
        v = (max(chunk) - floor) / span
        vals.append(round(min(1.0, max(0.0, v)), 3))
    return {"rate_hz": 20, "values": vals}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("voice", help="file VO (WAV/MP3/...)")
    ap.add_argument("narration", help="file teks narasi, satu baris per beat")
    ap.add_argument("-o", "--out", default="timing.json")
    a = ap.parse_args()

    lines = [ln.strip() for ln in
             pathlib.Path(a.narration).read_text(encoding="utf-8").splitlines()
             if ln.strip()]
    if not lines:
        sys.exit("narasi kosong: tidak ada baris untuk di-align")
    weights = [max(1, len(ln.split())) for ln in lines]

    sr, samples = decode_pcm(a.voice)
    duration = len(samples) / sr
    db = frame_rms_db(sr, samples)
    segs, peak = speech_segments(db)
    if not segs:
        sys.exit(f"VO senyap/rusak (peak {peak:.1f} dBFS): minta file ulang, "
                 "jangan lanjut render")

    warnings = []
    bounds = group_segments(segs, weights)
    if bounds is None:
        bounds = proportional_bounds(segs, weights)
        boundary = ["estimated"] * len(lines)
        warnings.append(
            f"segmen suara ({len(segs)}) lebih sedikit dari baris narasi "
            f"({len(lines)}): batas baris dibagi proporsional kata, "
            "ini ESTIMASI dan wajib dilaporkan")
    else:
        boundary = ["pause"] * len(lines)
        if len(segs) > len(lines):
            warnings.append(
                f"{len(segs)} segmen suara untuk {len(lines)} baris: "
                "sebagian jeda di dalam baris (koma/napas) digabung "
                "berdasarkan bobot kata")

    out = {
        "duration_s": round(duration, 3),
        "speech_start_s": round(segs[0][0], 3),
        "speech_end_s": round(segs[-1][1], 3),
        "peak_dbfs": round(peak, 1),
        "method": "pause+word-weight (offline, bukan ASR kata-per-kata)",
        "lines": [
            {"index": i, "text": ln, "words": weights[i],
             "start_s": round(bounds[i][0], 3),
             "end_s": round(bounds[i][1], 3),
             "boundary": boundary[i]}
            for i, ln in enumerate(lines)
        ],
        "mouth_envelope": mouth_envelope(db),
        "warnings": warnings,
    }
    pathlib.Path(a.out).write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"ALIGN OK {len(lines)} baris, VO {duration:.2f}s, "
          f"suara {segs[0][0]:.2f}-{segs[-1][1]:.2f}s -> {a.out}")
    for ln in out["lines"]:
        print(f"  [{ln['start_s']:6.2f}-{ln['end_s']:6.2f}] "
              f"({ln['boundary']}) {ln['text'][:60]}")
    for w in warnings:
        print("  PERINGATAN:", w)


if __name__ == "__main__":
    main()
