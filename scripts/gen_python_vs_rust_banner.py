import os
import subprocess
from PIL import Image

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
IMAGES_DIR = os.path.abspath("images")
os.makedirs(IMAGES_DIR, exist_ok=True)

spec = {
    "filename": "python-vs-rust-guide.jpg",
    "badge": "PROGRAMMING LANGUAGES · ARCHITECTURE & PERFORMANCE",
    "badge_color": "#f97316",
    "title": "Python vs Rust",
    "subtitle": "Dynamic Productivity vs Zero-Cost Memory Safety · GIL & Free-Threaded vs Borrow Checker · PyO3 Hybrid Stack",
    "glow_color": "rgba(249, 115, 22, 0.42)",
    "gradient": "radial-gradient(circle at 22% 25%, rgba(59, 130, 246, 0.30) 0%, transparent 55%), radial-gradient(circle at 80% 75%, rgba(249, 115, 22, 0.32) 0%, transparent 55%), linear-gradient(135deg, #070c18 0%, #0e1628 50%, #1c100a 100%)",
    "tags": ["PYTHON 3.14", "RUST 2024", "OWNERSHIP & GC", "GIL VS FEARLESS", "PYO3 & MATURIN", "LLVM AOT"],
    "icon_svg": """<svg width="340" height="260" viewBox="0 0 340 260" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="pyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#38bdf8"/>
          <stop offset="100%" stop-color="#eab308"/>
        </linearGradient>
        <linearGradient id="rsGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#fb923c"/>
          <stop offset="100%" stop-color="#dc2626"/>
        </linearGradient>
        <filter id="vsGlow" x="-25%" y="-25%" width="150%" height="150%">
          <feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="#f97316" flood-opacity="0.45"/>
        </filter>
      </defs>

      <!-- Main Frame -->
      <rect x="20" y="22" width="300" height="216" rx="18" fill="rgba(11, 16, 28, 0.9)" stroke="rgba(255,255,255,0.14)" stroke-width="1.5"/>

      <!-- Left Card: Python -->
      <rect x="36" y="42" width="114" height="142" rx="12" fill="rgba(56, 189, 248, 0.08)" stroke="url(#pyGrad)" stroke-width="2"/>
      <!-- Python Dual-Block Glyph -->
      <rect x="66" y="60" width="44" height="24" rx="8" fill="#38bdf8"/>
      <circle cx="77" cy="70" r="3" fill="#0f172a"/>
      <rect x="76" y="88" width="44" height="24" rx="8" fill="#eab308"/>
      <circle cx="109" cy="100" r="3" fill="#0f172a"/>
      <text x="93" y="138" font-family="'Consolas', monospace" font-size="13" fill="#f8fafc" text-anchor="middle" font-weight="bold">PYTHON</text>
      <text x="93" y="155" font-family="'Consolas', monospace" font-size="8.5" fill="#93c5fd" text-anchor="middle">DYNAMIC · GC · AI</text>
      <text x="93" y="170" font-family="'Consolas', monospace" font-size="8" fill="#fde047" text-anchor="middle">RAPID VELOCITY</text>

      <!-- Center VS Badge -->
      <circle cx="170" cy="113" r="22" fill="#0f172a" stroke="rgba(255,255,255,0.28)" stroke-width="2" filter="url(#vsGlow)"/>
      <text x="170" y="118" font-family="'Consolas', monospace" font-size="13" fill="#ffffff" text-anchor="middle" font-weight="bold">VS</text>

      <!-- Right Card: Rust -->
      <rect x="190" y="42" width="114" height="142" rx="12" fill="rgba(249, 115, 22, 0.09)" stroke="url(#rsGrad)" stroke-width="2"/>
      <!-- Rust Gear Glyph -->
      <g transform="translate(247, 86)">
        <circle cx="0" cy="0" r="22" stroke="#fb923c" stroke-width="4" stroke-dasharray="6 4" fill="none"/>
        <circle cx="0" cy="0" r="13" fill="#0f172a" stroke="#f97316" stroke-width="2.5"/>
        <text x="0" y="5" font-family="'Consolas', monospace" font-size="14" fill="#fb923c" text-anchor="middle" font-weight="bold">R</text>
      </g>
      <text x="247" y="138" font-family="'Consolas', monospace" font-size="13" fill="#f8fafc" text-anchor="middle" font-weight="bold">RUST</text>
      <text x="247" y="155" font-family="'Consolas', monospace" font-size="8.5" fill="#fdba74" text-anchor="middle">LLVM · ZERO-COST</text>
      <text x="247" y="170" font-family="'Consolas', monospace" font-size="8" fill="#fca5a5" text-anchor="middle">MEMORY SAFETY</text>

      <!-- Bottom Bridge Bar: PyO3 + Maturin -->
      <rect x="36" y="198" width="268" height="26" rx="8" fill="rgba(255,255,255,0.05)" stroke="rgba(255,255,255,0.16)" stroke-width="1"/>
      <text x="170" y="215" font-family="'Consolas', monospace" font-size="9.5" fill="#e2e8f0" text-anchor="middle" font-weight="bold">PYO3 + MATURIN : UV · RUFF · POLARS · PYDANTIC V2</text>
    </svg>"""
}

def render():
    tags_html = " ".join([f'<span class="tag">{t}</span>' for t in spec["tags"]])
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1376px;
    height: 768px;
    background: {spec['gradient']};
    color: #f8fafc;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    overflow: hidden;
  }}
  .grid {{
    position: absolute;
    inset: 0;
    background-image: 
      linear-gradient(rgba(255, 255, 255, 0.035) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px);
    background-size: 48px 48px;
    mask-image: radial-gradient(circle at 50% 50%, black 50%, transparent 85%);
  }}
  .container {{
    position: relative;
    width: 1216px;
    height: 608px;
    background: rgba(15, 23, 42, 0.78);
    backdrop-filter: blur(24px);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 28px;
    padding: 60px 65px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 25px 60px -15px rgba(0, 0, 0, 0.7), 0 0 50px {spec['glow_color']};
  }}
  .content {{
    max-width: 720px;
    z-index: 2;
  }}
  .badge {{
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 8px 18px;
    border-radius: 9999px;
    background: rgba(249, 115, 22, 0.14);
    border: 1px solid {spec['badge_color']};
    color: #fdba74;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 24px;
    font-family: 'Consolas', monospace;
  }}
  .badge-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: {spec['badge_color']};
    box-shadow: 0 0 10px {spec['badge_color']};
  }}
  h1 {{
    font-size: 52px;
    font-weight: 800;
    line-height: 1.18;
    margin-bottom: 18px;
    background: linear-gradient(135deg, #38bdf8 0%, #ffffff 50%, #fb923c 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
  }}
  .subtitle {{
    font-size: 18px;
    line-height: 1.5;
    color: #94a3b8;
    margin-bottom: 32px;
    font-weight: 400;
  }}
  .tags {{
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .tag {{
    padding: 6px 14px;
    border-radius: 8px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #cbd5e1;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1.5px;
    font-family: 'Consolas', monospace;
  }}
  .visual {{
    display: flex;
    align-items: center;
    justify-content: center;
    width: 360px;
    height: 280px;
    position: relative;
    filter: drop-shadow(0 0 30px rgba(249, 115, 22, 0.32));
  }}
</style>
</head>
<body>
  <div class="grid"></div>
  <div class="container">
    <div class="content">
      <div class="badge"><span class="badge-dot"></span>{spec['badge']}</div>
      <h1>{spec['title']}</h1>
      <p class="subtitle">{spec['subtitle']}</p>
      <div class="tags">
        {tags_html}
      </div>
    </div>
    <div class="visual">
      {spec['icon_svg']}
    </div>
  </div>
</body>
</html>"""

    temp_html = os.path.abspath("temp_py_rust_banner.html")
    temp_png = os.path.abspath("temp_py_rust_banner.png")
    dest_path = os.path.join(IMAGES_DIR, spec["filename"])

    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    cmd = [
        EDGE_PATH,
        "--headless",
        f"--screenshot={temp_png}",
        "--window-size=1376,768",
        "--hide-scrollbars",
        f"file:///{temp_html}"
    ]
    subprocess.run(cmd, check=True)

    im = Image.open(temp_png).convert("RGB")
    im.save(dest_path, "JPEG", quality=95)

    if os.path.exists(temp_html):
        os.remove(temp_html)
    if os.path.exists(temp_png):
        os.remove(temp_png)

    print(f"Generated: {spec['filename']} ({os.path.getsize(dest_path)} bytes)")

if __name__ == "__main__":
    render()
