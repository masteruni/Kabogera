# Audio for the New Year countdown reel: voice counts on the second, music drop lands on midnight (7.0 s), effects made in numpy, -14 LUFS.
import subprocess, json, numpy as np
from scipy.signal import butter, sosfilt
SR, LEN, MID = 48000, 16.0, 7.0; N = int(LEN*SR); rng = np.random.default_rng(4)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def put(b, x, t, db=0, pan=0):
    x = x if x.ndim == 2 else np.stack([x, x], 1); x = x*10**(db/20)*np.array([1-max(0, pan), 1+min(0, pan)]); i = int(t*SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(b)-i); b[i:i+n] += x[:n]
bp = lambda x, a, b: sosfilt(butter(2, [a/(SR/2), b/(SR/2)], 'band', output='sos'), x); T = lambda d: np.arange(int(d*SR))/SR
# --- voice: split at pauses
v = load('vo.mp3'); e = np.convolve(np.abs(v).max(1), np.ones(960)/960, 'same'); on = e > .012; seg = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j:j+int(.10*SR)].any(): j += int(.02*SR)
        if j-i > .15*SR: seg.append([i/SR, min(j, len(on))/SR])
        i = j
    i += 1
print('segments', [[round(a, 2), round(b, 2)] for a, b in seg])
def cut(a, b): x = v[max(0, int((a-.04)*SR)):int((b+.12)*SR)].copy(); k = int(.02*SR); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k*3:] *= np.linspace(1, 0, k*3)[:, None]; return x
PL = json.load(open('vo-placement.json')); vo = np.zeros((N, 2))
for a, b, at in PL: put(vo, cut(a, b), at-.04)
# --- music: 120 BPM, drop at 8.0 s in the file. Bars 12-16 are skipped so the groove stops on its own last beat at 15.0 s and rings out.
m = load('music.mp3'); x = int(.02*SR); A = m[int(1*SR):int(12*SR)+x].copy(); B = m[int(16*SR):int(21.4*SR)].copy(); A[-x:] *= np.linspace(1, 0, x)[:, None]; B[:x] *= np.linspace(0, 1, x)[:, None]
mu = np.zeros((N, 2)); put(mu, A, 0); put(mu, B, 11.0); t = np.arange(N)/SR; mu *= (np.clip(t/.15, 0, 1)*np.clip((LEN-t)/.5, 0, 1))[:, None]
# --- effects
def bell(f, d=1.6, parts=((1, 1, 1), (2.76, .5, .6), (5.4, .28, .35), (8.9, .12, .2))): x = T(d); return sum(a*np.sin(2*np.pi*f*p*x)*np.exp(-x/(d*.22*q)) for p, a, q in parts)*np.clip(x/.002, 0, 1)
def layer(d, hits):
    y = np.zeros(int(d*SR))
    for at, b in hits: i = int(at*SR); n = min(len(b), len(y)-i); y[i:i+n] += b[:n]
    return y/np.abs(y).max()
def jingle(d=.5): return layer(d+.2, [(rng.uniform(0, d*.5), bell(rng.uniform(3200, 6200), .22)*rng.uniform(.3, 1)) for _ in range(16)])
def sparkle(up=True, n=18, d=.9): sc = [0, 2, 4, 7, 9]; note = lambda q: 1046*2**((12*(q//5)+sc[q % 5])/12); return layer(d+1.2, [(k/n*d, bell(note(k if up else n-1-k), .9)) for k in range(n)])
def whoosh(d=.5, lo=300, hi=5000): x = T(d); z = rng.normal(0, 1, len(x)); y = bp(z, lo, hi)*np.sin(np.pi*(x/d))**2.2; return y/np.abs(y).max()
def thump(f=70, d=.45): x = T(d); y = np.sin(2*np.pi*(f*x+f*.6*np.exp(-x*22)/22*-1))*np.exp(-x*9)+.25*bp(rng.normal(0, 1, len(x)), 400, 3000)*np.exp(-x*38); return y/np.abs(y).max()
def crunch(d=.32): x = T(d); g = (rng.random(len(x)) < .012)*rng.uniform(.3, 1, len(x)); y = bp(np.convolve(g, np.exp(-np.arange(220)/45))[:len(x)]*rng.normal(0, 1, len(x)), 900, 7500)*np.exp(-x*9); return y/np.abs(y).max()
def tick(): x = T(.09); y = bp(rng.normal(0, 1, len(x)), 2200, 7000)*np.exp(-x*110)+.6*np.sin(2*np.pi*1900*x)*np.exp(-x*95); return y/np.abs(y).max()
def burst(d=1.5): x = T(d); g = (rng.random(len(x)) < .0016*np.exp(-x*1.7))*rng.uniform(.3, 1, len(x)); y = bp(np.convolve(g, np.exp(-np.arange(500)/90))[:len(x)]*rng.normal(0, 1, len(x)), 1500, 9000)+.02*bp(rng.normal(0, 1, len(x)), 200, 1800)*np.exp(-x*5); return y/np.abs(y).max()   # firework crackle
fx = np.zeros((N, 2)); NOTE = [659, 784, 880, 988, 1175]
for k in range(14): put(fx, tick(), k*.5, (-20 if k % 2 == 0 else -27), (-.25, .25)[k % 2])          # clock
put(fx, whoosh(.6, 250, 5000), 1.5, -21)
for i in range(5): c = 2.0+i; put(fx, whoosh(.38, 300, 5500), c-.22, -20+i*.6, (-.45, .45)[i % 2]); put(fx, thump(62+4*i, .42), c, -11); put(fx, bell(NOTE[i], 1.3), c+.03, -18+i*.6); put(fx, bell(NOTE[i]*2, .9), c+.03, -26)   # each second one note higher
put(fx, crunch(.25), 6.3, -26); put(fx, whoosh(1.0, 200, 8000), 6.1, -16)
put(fx, thump(48, .9), MID, -6); put(fx, bell(1318, 2.6), MID, -14); put(fx, bell(1976, 2.4), MID+.04, -18); put(fx, sparkle(True, 26, 1.1), MID+.05, -18)
for at, p, q in ((MID, 0, -13), (7.55, -.6, -18), (8.1, .6, -18), (8.75, -.35, -21), (9.6, .4, -23)): put(fx, burst(), at, q, p); put(fx, thump(70, .5), at, q-1, p)
put(fx, whoosh(.7, 250, 5000), 10.68, -19); put(fx, sparkle(True, 14, .7), 11.1, -25); put(fx, bell(2093, 1.4), 13.6, -20); put(fx, bell(1046, 2.0), 15.0, -20); put(fx, bell(1568, 2.0), 15.0, -23)
a = np.convolve(np.abs(vo).max(1), np.ones(int(.2*SR))/int(.2*SR), 'same'); act = np.clip(a/(a.max()*.09), 0, 1); mu *= (10**((-5.5-7.5*act)/20))[:, None]
g = lambda x, target: x*10**(target/20)/np.sqrt((x[np.abs(x).max(1) > .01]**2).mean())
mu *= (10**((-1.5+5*np.clip((np.arange(N)/SR-MID)/.02, 0, 1))/20))[:, None]   # the party is louder than the countdown
mix = g(vo, -16)+mu+fx*.8
p = subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), 'mix.wav'], input=mix.tobytes(), capture_output=True, check=True); print('mix.wav ok', round(len(mix)/SR, 2))
