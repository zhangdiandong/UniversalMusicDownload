from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter


SIZE = 1024
HERE = Path(__file__).resolve().parent


def gradient(start, end, diagonal=0.5):
    image = Image.new('RGB', (SIZE, SIZE))
    pixels = image.load()
    for y in range(SIZE):
        fy = y / (SIZE - 1)
        for x in range(SIZE):
            t = diagonal * (x / (SIZE - 1)) + (1 - diagonal) * fy
            pixels[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(start, end))
    return image.convert('RGBA')


def add_gradient_mark(canvas, mask, colors):
    shadow_mask = ImageChops.offset(mask, 0, 15).filter(ImageFilter.GaussianBlur(24))
    shadow = Image.new('RGBA', (SIZE, SIZE), (3, 8, 24, 150))
    shadow.putalpha(shadow_mask.point(lambda value: value * 0.72))
    canvas.alpha_composite(shadow)

    mark = gradient(*colors)
    mark.putalpha(mask)
    canvas.alpha_composite(mark)


def tilted_ellipse(mask, center, dimensions, angle):
    head = Image.new('L', dimensions)
    ImageDraw.Draw(head).ellipse((2, 2, dimensions[0] - 2, dimensions[1] - 2), fill=255)
    head = head.rotate(angle, resample=Image.Resampling.BICUBIC)
    mask.paste(head, (center[0] - dimensions[0] // 2, center[1] - dimensions[1] // 2), head)


def make_icon():
    canvas = gradient((12, 21, 48), (73, 43, 157), diagonal=0.62)

    glow = Image.new('RGBA', (SIZE, SIZE))
    glow_draw = ImageDraw.Draw(glow)
    glow_draw.ellipse((535, -110, 1170, 525), fill=(120, 94, 255, 115))
    glow_draw.ellipse((-180, 500, 530, 1210), fill=(19, 203, 224, 90))
    canvas.alpha_composite(glow.filter(ImageFilter.GaussianBlur(110)))

    rounded_mask = Image.new('L', (SIZE, SIZE))
    ImageDraw.Draw(rounded_mask).rounded_rectangle(
        (14, 14, SIZE - 14, SIZE - 14), radius=220, fill=255,
    )
    canvas.putalpha(rounded_mask)

    detail = Image.new('RGBA', (SIZE, SIZE))
    detail_draw = ImageDraw.Draw(detail)
    detail_draw.ellipse((105, 105, 919, 919), outline=(222, 237, 255, 25), width=9)
    detail_draw.ellipse((156, 156, 868, 868), outline=(222, 237, 255, 14), width=5)
    detail_draw.rounded_rectangle(
        (20, 20, SIZE - 20, SIZE - 20), radius=218,
        outline=(233, 244, 255, 65), width=10,
    )
    canvas.alpha_composite(detail)

    note_mask = Image.new('L', (SIZE, SIZE))
    note = ImageDraw.Draw(note_mask)
    note.rounded_rectangle((300, 275, 366, 685), radius=32, fill=255)
    note.rounded_rectangle((582, 195, 648, 575), radius=32, fill=255)
    note.polygon([(332, 258), (615, 178), (615, 254), (332, 334)], fill=255)
    note.polygon([(332, 351), (615, 271), (615, 347), (332, 427)], fill=255)
    tilted_ellipse(note_mask, (264, 700), (238, 166), -14)
    tilted_ellipse(note_mask, (546, 580), (238, 166), -14)
    add_gradient_mark(canvas, note_mask, ((235, 252, 255), (94, 165, 255), 0.75))

    download_mask = Image.new('L', (SIZE, SIZE))
    download = ImageDraw.Draw(download_mask)
    download.rounded_rectangle((780, 358, 850, 635), radius=34, fill=255)
    download.polygon(
        [(680, 579), (815, 718), (950, 579), (870, 579), (870, 380),
         (760, 380), (760, 579)],
        fill=255,
    )
    download.rounded_rectangle((706, 774, 924, 824), radius=25, fill=255)
    add_gradient_mark(canvas, download_mask, ((190, 255, 218), (53, 223, 199), 0.35))

    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    ico = canvas.convert('RGBA')
    ico.save(HERE / 'app.ico', format='ICO', sizes=sizes)
    ico.save(HERE / 'static' / 'favicon.ico', format='ICO', sizes=sizes)


if __name__ == '__main__':
    make_icon()
