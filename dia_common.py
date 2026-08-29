import base64
import re
from pathlib import Path

IMAGE_RE = re.compile(r'xlink:href="([^"]+)"')


def embed_images(svg: str | Path) -> None:
    svg_path = Path(svg)
    text = svg_path.read_text()

    def replace(match: re.Match) -> str:
        href = match.group(1)
        if not href.startswith('/'):
            return match.group(0)
        icon = Path(href)
        if not icon.is_file():
            return match.group(0)
        data = base64.b64encode(icon.read_bytes()).decode()
        return f'xlink:href="data:image/png;base64,{data}"'

    text = IMAGE_RE.sub(replace, text)
    svg_path.write_text(text)
