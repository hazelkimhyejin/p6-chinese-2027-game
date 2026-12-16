"""Writes dist/index.html: the whole game as one file (works offline, or on GitHub Pages)."""
from pathlib import Path
from game_data import game_html

out = Path(__file__).parent / "dist" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(game_html(), encoding="utf-8")
print("wrote", out, out.stat().st_size // 1024, "KB")
