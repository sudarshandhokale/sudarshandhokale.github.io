"""Rebuild the offline portfolio with Python 3; no dependencies or network."""

from base64 import b64encode
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "Sudarshan_Dhokale_Portfolio_Case_Explorer.html"


def data_url(file, mime):
    payload = b64encode((ROOT / file).read_bytes()).decode("ascii")
    return f"data:{mime};base64,{payload}"


def build():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    js = (ROOT / "app.js").read_text(encoding="utf-8")
    if "</style" in css.lower() or "</script" in js.lower():
        raise ValueError("Unsafe closing tag in inline CSS or JavaScript")

    def replace_one(old, new):
        nonlocal html
        if html.count(old) != 1:
            raise ValueError(f"Expected one occurrence of {old!r} in index.html")
        html = html.replace(old, new)

    replace_one('href="assets/favicon.svg"',
                'href="' + data_url("assets/favicon.svg", "image/svg+xml") + '"')
    replace_one('<link rel="stylesheet" href="styles.css">', f"<style>\n{css}\n</style>")
    replace_one('<script src="app.js" defer></script>', '')

    # Keep the hero fully visible without JS. Only the interactive dialog
    # needs a second copy, so reuse the hero's data URL at runtime.
    portrait = re.compile(r'src="assets/sudarshan-dhokale\.(?:webp|png)"')
    hero, dialog = html.split('<dialog id="intro-dialog"', 1)
    if len(portrait.findall(hero)) != 1 or len(portrait.findall(dialog)) != 1:
        raise ValueError("Expected one portrait in the hero and one in the dialog")
    ext = "webp" if (ROOT / "assets/sudarshan-dhokale.webp").is_file() else "png"
    url = data_url(f"assets/sudarshan-dhokale.{ext}", f"image/{ext}")
    hero = portrait.sub(f'data-portrait src="{url}"', hero)
    dialog = portrait.sub('data-portrait-copy', dialog)
    html = hero + '<dialog id="intro-dialog"' + dialog
    copy = "document.querySelector('[data-portrait-copy]').src = document.querySelector('[data-portrait]').src;"
    # Inline scripts don't honor defer; run after the markup instead.
    replace_one("</body>", f"<script>\n{copy}\n</script>\n<script>\n{js}\n</script>\n</body>")
    return html


if __name__ == "__main__":
    OUTPUT.write_text(build(), encoding="utf-8")
    print(f"Built {OUTPUT.name} ({OUTPUT.stat().st_size:,} bytes)")
