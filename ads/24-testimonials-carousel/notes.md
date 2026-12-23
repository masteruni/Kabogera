# Testimonials carousel: "Sila na ang magsasalita ✨"

1080×1350, 6 slides: cover, 4 customers, closing slide.
**Do not post yet.** The four customer slides are drafts (`drafts/`) until each has everything below.

## Still needed, per customer
| Customer | Product (from kabogerabeautyjapan.com) | Quote | Before + after photos | Weeks used | Written OK |
|---|---|---|---|---|---|
| Abbie | Perfect Bar Soap | on the site | needed | needed | needed |
| Lovely | "kabogera beauty set": confirm it is the Essentials Set | on the site, shortened | needed | needed | needed |
| Roselyn (affiliate) | Perfect Skin Essentials Set | on the site, shortened | needed | needed | needed |
| Jonalyn (reseller) | Perfect Skin Essentials Set | on the site, shortened | needed | needed | needed |

Quotes keep the customer's own spelling. Ask each customer to approve the exact line. Affiliate and reseller labels stay on the slides, because they earn from sales.

## Finishing a slide
1. Save the photos as `photos/<id>-before.jpg` and `photos/<id>-after.jpg` (ids are in `customers.json`).
2. In `customers.json` fill in `weeks` (a number) and `consent` (the date of the written OK).
3. Run `python3 build.py && node render.cjs`. The red bar goes away and the slide moves to `final/`.

Photos are only cropped to fit. No retouching, filters or colour changes.

## Photo guide to send customers
- Same spot, same time of day, facing the same window. No flash.
- Same distance, face straight to the camera, same expression, hair tied back.
- No makeup, no filter, beauty mode off. Send the original file, not a screenshot.

## Permission message (customer replies in writing)
> Hi [Name]! 💜 Gusto sana naming i-feature ang Kabogera experience mo sa Facebook, Instagram at TikTok namin. Ito ang ilalagay namin:
> • Before at after photos mo (hindi ie-edit)
> • First name mo: [Name]
> • Product at tagal ng paggamit: [product], [__] weeks
> • Quote mo: "[quote]"
>
> Kung okay sa'yo, paki-reply: "Oo, pumapayag ako na i-post ng Kabogera Beauty ang photos, pangalan at quote ko. Totoo ang mga detalye sa itaas."
> Pwede kang tumanggi, at pwede mo ring ipatanggal ang post kahit kailan. Salamat! 💜

Keep a screenshot of each reply, outside this repository. If the customer is under 18, a parent or guardian must agree.

## Caption
Sila na ang magsasalita ✨

Totoong customers, totoong kuwento, sa sarili nilang salita. Swipe para makita ang Perfect Series product na ginamit nila at kung ilang linggo. 💜

Ikaw, ano'ng glow story mo? I-message ang page namin at tutulungan ka naming pumili.

Individual experiences and results may vary. Shared with each customer's permission. Some featured customers are also Kabogera affiliates or resellers.

#KabogeraBeauty #PerfectSeries #GlowBeyondPerfect
