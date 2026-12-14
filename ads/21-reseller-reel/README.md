# 21 · Resellers & affiliates Reel (1080×1920, 28s)

Recruitment Reel built from the ads/20 scenes. Canvas animation (`reel.html` + `lib.js`), beats timed to the voiceover's word timings.

- VO: ElevenLabs, Belle B – Premium Ad Narrator (eleven_v4), placed at +0.3s (`audio/vo.mp3`).
- Music: generated with ElevenLabs Music v2.5 (`audio/music.mp3`, instrumental; transcription check found no vocals).
- SFX: synthesized locally (`audio/sfx/`, ../01-distributors-abroad/tools/synth_sfx.py + coin/stamp/type in this session). Epidemic Sound
  downloads were refused ("no permission") on the currently connected account.
- Claims: affiliate 10% commission on qualifying purchases with a personal code; no stock/packing/shipping; approval and program terms apply.

Rebuild: `node render.mjs events reel.html audio/events.json --root ../..` → `cd audio && python3 ../mix.py cues.json sfx-mix.wav --lib sfx --events events.json --len 28 && python3 build_audio.py` →
`node render.mjs video reel.html "out/Kabogera resellers & affiliates - 1080x1920.mp4" --fps 25 --scale 1 --audio audio/mix.wav --root ../..`
