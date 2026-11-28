#!/usr/bin/env python3
"""Text mit Ralfs Stimme über das interne VoiceStudio (OpenAI-kompatibel, POST /v1/audio/speech) vertonen.

Nur Python-Standardbibliothek, läuft unter Windows und Linux. Muss im LAN laufen (VoiceStudio ist aus der Cloud nicht erreichbar).

Umgebungsvariablen:
  VOICESTUDIO_KEY    API-Schlüssel (Pflicht, wird nie ausgegeben)       -> Windows: setx VOICESTUDIO_KEY "..."
  VOICESTUDIO_URL    Basis-URL, Standard https://192.168.192.108
  VOICESTUDIO_VOICE  Stimmprofil (Name oder ID), statt --voice
  VOICESTUDIO_CA     Pfad zum Zertifikat (PEM/CRT) des VoiceStudio, statt --ca (für das selbstsignierte Zertifikat)

Beispiele:
  python voicestudio_tts.py --list-voices
  python voicestudio_tts.py "Hallo, hier ist Ralf." -o hallo.mp3
  python voicestudio_tts.py -f text.txt -o text.wav --speed 1.05
  python voicestudio_tts.py --story brands/chefsache48/posts/KW49/1-mo-reel/story.json
      -> schreibt vo/vs_<i>.wav + vo/vs_<i>.txt neben die story.json; tools/render_story.py nimmt sie statt espeak.
"""
import argparse, io, json, os, re, ssl, sys, urllib.error, urllib.request, wave
from pathlib import Path

DEFAULT_URL = 'https://192.168.192.108'
MAX_CHARS = 4000  # API-Limit 4096


def sprechtext(z):  # identisch zu tools/render_story.py
    return z.get('sprech') or re.sub(r'[\[\]]', '', z['text']).replace('%', ' Prozent')


class Client:
    def __init__(self, url, key, ca=None, timeout=300):
        self.url = url.rstrip('/'); self.key = key; self.timeout = timeout
        self.ctx = ssl.create_default_context(cafile=ca) if ca else ssl.create_default_context()

    def _req(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        r = urllib.request.Request(self.url + path, data=data, method=method)
        r.add_header('Authorization', f'Bearer {self.key}')
        if data: r.add_header('Content-Type', 'application/json')
        try:
            with urllib.request.urlopen(r, timeout=self.timeout, context=self.ctx) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            try: msg = e.read().decode('utf-8', 'replace')[:800]
            except Exception: msg = ''
            hint = {401: ' (Schlüssel falsch? VOICESTUDIO_KEY prüfen)', 403: ' (Schlüssel ohne Berechtigung)',
                    404: ' (Stimmprofil unbekannt? --list-voices)', 409: ' (Profilname mehrdeutig – ID verwenden)'}.get(e.code, '')
            sys.exit(f'VoiceStudio {method} {path}: HTTP {e.code}{hint}\n{msg}')
        except urllib.error.URLError as e:
            if isinstance(e.reason, ssl.SSLCertVerificationError):
                sys.exit(f'Zertifikat von {self.url} nicht vertrauenswürdig. Zertifikat exportieren und mit --ca bzw. VOICESTUDIO_CA angeben.')
            sys.exit(f'VoiceStudio unter {self.url} nicht erreichbar: {e.reason}')

    def voices(self):
        out = {}
        for p in ('/v1/audio/voices', '/profiles'):
            try: out[p] = json.loads(self._req('GET', p))
            except SystemExit as e: out[p] = str(e)
        return out

    def speech(self, text, voice, fmt, speed=1.0, model=None, language='de', seed=None, instruct=None):
        body = {'input': text, 'voice': voice, 'response_format': fmt, 'speed': speed, 'language': language}
        if model: body['model'] = model
        if seed is not None: body['seed'] = seed
        if instruct: body['instruct'] = instruct
        return self._req('POST', '/v1/audio/speech', body)


def chunks(text, n=MAX_CHARS):
    text = text.strip()
    if len(text) <= n: return [text]
    out, cur = [], ''
    for s in re.split(r'(?<=[.!?…])\s+', text):
        while len(s) > n: out.append(s[:n]); s = s[n:]
        if len(cur) + len(s) + 1 > n: out.append(cur); cur = s
        else: cur = f'{cur} {s}'.strip()
    if cur: out.append(cur)
    return out


def join_wav(parts):
    buf = io.BytesIO(); w = None
    for p in parts:
        r = wave.open(io.BytesIO(p))
        if w is None:
            w = wave.open(buf, 'wb'); w.setparams(r.getparams())
        w.writeframes(r.readframes(r.getnframes()))
    w.close(); return buf.getvalue()


def tts(c, text, out, a):
    fmt = out.suffix.lower().lstrip('.')
    if fmt not in ('wav', 'mp3', 'flac', 'opus', 'aac'): sys.exit(f'Unbekanntes Format: {out.suffix} (wav oder mp3)')
    parts = [c.speech(t, a.voice, fmt, a.speed, a.model, a.language, a.seed, a.instruct) for t in chunks(text)]
    data = join_wav(parts) if fmt == 'wav' and len(parts) > 1 else b''.join(parts)
    out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(data)
    print(f'{out}  ({len(data) // 1024} KB, {len(parts)} Teil(e))')


def story(c, p, a):
    p = Path(p); S = json.loads(p.read_text(encoding='utf-8')); vo = p.parent / 'vo'; vo.mkdir(exist_ok=True)
    for i, z in enumerate(S['saetze']):
        txt = sprechtext(z); w = vo / f'vs_{i}.wav'; t = vo / f'vs_{i}.txt'
        if not a.force and w.exists() and t.exists() and t.read_text(encoding='utf-8').strip() == txt.strip():
            print(f'{i}: unverändert, übersprungen'); continue
        print(f'{i}: {txt}'); tts(c, txt, w, a); t.write_text(txt, encoding='utf-8')
    for f in sorted(vo.glob('vs_*.*')):  # Reste von gelöschten Sätzen melden
        m = re.match(r'vs_(\d+)\.', f.name)
        if m and int(m.group(1)) >= len(S['saetze']): print(f'Hinweis: {f.name} gehört zu keinem Satz mehr')
    print(f'Fertig. Jetzt {vo}/vs_* committen und tools/render_story.py laufen lassen.')


def main():
    ap = argparse.ArgumentParser(description='Text -> WAV/MP3 mit Ralfs Stimme (VoiceStudio)')
    ap.add_argument('text', nargs='?', help='Text (sonst -f, --story oder stdin)')
    ap.add_argument('-f', '--file', help='Text aus Datei (UTF-8)')
    ap.add_argument('-o', '--out', default='ausgabe.mp3', help='Zieldatei, Format aus Endung (.wav/.mp3), Standard ausgabe.mp3')
    ap.add_argument('--story', help='story.json der Reel-Vorlage: vo/vs_<i>.wav pro Satz erzeugen')
    ap.add_argument('--force', action='store_true', help='mit --story: auch unveränderte Sätze neu erzeugen')
    ap.add_argument('--voice', default=os.environ.get('VOICESTUDIO_VOICE'), help='Stimmprofil (Name oder ID)')
    ap.add_argument('--speed', type=float, default=1.0)
    ap.add_argument('--model', help='Engine, z. B. omnivoice, voxcpm2, cosyvoice (Standard: aktive Engine des Servers)')
    ap.add_argument('--language', default='de')
    ap.add_argument('--seed', type=int, help='fester Seed für reproduzierbare Aufnahmen')
    ap.add_argument('--instruct', help='Stil-Anweisung, z. B. "ruhig, freundlich"')
    ap.add_argument('--url', default=os.environ.get('VOICESTUDIO_URL', DEFAULT_URL))
    ap.add_argument('--ca', default=os.environ.get('VOICESTUDIO_CA'), help='Zertifikatsdatei des VoiceStudio')
    ap.add_argument('--list-voices', action='store_true', help='verfügbare Stimmen/Profile anzeigen')
    a = ap.parse_args()

    key = os.environ.get('VOICESTUDIO_KEY')
    if not key: sys.exit('VOICESTUDIO_KEY ist nicht gesetzt (Windows: setx VOICESTUDIO_KEY "..." und neues Fenster öffnen).')
    c = Client(a.url, key, a.ca)
    if a.list_voices:
        print(json.dumps(c.voices(), ensure_ascii=False, indent=2)); return
    if not a.voice: sys.exit('Keine Stimme angegeben: --voice <Profil> oder VOICESTUDIO_VOICE setzen (Liste: --list-voices).')
    if a.story: story(c, a.story, a); return
    text = a.text or (Path(a.file).read_text(encoding='utf-8') if a.file else (sys.stdin.read() if not sys.stdin.isatty() else ''))
    if not text.strip(): ap.error('kein Text angegeben')
    tts(c, text, Path(a.out), a)


if __name__ == '__main__':
    main()
