#!/usr/bin/env python3
"""Генератор HD-спрайтов для мода Fish Furnace (рыбная печка).
Рисует тело печки (с прозрачным фоном по маске силуэта), 12-кадровый огонь,
иконку, иконку технологии и thumbnail. numpy/PIL, суперсэмплинг 4x."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import os, math, zipfile

S = 4
def P(v): return int(round(v * S))
def LW(v): return max(1, int(round(v * S)))

def radial(w, h, cx, cy, light, dark, maxr):
    ys, xs = np.mgrid[0:h, 0:w]
    d = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / maxr
    d = np.clip(d, 0, 1)
    arr = np.empty((h, w, 3), np.uint8)
    for i in range(3):
        arr[..., i] = (light[i] * (1 - d) + dark[i] * d).astype(np.uint8)
    a = np.full((h, w, 1), 255, np.uint8)
    return np.dstack([arr, a])

def new_img(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))

def soft_shadow(img, cx, cy, rx, ry, alpha=85, blur=5):
    w, h = img.size
    sh = Image.new("L", (w, h), 0)
    ImageDraw.Draw(sh).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S))
    ov = Image.new("RGBA", (w, h), (0, 0, 0, alpha))
    ov.putalpha(sh)
    return Image.alpha_composite(img, ov)

def ell(d, cx, cy, rx, ry, fill=None, outline=None, ow=0):
    if fill is not None:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill)
    if outline is not None:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=outline, width=ow)

TEAL_L = (96, 205, 218)
TEAL   = (47, 154, 168)
TEAL_D = (26, 107, 117)
TEAL_ED = (14, 66, 74)
STONE_ED = (38, 42, 50)
SCALE_C = (150, 158, 168)
RIVET = (112, 119, 129)
RIVET_ED = (70, 76, 86)

def draw_body():
    W, H = P(72), P(96)
    img = new_img(W, H)
    img = soft_shadow(img, P(36), P(88), P(30), P(8), alpha=85, blur=5)
    # маска силуэта (тело + плавники)
    mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
    md.ellipse([P(6), P(22), P(66), P(90)], fill=255)
    md.polygon([(P(36), P(1)), (P(19), P(26)), (P(53), P(26))], fill=255)
    md.polygon([(P(26), P(22)), (P(46), P(22)), (P(36), P(7))], fill=255)
    md.polygon([(P(7), P(55)), (P(0), P(44)), (P(4), P(68))], fill=255)
    md.polygon([(P(65), P(55)), (P(72), P(44)), (P(68), P(68))], fill=255)
    grad = Image.fromarray(radial(W, H, P(27), P(40), (190, 196, 205), (84, 90, 100), P(50)), "RGBA")
    grad.putalpha(mask)
    body = grad
    d = ImageDraw.Draw(body)
    # плавники
    d.polygon([(P(36), P(1)), (P(19), P(26)), (P(53), P(26))], fill=TEAL, outline=TEAL_ED, width=LW(1.5))
    d.polygon([(P(26), P(22)), (P(46), P(22)), (P(36), P(7))], fill=TEAL, outline=TEAL_ED, width=LW(1.5))
    d.polygon([(P(7), P(55)), (P(0), P(44)), (P(4), P(68))], fill=TEAL, outline=TEAL_ED, width=LW(1.5))
    d.polygon([(P(65), P(55)), (P(72), P(44)), (P(68), P(68))], fill=TEAL, outline=TEAL_ED, width=LW(1.5))
    for ax, ay, bx, by in [(P(19), P(26), P(36), P(4)), (P(53), P(26), P(36), P(4)),
                           (P(7), P(55), P(3), P(66)), (P(65), P(55), P(69), P(66))]:
        d.line([ax, ay, bx, by], fill=TEAL_D, width=LW(0.8))
    # обводка тела
    ell(d, P(36), P(56), P(30), P(34), outline=STONE_ED, ow=LW(2))
    # нижнее затенение
    sh2 = new_img(W, H); ImageDraw.Draw(sh2).ellipse([P(6), P(56), P(66), P(90)], fill=(0, 0, 0, 55)); sh2.putalpha(mask)
    body = Image.alpha_composite(body, sh2); d = ImageDraw.Draw(body)
    # чешуя
    row = 0
    for ry in range(P(32), P(76), P(7)):
        off = P(7) if row % 2 == 0 else 0
        for rx in range(P(13) + off, P(60), P(14)):
            d.arc([rx - P(6), ry - P(6), rx + P(6), ry + P(6)], 0, 180, fill=SCALE_C, width=LW(1.2))
        row += 1
    # заклёпки
    for (rx, ry) in [(P(14), P(40)), (P(58), P(40)), (P(11), P(60)), (P(61), P(60)), (P(36), P(30))]:
        d.ellipse([rx - P(1.6), ry - P(1.6), rx + P(1.6), ry + P(1.6)], fill=RIVET, outline=RIVET_ED, width=LW(0.7))
    # трещинки
    d.line([P(20), P(66), P(26), P(72), P(24), P(78)], fill=(60, 65, 73), width=LW(0.7))
    d.line([P(52), P(64), P(48), P(70)], fill=(60, 65, 73), width=LW(0.7))
    # рот-топка
    mc = (P(36), P(70))
    d.rounded_rectangle([mc[0] - P(15), mc[1] - P(11), mc[0] + P(15), mc[1] + P(11)], radius=P(8), fill=(20, 13, 8))
    eg = new_img(W, H); ImageDraw.Draw(eg).ellipse([mc[0] - P(12), mc[1] - P(9), mc[0] + P(12), mc[1] + P(9)], fill=(255, 140, 40, 235)); eg.putalpha(mask)
    eg = eg.filter(ImageFilter.GaussianBlur(P(2)))
    body = Image.alpha_composite(body, eg); d = ImageDraw.Draw(body)
    d.rounded_rectangle([mc[0] - P(15), mc[1] - P(11), mc[0] + P(15), mc[1] + P(11)], radius=P(8), outline=(255, 150, 60), width=LW(1.5))
    # глаза
    for ex in (P(26), P(46)):
        d.ellipse([ex - P(5), P(46) - P(5), ex + P(5), P(46) + P(5)], fill=(238, 242, 245), outline=STONE_ED, width=LW(1))
        d.ellipse([ex - P(2.4), P(46) - P(2.4), ex + P(2.4), P(46) + P(2.4)], fill=(21, 25, 30))
        d.ellipse([ex - P(1), P(45) - P(1), ex + P(1), P(45) + P(1)], fill=(255, 255, 255))
        d.arc([ex - P(5), P(40), ex + P(5), P(52)], 200, 340, fill=TEAL, width=LW(2))
    # жабры
    for gx in (P(18), P(54)):
        d.arc([gx - P(4), P(42), gx + P(4), P(52)], 30, 150, fill=TEAL_D, width=LW(1))
    # верхний блик
    d.arc([P(6), P(22), P(66), P(90)], 200, 250, fill=(205, 211, 219), width=LW(2))
    img = Image.alpha_composite(img, body)
    nr = img.resize((72, 96), Image.LANCZOS)
    hr = img.resize((144, 192), Image.LANCZOS)
    return nr, hr

def draw_flame(frame, nframes=12):
    fw, fh = P(24), P(28)
    img = new_img(fw, fh); d = ImageDraw.Draw(img)
    t = frame / nframes
    sway = math.sin(t * 4 * math.pi) * P(1.4)
    hs = 0.82 + 0.20 * math.sin(t * 2 * math.pi)
    hs2 = 0.88 + 0.16 * math.sin(t * 3 * math.pi + 1)
    cx = fw // 2 + int(sway)
    top = int(fh * (1 - (0.50 * hs + 0.06)))
    g = new_img(fw, fh); ImageDraw.Draw(g).ellipse([cx - P(11), int(fh * 0.18), cx + P(11), fh], fill=(255, 120, 30, 120))
    g = g.filter(ImageFilter.GaussianBlur(P(2))); img = Image.alpha_composite(img, g); d = ImageDraw.Draw(img)
    w = P(9) * hs
    d.polygon([(cx, fh - 1), (cx - int(w), int(fh * 0.5)), (cx - int(w * 0.5), top),
               (cx, top - int(P(6) * hs)), (cx + int(w * 0.5), top), (cx + int(w), int(fh * 0.5))], fill=(255, 122, 26))
    w2 = P(5.5) * hs2
    d.polygon([(cx, fh - 1), (cx - int(w2), int(fh * 0.55)), (cx, top + int(P(4))), (cx + int(w2), int(fh * 0.55))], fill=(255, 177, 58))
    d.ellipse([cx - P(3), int(fh * 0.55), cx + P(3), int(fh * 0.62) + P(4)], fill=(255, 240, 176))
    for k in range(2):
        sx = cx + int(math.sin(frame * 1.3 + k * 2) * P(4))
        sy = int(top - P(2) - k * P(3))
        d.ellipse([sx - P(1), sy - P(1), sx + P(1), sy + P(1)], fill=(255, 220, 120, 200))
    return img

def make_icon(src, size):
    sc = int(size * 0.94)
    r = src.resize((sc, int(sc * 192 / 144)), Image.LANCZOS)
    out = new_img(size, size)
    out.paste(r, ((size - sc) // 2, (size - int(sc * 192 / 144)) // 2), r)
    return out

def main():
    root = "mods/fish-furnace"
    os.makedirs(f"{root}/graphics/entity/fish-furnace", exist_ok=True)
    os.makedirs(f"{root}/graphics/icons", exist_ok=True)
    os.makedirs(f"{root}/graphics/tech", exist_ok=True)
    os.makedirs(f"{root}/releases", exist_ok=True)

    nr, hr = draw_body()
    nr.save(f"{root}/graphics/entity/fish-furnace/fish-furnace.png")
    hr.save(f"{root}/graphics/entity/fish-furnace/hr-fish-furnace.png")

    frames = [draw_flame(i) for i in range(12)]
    hr_sheet = new_img(48 * 12, 56)
    nr_sheet = new_img(24 * 12, 28)
    for i, f in enumerate(frames):
        hr_sheet.paste(f.resize((48, 56), Image.LANCZOS), (i * 48, 0))
        nr_sheet.paste(f.resize((24, 28), Image.LANCZOS), (i * 24, 0))
    hr_sheet.save(f"{root}/graphics/entity/fish-furnace/hr-fish-furnace-fire.png")
    nr_sheet.save(f"{root}/graphics/entity/fish-furnace/fish-furnace-fire.png")

    make_icon(hr, 128).save(f"{root}/graphics/icons/hr-fish-furnace.png")
    make_icon(nr, 64).save(f"{root}/graphics/icons/fish-furnace.png")

    tech = new_img(256, 256)
    ImageDraw.Draw(tech).ellipse([18, 18, 238, 238], fill=(30, 34, 40), outline=(60, 67, 76), width=6)
    glow = new_img(256, 256); ImageDraw.Draw(glow).ellipse([40, 40, 216, 216], fill=(40, 120, 130, 70))
    glow = glow.filter(ImageFilter.GaussianBlur(16)); tech = Image.alpha_composite(tech, glow)
    b = hr.resize((150, 200), Image.LANCZOS)
    tech.paste(b, ((256 - 150) // 2, (256 - 200) // 2), b)
    tech.save(f"{root}/graphics/tech/fish-furnace.png")

    thumb = Image.new("RGB", (144, 144), (22, 26, 31))
    ImageDraw.Draw(thumb).ellipse([8, 8, 136, 136], fill=(26, 30, 36))
    bn = nr.resize((98, 130), Image.LANCZOS)
    thumb.paste(bn, ((144 - 98) // 2, (144 - 130) // 2 + 6), bn)
    thumb.save(f"{root}/thumbnail.png")

    prev = nr.copy()
    fl = frames[6].resize((24, 28), Image.LANCZOS)
    prev.paste(fl, (24, 52), fl)
    prev.save(".assets/preview.png")
    # собрать релизный zip в папку releases/
    out = f"{root}/releases/fish-furnace_1.0.0.zip"
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for r2, _, files in os.walk(root):
            if "releases" in r2.split(os.sep):
                continue
            for fn in files:
                p = os.path.join(r2, fn)
                z.write(p, p.replace("\\", "/"))
    print("ok ->", out)

if __name__ == "__main__":
    main()
