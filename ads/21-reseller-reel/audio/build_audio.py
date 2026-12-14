# Final mix: VO (ElevenLabs, Belle B) at +0.3s, ElevenLabs Music bed ducked under the voice, synth SFX on top, -14 LUFS.
#   python3 build_audio.py   (run from audio/)
import subprocess, numpy as np
SR, LEN, VO_AT = 48000, 28.0, 0.3
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
N = int(LEN * SR); fit = lambda x: np.pad(x, ((0, max(0, N - len(x))), (0, 0)))[:N]
vo = np.zeros((N, 2)); v = load('vo.mp3'); i = int(VO_AT * SR); vo[i:i + len(v)] = v[:N - i]
mu = fit(load('music.mp3')); t = np.arange(N) / SR; mu *= (np.clip(t / 0.3, 0, 1) * np.clip((LEN - t) / 1.5, 0, 1))[:, None]
e = np.convolve(np.abs(vo).max(1), np.ones(int(.25 * SR)) / int(.25 * SR), 'same'); act = np.clip(e / (e.max() * 0.08), 0, 1)
act = np.convolve(act, np.ones(int(.15 * SR)) / int(.15 * SR), 'same'); mu *= (10 ** ((-12 - 7 * act) / 20))[:, None]
sfx = fit(load('sfx-mix.wav'))
mix = vo * 10 ** (1.5 / 20) + mu + sfx * 0.9
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=9', '-ar', str(SR), 'mix.wav'], input=mix.tobytes(), check=True)
print('mix.wav ok')
