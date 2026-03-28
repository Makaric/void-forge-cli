import argparse
import sys
from PIL import Image

# Палитра от самых темных до самых светлых символов
ASCII_CHARS = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", ".", " "]

def resize_image(image, new_width=100):
    width, height = image.size
    # Коэффициент 1.65 компенсирует высоту шрифта в терминале
    ratio = height / width / 1.65
    new_height = int(new_width * ratio)
    return image.resize((new_width, new_height))

def grayify(image):
    return image.convert("L")

def pixels_to_ascii(image, invert=False, color=False, custom_chars=None, is_html=False):
    width = image.width
    if color:
        rgb = image.convert("RGB")
        raw = rgb.tobytes()
        pixels = [(raw[i], raw[i+1], raw[i+2]) for i in range(0, len(raw), 3)]
    else:
        pixels = list(image.convert("L").tobytes())

    base_chars = list(custom_chars) if custom_chars else ASCII_CHARS
    chars = base_chars[::-1] if invert else base_chars

    ascii_lines = []
    for i in range(0, len(pixels), width):
        row = pixels[i:i+width]
        line = ""
        for pixel in row:
            if color:
                r, g, b = pixel
                lum = int(0.299 * r + 0.587 * g + 0.114 * b)
                char = chars[lum * (len(chars)-1) // 255]
                if is_html:
                    char = char.replace('<', '&lt;').replace('>', '&gt;')
                    line += f'<span style="color: rgb({r},{g},{b})">{char}</span>'
                else:
                    line += f"\033[38;2;{r};{g};{b}m{char}\033[0m"
            else:
                char = chars[pixel * (len(chars)-1) // 255]
                if is_html:
                    char = char.replace('<', '&lt;').replace('>', '&gt;')
                line += char
        ascii_lines.append(line)
    return "\n".join(ascii_lines)

def forge_art(image_path, width, invert, color, out_path, custom_chars):
    is_html = out_path and out_path.lower().endswith(".html")
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"[!] Глитч: Не удалось открыть {image_path}\n{e}")
        sys.exit(1)

    image = resize_image(image, width)

    ascii_img = pixels_to_ascii(image, invert, color, custom_chars, is_html)

    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            if is_html:
                f.write(f"<html><body style='background:#0a0a0a;color:#00ff41;font-family:monospace;white-space:pre;line-height:1;font-size:8px;'>\n{ascii_img}\n</body></html>")
            else:
                f.write(ascii_img)
        print(f"[*] Артефакт выкован и сохранен в: {out_path}")
    else:
        print(ascii_img)

def main():
    parser = argparse.ArgumentParser(description="Void Forge — Перековка картинок в терминальную пыль.")
    parser.add_argument("image", help="Путь к исходной картинке")
    parser.add_argument("--width", type=int, default=100, help="Ширина ASCII-арта (по умолчанию: 100)")
    parser.add_argument("--invert", action="store_true", help="Инвертировать цвета (для светлых терминалов)")
    parser.add_argument("--color", action="store_true", help="Включить поддержку True Color в терминале")
    parser.add_argument("--chars", type=str, help="Кастомный набор символов от темного к светлому (например: '@#*:. ')")
    parser.add_argument("--out", type=str, help="Путь для сохранения результата (.txt или .html)")

    args = parser.parse_args()
    forge_art(args.image, args.width, args.invert, args.color, args.out, args.chars)

if __name__ == "__main__":
    main()
