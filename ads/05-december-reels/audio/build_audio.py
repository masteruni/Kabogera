# python3 build_audio.py <reel> <music.wav> <music_start_s> <length_s>   -> "<reel> - mix.wav" (music + SFX, -14 LUFS)
import sys, subprocess, numpy as np
reel, music, ss, L = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); SR = 48000; N = int(L * SR)
subprocess.run(['python3', '../mix.py', f'cues-{reel}.json', f'sfx-{reel}.wav', '--lib', 'sfx', '--events', f'events-{reel}.json', '--len', str(L)], check=True, stdout=subprocess.DEVNULL)
load = (lambda p, a=None: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error'] + (['-ss', str(a), '-t', str(L)] if a is not None else []) + ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64))
fit = lambda x: np.pad(x, ((0, max(0, N - len(x))), (0, 0)))[:N]
mu, sfx = fit(load(music, ss)), fit(load(f'sfx-{reel}.wav')); t = np.arange(N) / SR
mu *= (np.clip(t / 0.5, 0, 1) * np.clip((L - t) / 1.6, 0, 1))[:, None] * 10 ** (-6 / 20)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.0:LRA=9', f'{reel} - mix.wav'], input=(mu + sfx).tobytes(), check=True)
print(reel, 'ok')
