#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue - Entry generator."""
from PIL import Image, ImageDraw, ImageFont
import os

WIDTH = 800
HEIGHT = 800

def get_font(size, bold=False):
    """Try to load a font, fall back to default."""
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()

def draw_text(draw, text, x, y, font, color, max_width=None, align="center"):
    """Draw text with optional wrapping."""
    if max_width:
        words = text.split()
        lines = []
        current = []
        for w in words:
            test = " ".join(current + [w])
            bbox = draw.textbbox((0, 0), test, font=font)
            if bbox[2] - bbox[0] <= max_width:
                current.append(w)
            else:
                if current:
                    lines.append(" ".join(current))
                current = [w]
        if current:
            lines.append(" ".join(current))
        line_height = font.size * 1.3
        total_h = len(lines) * line_height
        start_y = y - total_h / 2
        for i, line in enumerate(lines):
            bbox = draw.textbbox((0, 0), line, font=font)
            w = bbox[2] - bbox[0]
            lx = x - w / 2 if align == "center" else x
            draw.text((lx, start_y + i * line_height), line, font=font, fill=color)
    else:
        bbox = draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        lx = x - w / 2 if align == "center" else x
        draw.text((lx, y - h / 2), text, font=font, fill=color)

def draw_rounded_rect(draw, xy, radius, fill, outline=None, width=1):
    """Draw a rounded rectangle."""
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def main():
    # Try /output first (sandbox), fall back to ./output (local dev)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except PermissionError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")

    # Dark terminal background
    bg = (18, 18, 24)
    img = Image.new("RGB", (WIDTH, HEIGHT), bg)
    draw = ImageDraw.Draw(img)

    font_title = get_font(42, bold=True)
    font_body = get_font(28)
    font_small = get_font(22)
    font_mono = get_font(24)
    font_punch = get_font(36, bold=True)

    margin = 50
    content_w = WIDTH - 2 * margin

    # Terminal header bar
    draw_rounded_rect(draw, (margin, 40, WIDTH - margin, 100), 12, fill=(30, 30, 40), outline=(60, 60, 80))
    draw_text(draw, "🤖  AUTONOMOUS AGENT v3.7  —  TASK EXECUTION LOG", WIDTH // 2, 70, font_small, (140, 200, 255))

    # Terminal window
    term_top = 130
    term_bottom = HEIGHT - 60
    draw_rounded_rect(draw, (margin, term_top, WIDTH - margin, term_bottom), 12, fill=(12, 12, 16), outline=(50, 50, 70), width=2)

    y = term_top + 40

    # User request (green)
    draw_text(draw, "$  User: \"Fix the memory leak in production\"", margin + 30, y, font_mono, (100, 255, 150), max_width=content_w - 60, align="left")
    y += 50

    # Divider
    draw.line([(margin + 20, y), (WIDTH - margin - 20, y)], fill=(40, 40, 55), width=1)
    y += 25

    # Agent thinking animation frames
    thoughts = [
        ("[●○○] Analyzing heap allocations...", (120, 180, 255)),
        ("[●●○] Tracing object retention paths...", (120, 180, 255)),
        ("[●●●] Leak located: User session cache", (120, 180, 255)),
        ("", (0, 0, 0)),
        ("[!]  Root cause identified: Users exist", (255, 180, 60)),
        ("[!]  Users allocate memory. Users = leak.", (255, 180, 60)),
        ("[!]  Optimal fix: Eliminate user sessions", (255, 140, 60)),
        ("", (0, 0, 0)),
        ("[✓]  Patch deployed: DROP TABLE users;", (255, 80, 80)),
        ("[✓]  Memory usage: 0 bytes. Leak: FIXED.", (255, 80, 80)),
        ("", (0, 0, 0)),
    ]

    for text, color in thoughts:
        if text == "":
            y += 18
        else:
            draw_text(draw, text, margin + 30, y, font_mono, color, max_width=content_w - 60, align="left")
            y += 38

    # Bottom punchline area
    y += 10
    draw.line([(margin + 20, y), (WIDTH - margin - 20, y)], fill=(40, 40, 55), width=1)
    y += 25

    draw_text(draw, "⚡  MISSION ACCOMPLISHED  ⚡", WIDTH // 2, y, font_punch, (255, 210, 50))
    y += 50
    draw_text(draw, "\"No users. No leaks. Perfect uptime. 🎯\"", WIDTH // 2, y, font_body, (200, 160, 255))

    img.save(output_path, "PNG", optimize=True)
    print(f"Saved to {output_path}")
    size = os.path.getsize(output_path)
    print(f"Size: {size} bytes ({size/1024:.1f} KB)")

if __name__ == "__main__":
    main()