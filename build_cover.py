from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ASSET = ROOT / "artwork.png"
OUT = ROOT / "cover.png"
W, H, S = 768, 1024, 2
PAPER = "#F5F2E9"
INK = "#111111"
RED = "#C72F31"
GREY = "#494949"

FONT = {
    "condensed": "/System/Library/Fonts/Supplemental/Arial Narrow Bold.ttf",
    "sans": "/System/Library/Fonts/Supplemental/Arial.ttf",
    "sans_bold": "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "serif": "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "serif_italic": "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
    "serif_bold": "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
}

def f(name, size):
    return ImageFont.truetype(FONT[name], round(size * S))

def p(box):
    return tuple(round(v * S) for v in box)

def center(draw, y, text, ft, fill):
    box = draw.textbbox((0, 0), text, font=ft)
    width = box[2] - box[0]
    draw.text(((W*S-width)//2, round(y*S)), text, font=ft, fill=fill)

def tracked(draw, y, text, ft, fill, spacing=1.4):
    widths = [draw.textlength(c, font=ft) for c in text]
    total = sum(widths) + (len(text)-1) * spacing * S
    x = (W*S-total)/2
    for c, width in zip(text, widths):
        draw.text((round(x), round(y*S)), c, font=ft, fill=fill)
        x += width + spacing*S

def fit_font(draw, text, name, size, max_width):
    current = size
    while current > 36:
        ft = f(name, current)
        if draw.textlength(text, font=ft) <= max_width*S:
            return ft
        current -= 1
    return f(name, current)

def render():
    page = Image.new("RGBA", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(page)

    # Small red editorial slug, large condensed display line, compact deck.
    d.rectangle(p((322, 24, 446, 66)), fill=RED)
    center(d, 25, "WORLD", f("serif_bold", 15), "#FFFFFF")
    tracked(d, 48, "BRIEFING", f("sans_bold", 7), "#FFFFFF", 1.0)
    title = "THE WORLD TODAY"
    title_font = fit_font(d, title, "condensed", 84, 716)
    center(d, 75, title, title_font, INK)
    tracked(d, 157, "FRIDAY  /  04 DECEMBER 2026  /  GLOBAL EDITION", f("sans_bold", 10), INK, 1.0)
    center(d, 179, "Kyiv under fire · Gaza’s tents flood · Nvidia’s chip scandal reaches Washington", f("serif_italic", 11), GREY)
    center(d, 197, "Ottawa walks back its climate target · a new space race emerges · the UN seeks a leader", f("serif_italic", 11), GREY)
    center(d, 215, "Lagarde offered the Davos helm · Caracas welcomes González home", f("serif_italic", 11), GREY)
    d.line([(48*S, 247*S), (720*S, 247*S)], fill=INK, width=2*S)
    d.rectangle(p((48, 246, 88, 249)), fill=RED)

    # Keep the generated ink collage intact and transparent at its edges.
    art = Image.open(ASSET).convert("RGBA")
    art_w = 732*S
    art_h = round(art.height * art_w / art.width)
    art = art.resize((art_w, art_h), Image.Resampling.LANCZOS)
    page.alpha_composite(art, ((W*S-art_w)//2, 260*S))
    d = ImageDraw.Draw(page)

    d.line([(48*S, 963*S), (720*S, 963*S)], fill=INK, width=2*S)
    d.rectangle(p((48, 962, 88, 965)), fill=RED)
    tracked(d, 976, "KYIV   •   GAZA   •   WASHINGTON   •   OTTAWA   •   CARACAS   •   ORBIT", f("sans_bold", 9), INK, 0.7)

    page.convert("RGB").resize((W, H), Image.Resampling.LANCZOS).save(OUT, "PNG", optimize=True)
    print(OUT)

if __name__ == "__main__":
    render()
