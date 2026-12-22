# Kabogera Christmas reel in three.js: "Follow the ribbon" (1080×1920, 19 s)

One continuous camera take, drawn entirely in code with three.js (no Blender, no AI images). A gold bow comes undone, the ribbon runs around a giant tree switching its lights on, and each product swings in where it passes. The star lights up, then all five products fly down to the snow.

| Time | On screen | Voice |
|---|---|---|
| 0–1.4 s | Gold bow on the tree: This Christmas, | "This Christmas…" |
| 1.4–3.4 s | Bow bursts, ribbon circles the tree: UNWRAP YOUR *glow.* | "unwrap your glow!" |
| 3.6 s | CLEANSE · Perfect Bar Soap | "Cleanse." |
| 5.3 s | EXFOLIATE · Multi Action Essence | "Exfoliate." |
| 7.1 s | TREAT · Ultimate Serum | "Treat." |
| 8.8 s | PROTECT · Illuminating UV Gel SPF 50 | "Protect." |
| 10.6 s | RENEW · Renew & Resurfacing Night Cream | "Renew." |
| 12.3–15.5 s | The star lights up, products land in the snow: The Perfect Series | "The Perfect Series, by Kabogera Beauty." |
| 15.7–18.9 s | Gift the *glow.* / MESSAGE US TO ORDER | "Gift the glow. Message us to order!" |

Voice and music are the same recordings as `ads/22-christmas-3d`; the sound effects are new.

## Caption
🎀 Sundan ang ribbon… this Christmas, unwrap your glow.

Cleanse. Exfoliate. Treat. Protect. Renew. ✨ Limang steps, one Perfect Series, para sa'yo o pang-regalo. 💜

💬 Message our page to order
💳 GCash · GoTyme · Maya (no COD)

#KabogeraBeauty #ThePerfectSeries #GiftTheGlow #PaskongPinoy #ChristmasGiftIdeas #SkincarePH

## Files and rebuild
`kit.js` products, ribbon, tree · `scene.js` lights, camera path, timing, rendering · `text.html` titles · `vendor/` three.js r170 (MIT)

`./render_all.sh` · `node text.cjs txt` · `cd audio && python3 build_audio.py` · `./compose.sh`

Any moment as a still for a post: `node render.cjs stills --n 24 7.9` (time in seconds, full 1080×1920)
