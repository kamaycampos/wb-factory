#!/usr/bin/env python3
"""THE TOPIC COVER: a photo of what the clip is about, Kevin big, his own words (28 Dec 2026).

Kamay, 28 Dec 2026, on the WB thumbnails: "we need better visuals ... if it talks about water, a pic
of water, health health, food, exercise" -> "make the circle where kt is so we see kt more ... his
body" -> "I like those thumbnails, use images that are so attractive to people ... add them live".

The look (the one he approved, v3):
  - top: a striking photo of the clip's topic (water, food, sleep, energy, sugar ...), chosen from
    my_brand/cover_photos/ - free photos (Unsplash License), picked by hand, listed in library.json.
  - Kevin as he looks in THAT clip: head, shoulders and suit, on a gold-framed card.
  - the hook, his own words only, in the brand's colours, the topic word in gold.

    make(src, t_in, t_out, hook_lines, stem) -> stem__cover.jpg (1080x1920), stem__thumb.jpg (1280x720)

Used by kt_cover.make() when my_brand/cover.json says {"style": "topic"}. Anything missing (no
photo, no face) falls back to the house cover, so a clip never loses its cover.
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PHOTOS = os.path.join(ROOT, "my_brand", "cover_photos")
FONT = os.path.join(ROOT, "factory", "assets", "mont_black.ttf")

# topic -> words that name it (in the hook or the clip's folder/file name), first match wins.
TOPICS = [
    ("water-glass-dark", r"\btap\b|restaurant|filter|pollut|fluorid|chlorin|plastic bottle"),
    ("water-splash", r"water|hydrat|thirst|drink"),
    ("sleep-bed", r"sleep|bed\b|bedroom|night|insomnia|nap\b"),
    ("energy-sunrise", r"energy|energetic|tired|fatigue|morning|sunlight|sun\b|wake"),
    ("sugar-cubes", r"sugar|soda|sweet|candy|dessert|sweetener|corn syrup|coke"),
    ("vegetables", r"vegetable|organic|garden|salad|food|eat|diet|nutri|cook|meal|grocery|farm"),
]
GOLD_WORDS = {"water-glass-dark": ["WATER", "TAP"], "water-splash": ["WATER"], "sleep-bed": ["SLEEP"],
              "energy-sunrise": ["ENERGY"], "sugar-cubes": ["SUGAR", "SODA", "SWEET"],
              "vegetables": ["FOOD", "EAT", "ORGANIC", "VEGETABLES"]}


def _brand_colours():
    try:
        st = json.load(open(os.path.join(ROOT, "my_brand", "style.json")))
    except Exception:
        st = {}
    hx = lambda h, d: tuple(int(str(h or d).lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    return (hx(st.get("hook_card_color"), "#0F3B27"), hx(st.get("hook_bar_color") or st.get("accent_color"), "#E9B949"),
            hx(st.get("hook_text_color") or st.get("text_color"), "#FFF6DD"))


def pick_photo(text, seed):
    """(topic, path) of the photo for this clip, or (None, None)."""
    have = sorted(f for f in os.listdir(PHOTOS) if f.endswith(".jpg")) if os.path.isdir(PHOTOS) else []
    if not have:
        return None, None
    low = text.lower().replace("-", " ").replace("_", " ")
    for topic, rx in TOPICS:
        if re.search(rx, low):
            opts = [f for f in have if f.startswith(topic)]
            if opts:
                i = int(hashlib.md5(seed.encode()).hexdigest(), 16) % len(opts)
                return topic, os.path.join(PHOTOS, opts[i])
    opts = [f for f in have if f.startswith("vegetables")] or have          # WB's lane: food
    i = int(hashlib.md5(seed.encode()).hexdigest(), 16) % len(opts)
    return "vegetables", os.path.join(PHOTOS, opts[i])


def _person(im_bgr, face):
    """Kevin's head and shoulders out of the clean source frame (PIL image), or None."""
    from PIL import Image
    if im_bgr is None or not face:
        return None
    h, w = im_bgr.shape[:2]
    x, y, fw, fh = [float(v) for v in face[:4]]
    cx = x + fw / 2
    cw = min(w, fw * 3.4)
    ch = min(h, cw * 1.05)
    top = max(0.0, y - fh * 0.75)
    left = min(max(0.0, cx - cw / 2), w - cw)
    if top + ch > h:
        top = max(0.0, h - ch)
    crop = im_bgr[int(top):int(top + ch), int(left):int(left + cw)][:, :, ::-1]
    return Image.fromarray(crop.copy())


def _words_line(draw, x, y, line, font, gold_set, gold, cream, edge):
    for wd in line.split(" "):
        col = gold if re.sub(r"[^A-Z]", "", wd.upper()) in gold_set else cream
        draw.text((x, y), wd, font=font, fill=col, stroke_width=max(4, font.size // 16), stroke_fill=edge)
        x += draw.textlength(wd + " ", font=font)


def _lines(hook_lines, n=3, width=13):
    words = " ".join(l.strip() for l in hook_lines if l and l.strip()).upper().split()
    out, cur = [], ""
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > width:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        out.append(cur)
    return out[:4]


def build(photo, person, hook_lines, topic, stem):
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
    green, gold, cream = _brand_colours()
    edge = tuple(max(0, c - 10) for c in green)
    gset = set(GOLD_WORDS.get(topic, []))
    pic = Image.open(photo).convert("RGB")
    if topic == "water-glass-dark":
        pic = ImageEnhance.Brightness(pic).enhance(1.15)

    # tall 1080x1920
    W, H = 1080, 1920
    c = Image.new("RGB", (W, H), green)
    hh = 1069
    s = max(W / pic.width, hh / pic.height)
    p2 = pic.resize((int(pic.width * s) + 1, int(pic.height * s) + 1))
    x0, y0 = (p2.width - W) // 2, max(0, (p2.height - hh) // 3)
    c.paste(p2.crop((x0, y0, x0 + W, y0 + hh)), (0, 90))
    g = Image.linear_gradient("L").resize((W, 330))
    c.paste(Image.new("RGB", (W, 330), green), (0, 90 + hh - 330), g)
    gt = Image.linear_gradient("L").resize((W, 140)).transpose(Image.FLIP_TOP_BOTTOM)
    c.paste(Image.new("RGB", (W, 140), green), (0, 90), gt)
    d = ImageDraw.Draw(c)
    CW = 600
    pf = person.resize((CW, int(person.height * CW / person.width)))
    if pf.height > 680:
        pf = pf.crop((0, 0, CW, 680))
    m = Image.new("L", pf.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, pf.width - 1, pf.height - 1), radius=36, fill=255)
    fx, fy = W - CW - 40, 1270 - pf.height
    d.rounded_rectangle((fx - 12, fy - 12, fx + CW + 12, fy + pf.height + 12), radius=46, fill=gold)
    c.paste(pf, (fx, fy), m)
    lines = _lines(hook_lines)
    for wdt in range(14, 26):                     # three lines at most, so the name stays on the cover
        if len(lines) <= 3:
            break
        lines = _lines(hook_lines, width=wdt)
    lines = lines[:3]
    size = 112
    ft = ImageFont.truetype(FONT, size)
    while lines and max(d.textlength(l, font=ft) for l in lines) > 960 and size > 60:
        size -= 4
        ft = ImageFont.truetype(FONT, size)
    lh, y = int(size * 1.12), 1330
    for l in lines:
        _words_line(d, (W - d.textlength(l, font=ft)) / 2, y, l, ft, gset, gold, cream, edge)
        y += lh
    d.rectangle((W / 2 - 170, y + 18, W / 2 + 170, y + 30), fill=gold)
    sf = ImageFont.truetype(FONT, 44)
    label = os.environ.get("KT_COVER_LABEL", "KEVIN TRUDEAU")
    d.text(((W - d.textlength(label, font=sf)) / 2, y + 60), label, font=sf, fill=gold)
    tall = stem + "__cover.jpg"
    c.save(tall, quality=93)
    c.save(stem + "__tcover.jpg", quality=93)     # the posting copy: only topic covers carry this name

    # wide 1280x720 (YouTube)
    W2, H2 = 1280, 720
    w2 = Image.new("RGB", (W2, H2), green)
    s = H2 / pic.height
    p3 = pic.resize((max(760, int(pic.width * s)), H2))
    x0 = (p3.width - 760) // 2
    w2.paste(p3.crop((x0, 0, x0 + 760, H2)), (0, 0))
    gl = Image.linear_gradient("L").rotate(90, expand=True).resize((260, H2))
    w2.paste(Image.new("RGB", (260, H2), green), (500, 0), gl)
    d2 = ImageDraw.Draw(w2)
    CH = 400
    pw = person.resize((int(person.width * CH / person.height), CH))
    if pw.width > 420:
        pw = pw.crop(((pw.width - 420) // 2, 0, (pw.width - 420) // 2 + 420, CH))
    m2 = Image.new("L", pw.size, 0)
    ImageDraw.Draw(m2).rounded_rectangle((0, 0, pw.width - 1, pw.height - 1), radius=26, fill=255)
    px = W2 - pw.width - 40
    d2.rounded_rectangle((px - 9, 31, px + pw.width + 9, 49 + CH), radius=34, fill=gold)
    w2.paste(pw, (px, 40), m2)
    two = _lines(hook_lines, width=24)[:2]
    size = 74
    ft = ImageFont.truetype(FONT, size)
    while two and max(d2.textlength(l, font=ft) for l in two) > 1180 and size > 40:
        size -= 4
        ft = ImageFont.truetype(FONT, size)
    lh = int(size * 1.08)
    y = H2 - 40 - lh * len(two)
    for l in two:
        _words_line(d2, 40, y, l, ft, gset, gold, cream, edge)
        y += lh
    wide = stem + "__thumb.jpg"
    w2.save(wide, quality=93)
    return tall, wide


def make(src, t_in, t_out, hook_lines, stem, best_frame):
    """Topic cover for one clip. Returns (cover, thumb) or (None, None) when it cannot be made."""
    im, face = best_frame(src, t_in, t_out)
    person = _person(im, face)
    if person is None:
        return None, None
    topic, photo = pick_photo(" ".join(hook_lines) + " " + stem, os.path.basename(stem))
    if not photo:
        return None, None
    return build(photo, person, hook_lines, topic, stem)


def enabled():
    try:
        return json.load(open(os.path.join(ROOT, "my_brand", "cover.json"))).get("style") == "topic"
    except Exception:
        return False
