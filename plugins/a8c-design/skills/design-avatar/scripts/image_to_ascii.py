"""Convert a local image into a terminal-sized ASCII portrait."""

import argparse
from pathlib import Path


def render(image_path, width, invert=False):
    from PIL import Image, ImageOps

    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert('RGBA')
        background = Image.new('RGBA', image.size, 'white')
        image = Image.alpha_composite(background, image).convert('L')
        height = max(1, round(width * image.height / image.width * 0.5))
        if height > 80:
            width = max(1, round(width * 80 / height))
            height = 80
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        ramp = '@%#*+=-:. '
        if invert:
            ramp = ramp[::-1]
        pixels = image.tobytes()
        rows = []
        for start in range(0, len(pixels), width):
            row = ''.join(ramp[value * (len(ramp) - 1) // 255] for value in pixels[start:start + width])
            rows.append(row.rstrip())
        art = '\n'.join(rows)
        if not art.strip():
            raise ValueError('The image has no visible detail at this size. Try --invert or another image.')
        return art


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path, help='Local image file')
    parser.add_argument('--width', type=int, default=60, help='Width in characters, from 8 to 160')
    parser.add_argument('--invert', action='store_true', help='Reverse the character brightness ramp')
    args = parser.parse_args()
    if not 8 <= args.width <= 160:
        parser.error('--width must be between 8 and 160')
    try:
        from PIL import Image
    except ImportError:
        parser.exit(1, 'Image conversion needs Pillow. Install scripts/requirements.txt in your Python environment.\n')
    try:
        art = render(args.image, args.width, args.invert)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(1, f'Could not convert the image: {error}\n')
    print(art)


if __name__ == '__main__':
    main()
