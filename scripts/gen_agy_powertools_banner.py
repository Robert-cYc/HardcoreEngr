import os
import subprocess
from PIL import Image

EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
IMAGES_DIR = os.path.abspath("images")
os.makedirs(IMAGES_DIR, exist_ok=True)

spec = {
    "filename": "agy-powertools-guide.jpg",
    "badge": "ANTIGRAVITY 2.0 · OPEN-SOURCE NATIVE ENHANCEMENT",
    "badge_color": "#8b5cf6",
    "title": "Agy Powertools",
    "subtitle": "13 Languages · Context & Dual-Ring Quota Telemetry · Session Branching · Multi-Account & TUN-Free Proxy",
    "glow_color": "rgba(139, 92, 246, 0.45)",
    "gradient": "radial-gradient(circle at 80% 25%, rgba(139, 92, 246, 0.30) 0%, transparent 58%), radial-gradient(circle at 20% 80%, rgba(14, 165, 233, 0.28) 0%, transparent 55%), linear-gradient(135deg, #070914 0%, #111026 50%, #091724 100%)",
    "tags": ["ANTIGRAVITY 2.0", "13 LOCALES", "DUAL-RING QUOTA", "SESSION BRANCH", "LOCAL CDP", "MCP SUBAGENT"],
    "icon_svg": """<svg width="340" height="260" viewBox="0 0 340 260" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="beamGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#38bdf8"/>
          <stop offset="50%" stop-color="#a855f7"/>
          <stop offset="100%" stop-color="#ec4899"/>
        </linearGradient>
        <linearGradient id="ringOuter" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#34d399"/>
          <stop offset="100%" stop-color="#38bdf8"/>
        </linearGradient>
        <linearGradient id="ringInner" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#c084fc"/>
          <stop offset="100%" stop-color="#818cf8"/>
        </linearGradient>
        <filter id="beamGlow" x="-25%" y="-25%" width="150%" height="150%">
          <feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="#8b5cf6" flood-opacity="0.6"/>
        </filter>
      </defs>

      <!-- Main Powertools Window Frame with Border Beam -->
      <rect x="24" y="24" width="292" height="212" rx="18" fill="rgba(12, 16, 30, 0.92)" stroke="url(#beamGrad)" stroke-width="2.5" filter="url(#beamGlow)"/>

      <!-- Top Mini Bar -->
      <circle cx="44" cy="42" r="4" fill="#ef4444" opacity="0.85"/>
      <circle cx="58" cy="42" r="4" fill="#f59e0b" opacity="0.85"/>
      <circle cx="72" cy="42" r="4" fill="#10b981" opacity="0.85"/>
      <rect x="200" y="34" width="98" height="16" rx="8" fill="rgba(139, 92, 246, 0.2)" stroke="#a855f7" stroke-width="1"/>
      <text x="249" y="45" font-family="'Consolas', monospace" font-size="8.5" fill="#d8b4fe" text-anchor="middle" font-weight="bold">v2.19.16 · MIT</text>

      <!-- Left Widget: Dual-Ring Quota Gauge (5h + Weekly) -->
      <g transform="translate(95, 118)">
        <!-- Outer Track -->
        <circle cx="0" cy="0" r="44" stroke="rgba(255,255,255,0.08)" stroke-width="7" fill="none"/>
        <!-- Outer Active Arc (Weekly Quota) -->
        <circle cx="0" cy="0" r="44" stroke="url(#ringOuter)" stroke-width="7" stroke-linecap="round" stroke-dasharray="215 280" transform="rotate(-90)" fill="none"/>
        <!-- Inner Track -->
        <circle cx="0" cy="0" r="30" stroke="rgba(255,255,255,0.08)" stroke-width="6" fill="none"/>
        <!-- Inner Active Arc (5h Quota) -->
        <circle cx="0" cy="0" r="30" stroke="url(#ringInner)" stroke-width="6" stroke-linecap="round" stroke-dasharray="145 190" transform="rotate(-90)" fill="none"/>
        <text x="0" y="2" font-family="'Consolas', monospace" font-size="12" fill="#f8fafc" text-anchor="middle" font-weight="bold">82%</text>
        <text x="0" y="14" font-family="'Consolas', monospace" font-size="7.5" fill="#94a3b8" text-anchor="middle">QUOTA</text>
      </g>

      <!-- Right Top Widget: TPS Sparkline & Cache Hit -->
      <rect x="160" y="72" width="138" height="58" rx="10" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.12)" stroke-width="1"/>
      <text x="170" y="87" font-family="'Consolas', monospace" font-size="8.5" fill="#38bdf8" font-weight="bold">CACHE HIT 94.2%</text>
      <path d="M 170 118 L 188 112 L 206 116 L 224 102 L 242 106 L 260 95 L 278 99 L 290 92" stroke="#34d399" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>

      <!-- Right Bottom Widget: 20-Dot Step Progress & Branch -->
      <rect x="160" y="140" width="138" height="44" rx="10" fill="rgba(255,255,255,0.04)" stroke="rgba(255,255,255,0.12)" stroke-width="1"/>
      <text x="170" y="155" font-family="'Consolas', monospace" font-size="8" fill="#c084fc" font-weight="bold">BRANCH · STEPS 16/20</text>
      <!-- Dot Matrix Bar -->
      <g transform="translate(170, 164)">
        <circle cx="4" cy="4" r="2.5" fill="#38bdf8"/>
        <circle cx="14" cy="4" r="2.5" fill="#38bdf8"/>
        <circle cx="24" cy="4" r="2.5" fill="#38bdf8"/>
        <circle cx="34" cy="4" r="2.5" fill="#818cf8"/>
        <circle cx="44" cy="4" r="2.5" fill="#818cf8"/>
        <circle cx="54" cy="4" r="2.5" fill="#a855f7"/>
        <circle cx="64" cy="4" r="2.5" fill="#a855f7"/>
        <circle cx="74" cy="4" r="2.5" fill="#ec4899"/>
        <circle cx="84" cy="4" r="2.5" fill="#ec4899"/>
        <circle cx="94" cy="4" r="2.5" fill="rgba(255,255,255,0.2)"/>
        <circle cx="104" cy="4" r="2.5" fill="rgba(255,255,255,0.2)"/>
        <circle cx="114" cy="4" r="2.5" fill="rgba(255,255,255,0.2)"/>
      </g>

      <!-- Bottom Composer Border Beam Pill -->
      <rect x="44" y="196" width="252" height="24" rx="12" fill="rgba(15, 23, 42, 0.9)" stroke="url(#beamGrad)" stroke-width="1.8"/>
      <text x="170" y="211" font-family="'Consolas', monospace" font-size="9" fill="#e2e8f0" text-anchor="middle">NON-INVASIVE LOCAL CDP · READ-ONLY SQLITE</text>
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
    background: rgba(139, 92, 246, 0.14);
    border: 1px solid {spec['badge_color']};
    color: #c4b5fd;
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
    font-size: 50px;
    font-weight: 800;
    line-height: 1.18;
    margin-bottom: 18px;
    background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 50%, #c084fc 100%);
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
    filter: drop-shadow(0 0 30px rgba(139, 92, 246, 0.35));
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

    temp_html = os.path.abspath("temp_agy_pt_banner.html")
    temp_png = os.path.abspath("temp_agy_pt_banner.png")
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
