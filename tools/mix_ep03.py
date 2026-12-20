# mix_ep03.py - audio for an episode-3 lot: French VO slice + crowd bed + cut whooshes + per-shot SFX.
# run: python tools\mix_ep03.py <lot 1-4|all> <out.wav>
# needs out\ep03_vo.mp3 (audio\build_vo_ep03.py). The VO sits at -16 dB-ish peak headroom over the bed.
import sys, os, re, subprocess, numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(5)
src = open(os.path.join("shots2", "ep03.py"), encoding="utf-8").read()
TL = {}
for i, name in enumerate(("TIMELINE", "TIMELINE2", "TIMELINE3", "TIMELINE4"), 1):
    TL[i] = eval(re.search(name + r" = (\[.*?\])\n", src, re.S).group(1))
lot = sys.argv[1]
shots = sum((TL[i] for i in (1, 2, 3, 4)), []) if lot == "all" else TL[int(lot)]
T0, T1 = shots[0][1], shots[-1][2]
DUR = T1 - T0


def t_(d): return np.arange(int(SR * d)) / SR
def filt(x, kind, f, o=2):
    b, a = signal.butter(o, np.array(f) / (SR / 2), kind); return signal.lfilter(b, a, x)
def env(n, a, r, sh=2.0):
    e = np.ones(n); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr) ** sh; return e


out = np.zeros((int(SR * DUR) + SR, 2), np.float32)


def put(x, at, g=1.0, pan=0.0):
    i = int((at - T0) * SR)
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(out) - i)
    if n > 0:
        out[i:i + n, 0] += x[:n] * g * (1 - max(0, pan)); out[i:i + n, 1] += x[:n] * g * (1 + min(0, pan))


def crowd(d, lo=250, hi=2400):
    n = int(SR * d); x = filt(rng.standard_normal(n), "band", [lo, hi])
    return x * (0.6 + 0.4 * filt(rng.standard_normal(n), "low", 3))
def thud(d=0.4, f0=70, dec=9):
    t = t_(d); return np.sin(2 * np.pi * (f0 * t - 30 * t * t)) * np.exp(-t * dec) + 0.6 * filt(rng.standard_normal(len(t)), "low", 900) * np.exp(-t * 60)
def tap(d=0.08):
    t = t_(d); return filt(rng.standard_normal(len(t)), "band", [500, 4000]) * np.exp(-t * 70)
def whoosh(d=0.45, lo=300, hi=3000):
    t = t_(d); return filt(rng.standard_normal(len(t)), "band", [lo, hi]) * np.sin(np.pi * t / d) ** 2
def ding(d=1.2, f=880):
    t = t_(d); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3 + 2 * k)) / k for k in (1, 2, 3, 4.2))
def clank(d=0.9):
    t = t_(d); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((523, 6), (1187, 9), (1735, 12))) * 0.35 + 0.4 * filt(rng.standard_normal(len(t)), "high", 2500) * np.exp(-t * 40)
def whistle(d=0.7):
    t = t_(d); f = 2900 + 120 * np.sin(2 * np.pi * 32 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.02, 0.1) * 0.6
def click(d=0.15):
    t = t_(d); return filt(rng.standard_normal(len(t)), "high", 2000) * (np.exp(-t * 90) + 0.6 * np.exp(-np.abs(t - 0.07) * 120))
def rain(d):
    return filt(rng.standard_normal(int(SR * d)), "band", [1500, 9000]) * 0.5
def boom(d=1.4):
    t = t_(d); return np.sin(2 * np.pi * (48 * t - 8 * t * t)) * np.exp(-t * 3.2) + 0.7 * filt(rng.standard_normal(len(t)), "low", 400) * np.exp(-t * 6)
def steps(t0, t1, period, kind="thud", g=0.4, **kw):
    t, k = t0, 0
    while t < t1:
        put(thud(**kw) if kind == "thud" else tap(), t, g, 0.15 * (-1) ** k); t += period; k += 1


S = {k: (a, b) for k, a, b in shots}
def has(k): return k in S

# bed + cut whooshes
put(crowd(DUR + 1), T0, 0.045)
for k, a, b in shots[1:]:
    put(whoosh(0.4), a - 0.2, 0.08)
# ---- lot 1
if has("e02"): steps(S["e02"][0], S["e02"][1], 0.5, g=0.5, d=0.5, f0=55, dec=7)
if has("e03"): steps(S["e03"][0] + 0.1, S["e03"][1], 0.33, g=0.22, d=0.25, f0=90, dec=14)
if has("e21"): put(crowd(S["e21"][1] - S["e21"][0], 400, 3500) * 1.0, S["e21"][0], 0.2)
if has("e07"): put(ding(), S["e07"][0] + 0.3, 0.3)
if has("e11"): put(whoosh(0.35, 800, 5000), S["e11"][0] + 0.8, 0.3)
if has("e12"): steps(S["e12"][0], S["e12"][1], 0.16, kind="tap", g=0.3); put(whistle(), S["e12"][0] + 2.6, 0.45)
if has("e26"): put(ding(0.8, 520), S["e26"][0] + 0.2, 0.3)
for k in ("e14", "e15", "e17"):
    if has(k): steps(S[k][0], S[k][1], 0.16, kind="tap", g=0.32)
if has("e17"): put(click(), S["e17"][0] + 2.35, 0.6); put(crowd(3, 400, 3500), S["e17"][0] + 2.4, 0.2)
if has("e19"): put(ding(), S["e19"][0] + 0.2, 0.3)
# ---- lot 2
if has("f02"): put(clank(), S["f02"][0] + 104 / 24.0, 0.45)
if has("f04"): put(clank(1.4), S["f04"][0] + 60 / 24.0, 0.5); put(boom(), S["f04"][0] + 60 / 24.0, 0.4)
if has("f06"): put(whoosh(0.6, 400, 4000), S["f06"][0] + 66 / 24.0, 0.4)
if has("f07"): put(thud(0.5, 90, 10), S["f07"][0] + 30 / 24.0, 0.6); put(clank(0.6), S["f07"][0] + 30 / 24.0, 0.3)
for k in ("f05", "f09", "f18"):
    if has(k): put(ding(), S[k][0] + 0.15, 0.3)
if has("f17"): put(ding(1.0, 1320), S["f17"][0] + 2.0, 0.25)
# ---- lot 3
if has("g02"): steps(S["g02"][0], S["g02"][0] + 1.8, 0.24, g=0.35, d=0.3, f0=60); put(clank(0.8), S["g02"][0] + 50 / 24.0, 0.35); put(thud(0.6, 50, 5), S["g02"][0] + 60 / 24.0, 0.6)
if has("g03"): steps(S["g03"][0], S["g03"][0] + 1.6, 0.16, kind="tap", g=0.3); put(thud(0.4, 80), S["g03"][0] + 62 / 24.0, 0.4)
if has("g09"): put(boom(1.0), S["g09"][0] + 34 / 24.0, 0.6)
for k in ("g11", "g12", "g13", "g14"):
    if has(k): put(rain(S[k][1] - S[k][0]) * env(int(SR * (S[k][1] - S[k][0])), 0.8, 0.3), S[k][0], 0.12)
if has("g16"): put(whoosh(0.5), S["g16"][0] + 5.0, 0.3)
if has("g17"): put(whoosh(0.5), S["g17"][0] + 1.9, 0.3)
for k in ("g20", "g21"):
    if has(k):
        for j in range(5): put(clank(0.5), S[k][0] + 0.6 + j * 1.0, 0.35)
for k in ("g04", "g15", "g19", "g23"):
    if has(k): put(ding(), S[k][0] + 0.15, 0.3)
if has("g24"): put(crowd(4, 400, 3500), S["g24"][0], 0.25)
# ---- lot 4
if has("h04"): put(click(0.2), S["h04"][0] + 0.05, 0.6)
for k in ("h04", "h05", "h06", "h07"):
    if has(k): steps(S[k][0], S[k][1], 0.16, kind="tap", g=0.3)
if has("h08"): put(thud(0.8, 45, 4), S["h08"][0] + 60 / 24.0, 0.8)
if has("h17"): put(crowd(2.5, 400, 3500), S["h17"][0], 0.3)
if has("h19"): put(click(), S["h19"][0] + 0.3, 0.7); put(boom(1.6), S["h19"][0] + 0.3, 0.35)
if has("h21"): put(ding(), S["h21"][0] + 0.15, 0.35); put(crowd(4, 400, 3500), S["h21"][0] + 0.3, 0.3)

# normalise SFX bed, then add the VO on top
out /= max(1e-6, np.abs(out).max()) / 0.30
tmp = os.path.join("out", "_vo_slice.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "%.3f" % T0, "-t", "%.3f" % DUR, "-i",
                os.path.join("out", "ep03_vo.mp3"), "-ar", str(SR), "-ac", "2", tmp], check=True)
sr, vo = wavfile.read(tmp)
vo = vo.astype(np.float32) / 32768.0
vo /= max(1e-6, np.abs(vo).max()) / 0.85
n = min(len(vo), len(out))
out[:n] += vo[:n]
out /= max(1.0, np.abs(out).max() / 0.95)
wavfile.write(sys.argv[2], SR, (out * 32767).astype(np.int16))
print("MIX lot", lot, "%.2f-%.2f s" % (T0, T1))
