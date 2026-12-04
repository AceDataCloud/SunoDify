"""Draw an original identification graphic, not an official Suno logo.

This optional artwork script uses Pillow and the standard macOS Arial fonts.
The generated PNG is committed so plugin installation does not require either.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

scale = 4
image = Image.new("RGBA", (400 * scale, 400 * scale), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)
draw.rounded_rectangle(
    (8 * scale, 8 * scale, 392 * scale, 392 * scale), radius=76 * scale, fill="#292039"
)
draw.ellipse((154 * scale, 57 * scale, 246 * scale, 149 * scale), fill="#f1bd62")
draw.ellipse((178 * scale, 108 * scale, 194 * scale, 120 * scale), fill="#292039")
draw.ellipse((205 * scale, 101 * scale, 221 * scale, 113 * scale), fill="#292039")
draw.rectangle((190 * scale, 80 * scale, 194 * scale, 114 * scale), fill="#292039")
draw.rectangle((217 * scale, 73 * scale, 221 * scale, 107 * scale), fill="#292039")
draw.polygon(
    [
        (190 * scale, 80 * scale),
        (221 * scale, 73 * scale),
        (221 * scale, 82 * scale),
        (190 * scale, 89 * scale),
    ],
    fill="#292039",
)
font_dir = Path("/System/Library/Fonts/Supplemental")
title = ImageFont.truetype(str(font_dir / "Arial Bold.ttf"), 95 * scale)
caption = ImageFont.truetype(str(font_dir / "Arial.ttf"), 17 * scale)
draw.text((200 * scale, 222 * scale), "Suno", fill="#ffffff", font=title, anchor="mm")
draw.text(
    (200 * scale, 315 * scale), "ACE DATA CLOUD TOOL", fill="#decbb4", font=caption, anchor="mm"
)
image.resize((400, 400), Image.Resampling.LANCZOS).save(
    Path(__file__).resolve().parents[1] / "_assets/icon.png"
)
