#!/usr/bin/env python3
"""Render scene lemo-opuscar -> MP4.
Claude -> engine WebGL (engine/three.module.js + core/runtime + styles/)
       -> Playwright Chromium (screenshot per frame via seekTo(t))
       -> ffmpeg mux VO pengguna -> MP4.
Tidak ada node_modules, npm install, Remotion, atau TTS bawaan.
Pakai:
  python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.mp3 --aspect 16:9
  python3 scripts/render.py styles/token-senate-diagram/demo/index.html hasil.mp4 --stills 1,12,20
Scene adalah file HTML di dalam folder skill ini (path relatif terhadap root skill).
Butuh: python3, playwright (Python) + Chromium, ffmpeg.
"""
import argparse, functools, http.server, pathlib, subprocess, sys, tempfile, threading
ROOT = pathlib.Path(__file__).resolve().parent.parent

def probe_duration(path):
    out = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
                          '-of','csv=p=0',str(path)],capture_output=True,text=True)
    try: return float(out.stdout.strip())
    except Exception: return None

def check_voice(path):
    r = subprocess.run(['ffmpeg','-i',str(path),'-af','volumedetect','-f','null','-'],
                       capture_output=True,text=True)
    for line in r.stderr.splitlines():
        if 'mean_volume' in line:
            db = float(line.split(':')[-1].replace('dB',''))
            if db < -60: sys.exit(f'VO senyap/rusak (mean {db} dB), minta file ulang.')
            return db
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scene'); ap.add_argument('out')
    ap.add_argument('--voice', default=''); ap.add_argument('--stills', default='')
    ap.add_argument('--aspect', default='16:9'); ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--duration', type=float, default=0)
    a = ap.parse_args()
    if a.voice: check_voice(a.voice)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit('playwright (Python) tidak ada di sandbox ini. Laporkan jujur, jangan mengaku MP4 jadi.')
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    port = srv.server_address[1]
    w, h = (1080, 1920) if a.aspect == '9:16' else (1920, 1080)
    scene = a.scene.lstrip('/')
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        with sync_playwright() as p:
            b = p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
            pg = b.new_page(viewport={'width':w,'height':h})
            pg.goto(f'http://127.0.0.1:{port}/{scene}?aspect={a.aspect}')
            pg.wait_for_function('window.READY===true', timeout=60000)
            dur = a.duration or pg.evaluate('window.DUR') or 10
            if a.voice:
                vd = probe_duration(a.voice)
                if vd: dur = vd + 1.0
            if a.stills:
                for i, ts in enumerate(a.stills.split(',')):
                    pg.evaluate('t=>(window.seekTo||window.render)(t)', float(ts))
                    pg.screenshot(path=f'still-{i}-{ts}s.jpg', type='jpeg', quality=90)
                print('stills ok'); b.close(); srv.shutdown(); return
            frames = int(round(dur * a.fps))
            for f in range(frames):
                pg.evaluate('t=>(window.seekTo||window.render)(t)', f / a.fps)
                pg.screenshot(path=str(tmp/f'{f:05d}.jpg'), type='jpeg', quality=90)
            b.close()
        cmd = ['ffmpeg','-y','-loglevel','error','-framerate',str(a.fps),'-i',str(tmp/'%05d.jpg')]
        if a.voice: cmd += ['-i',a.voice,'-c:a','aac','-b:a','192k','-shortest']
        else: cmd += ['-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-c:a','aac','-shortest']
        cmd += ['-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',a.out]
        subprocess.run(cmd, check=True)
    srv.shutdown()
    print(f'OK {a.out} {w}x{h} {a.fps}fps {dur:.2f}s frames={frames}')

if __name__ == '__main__':
    main()
