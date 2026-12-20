# sfx_short.py - synthesized SFX for the 10 s vertical short (t01-t03). No voice.
# run: python tools\sfx_short.py out\short_sfx.wav
import sys, numpy as np
from scipy import signal
from scipy.io import wavfile

SR, DUR = 48000, 10.0
rng = np.random.default_rng(7)
out = np.zeros((int(SR * DUR), 2), np.float32)


def t_(d):
    return np.arange(int(SR * d)) / SR


def env(n, a, r, shape=3.0):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e


def filt(x, kind, f):
    b, a = signal.butter(2, np.array(f) / (SR / 2), kind)
    return signal.lfilter(b, a, x)


def put(x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    n = min(len(x), len(out) - i)
    if n <= 0:
        return
    out[i:i + n, 0] += x[:n] * gain * (1 - max(0, pan))
    out[i:i + n, 1] += x[:n] * gain * (1 + min(0, pan))


def thud(d=0.45, f0=70):
    t = t_(d)
    body = np.sin(2 * np.pi * (f0 * t - 30 * t * t)) * np.exp(-t * 9)
    click = filt(rng.standard_normal(len(t)), "low", 900) * np.exp(-t * 60)
    return body + 0.6 * click


def clank(d=0.9):
    t = t_(d)
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in ((523, 6), (1187, 9), (1735, 12), (2610, 16)))
    return x * 0.35 + 0.5 * filt(rng.standard_normal(len(t)), "high", 2500) * np.exp(-t * 40)


def whoosh(d=0.45):
    t = t_(d)
    n = rng.standard_normal(len(t))
    sweep = filt(n, "band", [300, 3000]) * np.sin(np.pi * t / d) ** 2
    return sweep


def boom(d=1.6):
    t = t_(d)
    return (np.sin(2 * np.pi * (48 * t - 8 * t * t)) * np.exp(-t * 3.2) +
            0.7 * filt(rng.standard_normal(len(t)), "low", 400) * np.exp(-t * 6))


# crowd bed (whole clip) + cheer swell after the flex
crowd = filt(rng.standard_normal(len(out)), "band", [250, 2400])
crowd *= 0.6 + 0.4 * filt(rng.standard_normal(len(out)), "low", 3)
put(crowd, 0.0, 0.05)
cheer = filt(rng.standard_normal(int(SR * 3.0)), "band", [400, 3500]) * env(int(SR * 3.0), 0.5, 1.2, 1.5)
put(cheer, 7.0, 0.16)

# t01: barbell press, lock-out clank at 24-fps frame 58
put(whoosh(0.9), 0.75, 0.25)
put(clank(), 57 / 24.0, 0.5)
put(thud(0.6, 60), 57 / 24.0, 0.5)

# t02: heavy footsteps (every ~13 frames @24) + cut whooshes
put(whoosh(), 3.3, 0.35)
for k in range(5):
    put(thud(), 3.5 + k * 13 / 24.0, 0.85, pan=0.15 * (-1) ** k)
put(whoosh(), 5.8, 0.35)

# t03: flex hit at frame 22 -> boom + cuff ring
hit = 6.0 + 21 / 24.0
put(boom(), hit, 0.9)
put(clank(1.4), hit + 0.02, 0.35, pan=-0.2)
put(clank(1.4), hit + 0.04, 0.35, pan=0.2)

out /= max(1e-6, np.abs(out).max()) / 0.89
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else "short_sfx.wav", SR, (out * 32767).astype(np.int16))
print("SFX ok")
