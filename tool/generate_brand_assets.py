#!/usr/bin/env python3
"""Generate the DagKompas PNG and Windows ICO from original vector artwork."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
ASSET = ROOT / "assets" / "brand" / "dagkompas-icon.png"
WINDOWS_ICON = ROOT / "windows" / "runner" / "resources" / "app_icon.ico"
S = 768


def vertical_gradient(size, top, bottom):
    width, height = size
    image = Image.new("RGBA", size)
    pixels = image.load()
    for y in range(height):
        factor = y / max(1, height - 1)
        color = tuple(round(top[i] * (1 - factor) + bottom[i] * factor) for i in range(4))
        for x in range(width):
            pixels[x, y] = color
    return image


def masked_gradient(size, top, bottom, mask):
    image = vertical_gradient(size, top, bottom)
    image.putalpha(mask)
    return image


def main():
    ASSET.parent.mkdir(parents=True, exist_ok=True)
    canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Rounded midnight-indigo tile.
    tile = vertical_gradient((S, S), (39, 31, 78, 255), (14, 25, 48, 255))
    tile_mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(tile_mask).rounded_rectangle((22, 22, S - 22, S - 22), radius=150, fill=255)
    tile.putalpha(tile_mask)
    canvas.alpha_composite(tile)

    # Gentle sunrise glow.
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((210, 230, 558, 575), fill=(249, 146, 117, 100))
    canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(52)))

    # Compass bezel and inner face.
    face = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    fd = ImageDraw.Draw(face)
    fd.ellipse((92, 92, 676, 676), fill=(37, 28, 78, 255), outline=(169, 112, 231, 255), width=22)
    fd.ellipse((119, 119, 649, 649), outline=(93, 186, 225, 255), width=10)
    inner = vertical_gradient((480, 480), (29, 43, 82, 255), (9, 31, 55, 255))
    inner_mask = Image.new("L", (480, 480), 0)
    ImageDraw.Draw(inner_mask).ellipse((0, 0, 479, 479), fill=255)
    inner.putalpha(inner_mask)
    face.alpha_composite(inner, (144, 144))
    canvas.alpha_composite(face)

    # Sunrise, clipped at the horizon.
    sun_mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(sun_mask).ellipse((265, 270, 503, 508), fill=255)
    clip = Image.new("L", (S, S), 0)
    ImageDraw.Draw(clip).rectangle((0, 0, S, 426), fill=255)
    sun_mask = Image.composite(sun_mask, Image.new("L", (S, S), 0), clip)
    canvas.alpha_composite(masked_gradient((S, S), (255, 207, 113, 255), (239, 112, 111, 255), sun_mask))

    # Distant hills and horizon.
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    hills = [(128, 438), (225, 365), (300, 424), (382, 350), (470, 428), (552, 374), (640, 438), (640, 600), (128, 600)]
    ld.polygon(hills, fill=(12, 49, 73, 255))
    ld.line(hills[:7], fill=(92, 188, 193, 230), width=8, joint="curve")
    canvas.alpha_composite(layer)

    # Winding path toward the sunrise.
    road = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    rd = ImageDraw.Draw(road)
    points = [(380, 660), (400, 610), (465, 567), (458, 534), (399, 501), (383, 471), (398, 444)]
    rd.line(points, fill=(47, 199, 183, 255), width=58, joint="curve")
    rd.line(points, fill=(177, 247, 215, 255), width=18, joint="curve")
    canvas.alpha_composite(road)

    # Compass needles and centre pin.
    needles = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    nd = ImageDraw.Draw(needles)
    nd.polygon([(384, 55), (315, 245), (384, 205)], fill=(142, 91, 225, 255))
    nd.polygon([(384, 55), (384, 205), (453, 245)], fill=(239, 113, 156, 255))
    nd.polygon([(110, 384), (235, 330), (210, 384), (235, 438)], fill=(83, 163, 224, 255))
    nd.polygon([(658, 384), (533, 330), (558, 384), (533, 438)], fill=(162, 108, 225, 255))
    nd.polygon([(384, 713), (330, 570), (384, 600), (438, 570)], fill=(80, 196, 184, 255))
    nd.ellipse((353, 352, 415, 414), fill=(250, 213, 139, 255), outline=(255, 255, 255, 230), width=7)
    nd.ellipse((369, 368, 399, 398), fill=(48, 53, 91, 255))
    canvas.alpha_composite(needles)

    ImageDraw.Draw(canvas).ellipse((92, 92, 676, 676), outline=(117, 109, 225, 230), width=5)
    icon = canvas.resize((512, 512), Image.Resampling.LANCZOS)
    icon.save(ASSET, format="PNG", optimize=True)

    # Flutter's Windows runner uses this ICO path. The file is absent in non-Windows jobs.
    if WINDOWS_ICON.parent.exists():
        icon.save(WINDOWS_ICON, format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])

    print(f"Generated {ASSET}")
    if WINDOWS_ICON.exists():
        print(f"Generated {WINDOWS_ICON}")


if __name__ == "__main__":
    main()
