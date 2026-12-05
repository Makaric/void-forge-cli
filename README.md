# Void Forge CLI

Image to ASCII art converter. Forges pixels into terminal dust.

## Quick start

You need Python 3 and Pillow. From a checkout of this repository:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 forge.py --help
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`
and use `python` in the activated environment.

## Examples

Replace `image.png` with the path to an image you want to convert.

```bash
# Monochrome ASCII in the terminal
python3 forge.py image.png --width 80

# True Color in a terminal that supports it
python3 forge.py image.png --width 80 --color

# Color HTML; open the output file in a browser
python3 forge.py image.png --width 80 --color --out output.html
```

Use `--invert` to reverse the palette or `--chars` to supply your own
characters from darkest to lightest.
