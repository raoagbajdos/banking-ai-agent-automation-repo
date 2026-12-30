"""Original code-native geometric placeholder marks; no external logos or font downloads."""

from pathlib import Path

from PIL import Image, ImageDraw

from banking_agents.branding import DEFAULT
from banking_agents.common import write_json

ROOT = Path(__file__).resolve().parents[1]
for filename, text, colour in [
    ("neutral-mark.png", "BAK", "#153C57"),
    ("your-logo.png", "YOUR LOGO", "#187584"),
]:
    im = Image.new("RGB", (240, 96), "white")
    draw = ImageDraw.Draw(im)
    for x, y in [(8, 16), (32, 16), (8, 40), (32, 40)]:
        draw.rounded_rectangle((x, y, x + 18, y + 18), 3, fill=colour)
    draw.text((65, 36), text, fill=colour, stroke_width=0)
    im.save(ROOT / "branding/assets" / filename, optimize=True)
write_json(ROOT / "branding/default.json", {**DEFAULT, "logo": "assets/neutral-mark.png"})
write_json(
    ROOT / "branding/brand.example.json",
    {
        **DEFAULT,
        "display_name": "Your organisation",
        "short_name": "Your organisation",
        "logo": "assets/your-logo.png",
    },
)
write_json(
    ROOT / "branding/fictional.json",
    {
        **DEFAULT,
        "display_name": "Harbour Example Treasury (fictional)",
        "short_name": "Harbour Example",
        "logo": "assets/your-logo.png",
        "colours": {
            "primary": "#542963",
            "accent": "#B35A24",
            "text": "#30283A",
            "background": "#FAF6FC",
        },
        "footer": "Fictional training organisation · reviewer required",
        "website": "example.invalid",
        "contact": "Synthetic training desk",
    },
)
