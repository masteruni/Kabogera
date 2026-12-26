# Premium New Year statics: captions and suggested dates

Six feed posts (1080×1350), in `final/`. These replace the playful set in `ads/25-new-year-statics/`. Dates are suggestions.

**1. Bagong taon, bagong glow · Dec 31 or Jan 1**
Bagong taon, bagong glow. ✨ Happy New Year mula sa Kabogera Beauty!
Ano'ng glow goal mo ngayong 2027? I-comment mo na. 💜
#KabogeraBeauty #BagongTaon2027 #GlowBeyondPerfect

**2. Tapos na ang party. Reset na. · Jan 2**
Tapos na ang puyatan at handaan. Balik na sa basics. 🫧
Step 1: Perfect Bar Soap. Pabulain, i-massage sa basang balat, banlawang mabuti.
I-message ang page namin para mag-order.
#KabogeraBeauty #PerfectBarSoap

**3. Limang hakbang, isang glow · Jan 5**
Limang hakbang. Isang magandang ritual. ✨
1 Cleanse · Perfect Bar Soap
2 Exfoliate · Multi Action Essence
3 Treat · Ultimate Serum
4 Protect · Illuminating UV Gel SPF 50 (umaga)
5 Renew · Night Cream (gabi)
Bago sa essence? Dahan-dahanin at sundin ang label.
#KabogeraBeauty #PerfectSeries

**4. Umaga / Gabi · Jan 8**
Magkaiba ang huling step mo sa umaga at sa gabi. ☀️🌙
Umaga: tapusin sa UV Gel SPF 50.
Gabi: tapusin sa Night Cream.
I-save para hindi makalimutan. 💜
Note: ang Night Cream ay may retinyl palmitate. Iwasan kung buntis, at magtanong muna sa doktor kung nagpaplano o nagpapasuso.
#KabogeraBeauty #SkincareRoutine

**5. Aling step ang lagi mong ini-skip? · Jan 12**
Umamin ka na. 😅 I-comment ang number:
1 Cleanse · 2 Exfoliate · 3 Treat · 4 Protect · 5 Renew
I-tag ang kaibigang guilty din.
#KabogeraBeauty #PerfectSeries

**6. Kahit maulap, mag-SPF · Jan 15**
Maulap man, may UV pa rin. ☁️☀️
Illuminating UV Gel SPF 50: ilagay 15 minutes bago lumabas, at ulitin at least every 2 hours kapag nasa labas.
I-message ang page namin para mag-order.
#KabogeraBeauty #SPF50 #UVGel

## Rebuilding
1. Convert `brand/fonts/InstrumentSerif-normal-400.woff2` to .ttf and set `DIGITS=<path to the ttf>` (used for the gold 2027).
2. `python3 sets.py art 100 72 year steps spf am pm niches water` renders the scenes (needs Blender's `bpy` module; uses the product models in `ads/22-christmas-3d/`).
3. `python3 build.py && node render.cjs` adds the type and writes `final/`.
