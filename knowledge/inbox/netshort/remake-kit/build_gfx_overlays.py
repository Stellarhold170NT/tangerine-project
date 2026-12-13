from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\gfx\gd7")
OUT_DIR.mkdir(parents=True, exist_ok=True)
W, H = 1440, 2560

def load_font(size: int, bold: bool = True, mono: bool = False):
    candidates = []
    if mono:
        candidates = ["C:/Windows/Fonts/consolab.ttf", "C:/Windows/Fonts/lucon.ttf"]
    elif bold:
        candidates = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/calibrib.ttf"]
    else:
        candidates = ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw_location_tag(filename: str, lines: list[str], y_center: int = 440):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = load_font(84, bold=True)
    widths, heights = [], []
    for ln in lines:
        bbox = draw.textbbox((0, 0), ln, font=font)
        widths.append(bbox[2] - bbox[0])
        heights.append(bbox[3] - bbox[1])
    box_w = max(widths) + 140
    box_h = sum(heights) + (len(lines) - 1) * 28 + 80
    x0, y0 = (W - box_w) // 2, y_center - box_h // 2
    x1, y1 = x0 + box_w, y0 + box_h

    # Translucent dark plate + metallic silver bracket lines (matching Ep01 style)
    draw.rectangle([x0, y0, x1, y1], fill=(12, 15, 16, 165), outline=(219, 210, 205, 180), width=3)
    c = 28
    for (cx, cy, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        draw.line([(cx, cy), (cx + dx * c, cy)], fill=(255, 255, 255, 235), width=6)
        draw.line([(cx, cy), (cx, cy + dy * c)], fill=(255, 255, 255, 235), width=6)

    cur_y = y0 + 36
    for ln, tw, th in zip(lines, widths, heights):
        tx = (W - tw) // 2
        draw.text((tx + 3, cur_y + 3), ln, font=font, fill=(0, 0, 0, 210))
        draw.text((tx, cur_y), ln, font=font, fill=(242, 240, 238, 255))
        cur_y += th + 28

    img.save(OUT_DIR / filename)

def draw_subtitle_card(filename: str, lines: list[str], y_center: int = 520):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    font = load_font(66, bold=True)
    cur_y = y_center
    for ln in lines:
        bbox = draw.textbbox((0, 0), ln, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        tx = (W - tw) // 2
        draw.text((tx + 3, cur_y + 3), ln, font=font, fill=(0, 0, 0, 180))
        draw.text((tx, cur_y), ln, font=font, fill=(245, 240, 232, 235))
        cur_y += th + 26
    img.save(OUT_DIR / filename)

def draw_green_hud(filename: str, header: str, body_lines: list[str], footer: str = ""):
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow)
    db = ImageDraw.Draw(base)

    green = (0, 255, 0, 255)
    green_soft = (0, 255, 0, 170)
    panel_fill = (2, 24, 6, 175)

    pad_x = 120
    x0, x1 = pad_x, W - pad_x
    y0, y1 = 620, 1340

    # Neon glow pass
    dg.rounded_rectangle([x0, y0, x1, y1], radius=18, outline=(0, 255, 0, 210), width=10)
    glow = glow.filter(ImageFilter.GaussianBlur(radius=16))
    base.alpha_composite(glow)

    # Sharp HUD panel
    db.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=panel_fill, outline=green, width=4)
    # Subtle scanlines inside panel
    for sy in range(y0 + 10, y1 - 10, 14):
        db.line([(x0 + 8, sy), (x1 - 8, sy)], fill=(0, 255, 0, 18), width=1)

    # Header bar
    db.line([(x0 + 36, y0 + 125), (x1 - 36, y0 + 125)], fill=green_soft, width=3)
    f_hdr = load_font(56, bold=True, mono=True)
    f_body = load_font(48, bold=True, mono=True)
    f_ftr = load_font(36, bold=False, mono=True)

    hb = db.textbbox((0, 0), header, font=f_hdr)
    db.text(((W - (hb[2] - hb[0])) // 2, y0 + 44), header, font=f_hdr, fill=green)

    cur_y = y0 + 180
    for ln in body_lines:
        bb = db.textbbox((0, 0), ln, font=f_body)
        db.text(((W - (bb[2] - bb[0])) // 2, cur_y), ln, font=f_body, fill=(215, 255, 215, 255))
        cur_y += (bb[3] - bb[1]) + 42

    if footer:
        fb = db.textbbox((0, 0), footer, font=f_ftr)
        db.text(((W - (fb[2] - fb[0])) // 2, y1 - 88), footer, font=f_ftr, fill=green_soft)

    base.save(OUT_DIR / filename)

def main():
    draw_location_tag("gfx-01-ruined-street.png", ["Ruined Street"])
    draw_subtitle_card("gfx-02-two-years-after.png", ["TWO YEARS AFTER", "THE ZOMBIE OUTBREAK"])
    draw_location_tag("gfx-03-abandoned-police.png", ["Abandoned", "Police Station"])
    draw_green_hud(
        "gfx-04-hud-detected.png",
        "[ SYSTEM ALERT ]",
        ["HOST DETECTED", "SYSTEM ACTIVATED"],
        "INITIALIZING CORE..."
    )
    draw_green_hud(
        "gfx-05-hud-healing.png",
        "[ HEALING ENGINE SYSTEM ]",
        ["STATUS: ACTIVATED", "TASK: HEAL THE INJURED", "REWARD: HEALING POINTS"],
        "EXCHANGE POINTS FOR REWARDS"
    )
    draw_green_hud(
        "gfx-06-hud-proceed.png",
        "[ MISSION DIRECTIVE ]",
        ["HOST, PLEASE PROCEED", "AS SOON AS POSSIBLE"],
        "HEALING POINTS: 0"
    )
    draw_green_hud(
        "gfx-07-hud-cliffhanger.png",
        "[ CLASS ASSIGNED ]",
        ["HEALING ANGEL", "HOST TYPE: ZOMBIE"],
        "AWAITING CONFIRMATION..."
    )
    print(f"GENERATED 7 TRANSPARENT 1440x2560 PNG OVERLAYS -> {OUT_DIR}")

if __name__ == "__main__":
    main()
