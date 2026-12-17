"""
Draws og-chilicompass.png (1200x630), the share image for labuyo.app/chilicompass/, in the
style of og.png. The icon comes from the ChiliCompass repo's own icon drawing, so they match.
Run from the repo root: python3 tools/make_og_chilicompass.py
"""
import importlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser('~')
sys.path.insert(0, HOME + '/Documents/Github/chilicompass/scripts')
icons = importlib.import_module('make-icons')

FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
INK, RED, MUTED = (24, 24, 27), (208, 38, 45), (82, 82, 91)


def font(size, bold):
    return ImageFont.truetype(FONT, size, index=1 if bold else 0)


def main():
    image = Image.new('RGB', (1200, 630), 'white')
    draw = ImageDraw.Draw(image)
    draw.ellipse((800, 115, 1200, 515), fill=(251, 234, 235))
    icon = icons.draw_icon(icons.LARGE).resize((260, 260), Image.LANCZOS)
    image.paste(icon, (870, 185), icon)

    badge = 'ChiliCompass by Labuyo'
    small = font(22, True)
    width = draw.textlength(badge, font=small)
    draw.rounded_rectangle((80, 180, 80 + width + 40, 222), radius=21, fill=(251, 234, 235))
    draw.text((100, 189), badge, font=small, fill=(169, 29, 35))

    big = font(60, True)
    draw.text((80, 250), 'Your Sales Navigator', font=big, fill=INK)
    draw.text((80, 320), 'search, ', font=big, fill=INK)
    x = 80 + draw.textlength('search, ', font=big)
    draw.text((x, 320), 'in a spreadsheet', font=big, fill=RED)
    x += draw.textlength('in a spreadsheet', font=big)
    draw.text((x, 320), '.', font=big, fill=INK)
    draw.text((80, 420), 'Export to CSV, Excel or JSON. Free, up to 2,500 rows a day.',
              font=font(26, False), fill=MUTED)
    image.save('og-chilicompass.png', optimize=True)
    print('wrote og-chilicompass.png')


if __name__ == '__main__':
    main()
