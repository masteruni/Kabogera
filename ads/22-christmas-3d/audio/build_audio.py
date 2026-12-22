# Audio for the 3D reel: VO phrases placed on their shots, music bed whose lift lands on the box burst, bells and snow made in numpy, -14 LUFS.
import subprocess, json, numpy as np
from scipy.signal import butter, sosfilt
SR, LEN, BURST = 48000, 454/24, 1.40; N = int(LEN*SR); rng = np.random.default_rng(4)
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
# --- music
m = load('music.mp3'); s = int((16.0-BURST)*SR); em = np.abs(m[int(15.2*SR):int(16.8*SR)]).max(1); w = 480; r = np.array([np.sqrt((em[i:i+w]**2).mean()) for i in range(0, len(em)-w, w)]); k = int(np.argmax(np.diff(np.convolve(r, np.ones(6)/6, 'same')))); lift = 15.2+k*w/SR; print('lift at', round(lift, 3))
mu = m[int((lift-BURST)*SR):][:N].copy(); t = np.arange(N)/SR; mu *= (np.clip(t/.4, 0, 1)*np.clip((LEN-t)/1.6, 0, 1)**1.3)[:, None]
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
fx = np.zeros((N, 2)); C = [86/24+42/24*i for i in range(6)]
for i in range(5): put(fx, jingle(.35), .7+i*.11, -24+i*1.6, -.3+.15*i)
put(fx, whoosh(.7, 200, 6000), BURST-.62, -17); put(fx, thump(60, .6), BURST, -9); put(fx, sparkle(), BURST+.02, -17); put(fx, jingle(.6), BURST+.1, -19)
for i, c in enumerate(C): put(fx, whoosh(.36), c-.22, -20, (-.4, .4)[i % 2]); put(fx, jingle(.4), c, -24)
put(fx, thump(85), C[0]+.34, -11); put(fx, crunch(), C[0]+.34, -15)                        # soap lands in snow
[put(fx, bell(f, 1.3), C[1]+d, -23, p) for f, d, p in ((1568, .08, -.4), (2093, .3, .4), (1318, .62, 0))]   # baubles
put(fx, bell(2637, 2.0), C[2]+.05, -20); put(fx, sparkle(False, 12, .8), C[2]+.3, -26)      # snow globe
put(fx, sparkle(True, 12, .5), C[3]+.12, -22)                                                # parol lights
put(fx, whoosh(.4, 400, 3000), C[4]+.12, -20); put(fx, thump(110, .3), C[4]+.5, -14); put(fx, jingle(.35), C[4]+.55, -21)   # hat lands
put(fx, sparkle(True, 22, 1.3), C[5]+.2, -25); put(fx, bell(1046, 2.4), 15.75, -19); put(fx, bell(1568, 2.4), 15.87, -21); put(fx, bell(2093, 1.2), 17.2, -19)
a = np.convolve(np.abs(vo).max(1), np.ones(int(.2*SR))/int(.2*SR), 'same'); act = np.clip(a/(a.max()*.09), 0, 1); mu *= (10**((-8-7*act)/20))[:, None]
g = lambda x, target: x*10**(target/20)/np.sqrt((x[np.abs(x).max(1) > .01]**2).mean())
mix = g(vo, -16)+mu+fx*.8
p = subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', str(SR), 'mix.wav'], input=mix.tobytes(), capture_output=True, check=True); print('mix.wav ok', round(len(mix)/SR, 2))
