"""Void Forge — Image to ASCII art converter."""

import argparse
from PIL import Image


ASCII_GRADIENT = "@%#*+=-:. "


def image_to_ascii(path, width=80, invert=False):
    """Convert an image file to ASCII art string."""
    # TODO: implement conversion
    pass


def main():
    parser = argparse.ArgumentParser(description="Forge images into ASCII art.")
    parser.add_argument("image", help="Path to input image")
    parser.add_argument("-w", "--width", type=int, default=80, help="Output width in characters")
    parser.add_argument("--invert", action="store_true", help="Invert brightness mapping")
    args = parser.parse_args()

    result = image_to_ascii(args.image, width=args.width, invert=args.invert)
    if result:
        print(result)


if __name__ == "__main__":
    main()
