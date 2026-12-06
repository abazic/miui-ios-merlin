#!/usr/bin/env python3
"""Generate original iOS-dark-inspired preview icons for the Merlin theme project.

These are artwork previews, not yet a MIUI-importable icon pack. The final MTZ
icon mapping and required nested archive format must be validated separately.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 512
ICONS = {
    "app.source.getcontact": ("GC", "contacts"),
    "co.id.bankbsi.superapp": ("BSI", "bank"),
    "com.amazon.appmanager": ("AM", "apps"),
    "com.amazon.mShop.android.shopping": ("a", "shopping"),
    "com.apps.MyXL": ("XL", "mobile"),
    "com.canva.editor": ("C", "design"),
    "com.duolingo": ("D", "learning"),
    "com.emeint.android.fawryretailer.generic": ("FW", "wallet"),
    "com.facemoji.lite.xiaomi": ("F", "keyboard"),
    "com.flightradar24free": ("FR", "flight"),
    "com.github.android": ("GH", "code"),
    "com.google.android.apps.bard": ("G", "spark"),
    "com.google.android.apps.docs": ("D", "document"),
    "com.google.android.apps.docs.editors.sheets": ("S", "grid"),
    "com.google.android.apps.labs.language.tailwind": ("AI", "spark"),
    "com.google.android.apps.photos": ("P", "photos"),
    "com.google.android.contactkeys": ("K", "contacts"),
    "com.google.android.keep": ("K", "note"),
    "com.google.android.safetycore": ("S", "shield"),
    "com.google.ar.core": ("AR", "cube"),
    "com.google.ar.lens": ("L", "lens"),
    "com.grabtaxi.passenger": ("G", "car"),
    "com.huami.watch.hmwatchmanager": ("Z", "watch"),
    "com.instagram.android": ("IG", "social"),
    "com.instagram.barcelona": ("T", "social"),
    "com.kai.kaiticketing": ("KT", "ticket"),
    "com.maxrave.simpmusic": ("M", "music"),
    "com.mi.android.globalminusscreen": ("−", "feed"),
    "com.micredit.in": ("MC", "wallet"),
    "com.mi.health": ("H", "health"),
    "com.miui.mediaeditor": ("ME", "edit"),
    "com.miui.newmidrive": ("D", "cloud"),
    "com.mycompany.wcalculator": ("=", "calculator"),
    "com.pinterest": ("P", "social"),
    "com.ristekmuslim.kamusarabindo": ("K", "book"),
    "com.shopee.id": ("S", "shopping"),
    "com.telkom.mwallet": ("T", "wallet"),
    "com.ubercab": ("U", "car"),
    "com.ucare.we": ("W", "health"),
    "com.whatsapp.w4b": ("WA", "chat"),
    "com.zhiliaoapp.musically.go": ("♪", "music"),
    "id.co.bankbkemobile.digitalbank": ("BK", "bank"),
    "id.dana": ("D", "wallet"),
    "id.or.nu.app": ("NU", "app"),
    "notion.id": ("N", "note"),
    "org.kde.kdeconnect_tp": ("K", "connect"),
    "org.spotube.spotube": ("S", "music"),
    "org.telegram.messenger": ("TG", "chat"),
    "ovo.id": ("OVO", "wallet"),
}

BG_TOP = (20, 34, 62)
BG_BOTTOM = (5, 9, 20)
BLUE = (57, 145, 255)
WHITE = (239, 245, 255)


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def make_icon(label: str, kind: str) -> Image.Image:
    # Draw a smooth vertical navy gradient.
    image = Image.new("RGB", (SIZE, SIZE))
    pixels = image.load()
    for y in range(SIZE):
        t = y / (SIZE - 1)
        color = tuple(round(BG_TOP[i] * (1 - t) + BG_BOTTOM[i] * t) for i in range(3))
        for x in range(SIZE):
            pixels[x, y] = color

    # Soft blue radial glow behind the glyph.
    glow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    gp = glow.load()
    cx, cy = SIZE // 2, SIZE // 2
    radius = 205
    for y in range(SIZE):
        for x in range(SIZE):
            d = math.hypot(x - cx, y - cy)
            if d < radius:
                alpha = int(34 * (1 - d / radius) ** 2)
                gp[x, y] = (*BLUE, alpha)
    image = Image.alpha_composite(image.convert("RGBA"), glow)

    # Rounded-square tile with a subtle blue edge.
    mask = Image.new("L", (SIZE, SIZE), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((20, 20, SIZE - 20, SIZE - 20), radius=112, fill=255)
    tile = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.rounded_rectangle((20, 20, SIZE - 20, SIZE - 20), radius=112,
                         fill=(9, 17, 33, 245), outline=(58, 112, 185, 150), width=3)
    image = Image.alpha_composite(image, tile)

    draw = ImageDraw.Draw(image)
    # A restrained luminous accent above the label.
    draw.rounded_rectangle((SIZE // 2 - 48, 104, SIZE // 2 + 48, 114),
                           radius=5, fill=(*BLUE, 230))

    font_size = 150 if len(label) <= 2 else (112 if len(label) <= 3 else 82)
    font = load_font(font_size)
    bbox = draw.textbbox((0, 0), label, font=font, stroke_width=0)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((SIZE - tw) / 2, (SIZE - th) / 2 - bbox[1] - 2),
              label, font=font, fill=WHITE)

    # Tiny category caption keeps preview artwork legible and consistent.
    caption_font = load_font(24)
    caption = kind.upper()
    cb = draw.textbbox((0, 0), caption, font=caption_font)
    cw = cb[2] - cb[0]
    draw.text(((SIZE - cw) / 2, 365), caption, font=caption_font,
              fill=(116, 165, 224, 220))
    return image.convert("RGB")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="assets/icons/generated")
    args = parser.parse_args()
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)

    for package, (label, kind) in ICONS.items():
        make_icon(label, kind).save(output / f"{package}.png", optimize=True)

    print(f"Generated {len(ICONS)} preview icons in {output}")


if __name__ == "__main__":
    main()
