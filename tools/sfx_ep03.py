# sfx_ep03.py - synthesized SFX for episode 3, lot 1 (0:00-1:15). No voice.
# run: python tools\sfx_ep03.py out\ep03_lot1_sfx.wav
import sys, numpy as np
from scipy import signal
from scipy.io import wavfile

SR, DUR = 48000, 75.0
rng = np.random.default_rng(11)
out = np.zeros((int(SR * DUR), 2), np.float32)
CUTS = [0, 4, 8, 11, 15, 18, 21, 26, 30, 34, 37, 39, 42, 45, 48, 53, 58, 62, 67, 71, 75]


def t_(d):
    return np.arange(int(SR * d)) / SR


def env(n, a, r, shape=3.0):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e


def filt(x, kind, f, order=2):
    b, a = signal.butter(order, np.array(f) / (SR / 2), kind)
    return signal.lfilter(b, a, x)


def put(x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    n = min(len(x), len(out) - i)
    if n > 0:
        out[i:i + n, 0] += x[:n] * gain * (1 - max(0, pan))
        out[i:i + n, 1] += x[:n] * gain * (1 + min(0, pan))


def thud(d=0.4, f0=70, dec=9):
    t = t_(d)
    return np.sin(2 * np.pi * (f0 * t - 30 * t * t)) * np.exp(-t * dec) + \
        0.6 * filt(rng.standard_normal(len(t)), "low", 900) * np.exp(-t * 60)


def tap(d=0.08):
    t = t_(d)
    return filt(rng.standard_normal(len(t)), "band", [500, 4000]) * np.exp(-t * 70)


def whoosh(d=0.45, lo=300, hi=3000):
    t = t_(d)
    return filt(rng.standard_normal(len(t)), "band", [lo, hi]) * np.sin(np.pi * t / d) ** 2


def ding(d=1.2, f=880):
    t = t_(d)
    return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (3 + 2 * k)) / k for k in (1, 2, 3, 4.2))


def whistle(d=0.7):
    t = t_(d)
    f = 2900 + 120 * np.sin(2 * np.pi * 32 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.02, 0.1, 1.5) * 0.6


def click(d=0.15):
    t = t_(d)
    return filt(rng.standard_normal(len(t)), "high", 2000) * (np.exp(-t * 90) + 0.6 * np.exp(-np.abs(t - 0.07) * 120))


def crowd(d, lo=250, hi=2400):
    n = int(SR * d)
    x = filt(rng.standard_normal(n), "band", [lo, hi])
    return x * (0.6 + 0.4 * filt(rng.standard_normal(n), "low", 3))


def steps(t0, t1, period, kind="thud", gain=0.5, **kw):
    t, k = t0, 0
    while t < t1:
        put(thud(**kw) if kind == "thud" else tap(), t, gain, pan=0.15 * (-1) ** k)
        t += period; k += 1


# crowd bed + swells
put(crowd(DUR), 0.0, 0.05)
for at, d, g in ((0.0, 4.0, 0.12), (4.0, 3.0, 0.08), (42.0, 3.0, 0.10), (45.0, 13.0, 0.10), (60.2, 4.0, 0.22),
                 (71.0, 4.0, 0.16)):
    put(crowd(d, 400, 3500) * env(int(SR * d), 0.6, 1.2, 1.5), at, g)
# cut whooshes on the big transitions
for c in (4, 8, 21, 30, 45, 58, 67):
    put(whoosh(0.5), c - 0.25, 0.22)
# walks
steps(4.0, 8.0, 0.5, gain=0.55, d=0.5, f0=55, dec=7)             # strongman stomps toward the camera
steps(8.1, 11.0, 0.33, gain=0.25, d=0.25, f0=90, dec=14)         # hero walk
steps(26.0, 30.0, 0.5, gain=0.3, d=0.4, f0=60)                   # both walk off
steps(26.25, 30.0, 0.33, gain=0.18, d=0.25, f0=90, dec=14)
# sprint
put(whoosh(0.35, 800, 5000), 37 + 19 / 24.0, 0.3)               # flag up
steps(39.0, 42.0, 0.16, kind="tap", gain=0.35)                   # false start patter
put(whistle(), 40.1, 0.5)
steps(45.0, 53.0, 0.16, kind="tap", gain=0.4)                    # both run
steps(45.08, 53.0, 0.24, gain=0.3, d=0.3, f0=60)                 # strongman's heavier feet
steps(53.0, 58.0, 0.62, gain=0.6, d=0.6, f0=45, dec=5)           # slow motion: heartbeat booms
steps(58.0, 60.4, 0.16, kind="tap", gain=0.4)
put(click(), 58 + 10.5 / 4.5, 0.6)                               # photo-finish camera
for k in range(5):                                               # breathing (filtered noise puffs)
    n = int(SR * 0.5)
    put(filt(rng.standard_normal(n), "band", [300, 1800]) * env(n, 0.15, 0.3, 1.2), 62.4 + k * 0.95, 0.12)
put(ding(), 67.3, 0.35)
put(ding(1.4, 660), 67.55, 0.3)

out /= max(1e-6, np.abs(out).max()) / 0.89
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else "ep03_lot1_sfx.wav", SR, (out * 32767).astype(np.int16))
print("SFX ok")
