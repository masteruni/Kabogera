# Kabogera Christmas 3D reel (1080×1920, 19 s, voice + music + effects)

Every product is a real 3D model built in Blender from the product photos, with the actual labels wrapped on, so the packaging and text stay exact.

| Time | Shot | On screen | Voice |
|---|---|---|---|
| 0–3.6 s | Purple gift box bursts open, all five products fly out | This Christmas, / Unwrap your *glow.* | "This Christmas… unwrap your glow!" |
| 3.6 s | Bar Soap lands in fresh snow, candy canes | CLEANSE | "Cleanse." |
| 5.3 s | Essence among gold and purple baubles | EXFOLIATE | "Exfoliate." |
| 7.1 s | Serum inside a snow globe | TREAT | "Treat." |
| 8.8 s | UV Gel in front of a glowing parol | PROTECT | "Protect." |
| 10.6 s | A Santa hat drops onto the Night Cream | RENEW | "Renew." |
| 12.3–18.9 s | All five under the Christmas tree | The Perfect Series → Gift the *glow.* → MESSAGE US TO ORDER | "The Perfect Series, by Kabogera Beauty. Gift the glow. Message us to order!" |

## Caption
🎁 This Christmas, unwrap your glow.

Cleanse. Exfoliate. Treat. Protect. Renew. ✨ Five steps, one Perfect Series, para sa'yo o pang-regalo. 💜

💬 Message our page to order
💳 GCash · GoTyme · Maya (no COD)

#KabogeraBeauty #ThePerfectSeries #GiftTheGlow #PaskongPinoy #ChristmasGiftIdeas #SkincarePH

## Rebuild
`pip install bpy scipy` · `python3 labels.py` · `./render_all.sh` (about 70 min on 4 cores) · `node text.cjs txt` · `cd audio && python3 build_audio.py` · `./compose.sh`

Any shot as a still for a post: `python3 shots.py cream --still 1.3 --res 1080 --spp 64`
