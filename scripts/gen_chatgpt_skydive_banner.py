import os
import subprocess

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
IMAGES_DIR = os.path.abspath("images")
os.makedirs(IMAGES_DIR, exist_ok=True)

spec = {
    "filename": "chatgpt-skydive-guide.jpg",
    "badge": "OPENAI · REAL-TIME COMPUTER USE",
    "badge_color": "#0ea5e9",
    "title": "ChatGPT Skydive",
    "subtitle": "GPT-6.1 Terra Full-Duplex Video & Audio Stream · Visual Overlay · Interrupt & Steer · 300 Clicks/Min",
    "glow_color": "rgba(14, 165, 233, 0.45)",
    "gradient": "radial-gradient(circle at 80% 25%, rgba(14, 165, 233, 0.30) 0%, transparent 58%), radial-gradient(circle at 20% 80%, rgba(16, 185, 129, 0.25) 0%, transparent 55%), linear-gradient(135deg, #060a14 0%, #0b1628 50%, #071b24 100%)",
    "tags": ["GPT-6.1 TERRA", "LIVE STREAMING", "VISUAL OVERLAY", "INTERRUPT & STEER", "MACOS 26", "2× ESC ABORT"],
    "icon_svg": """<svg width="340" height="260" viewBox="0 0 340 260" fill="none" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="skyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#38bdf8"/>
          <stop offset="50%" stop-color="#0ea5e9"/>
          <stop offset="100%" stop-color="#10b981"/>
        </linearGradient>
        <filter id="skyGlow" x="-25%" y="-25%" width="150%" height="150%">
          <feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="#0ea5e9" flood-opacity="0.55"/>
        </filter>
      </defs>

      <!-- Main macOS Desktop Frame -->
      <rect x="20" y="20" width="300" height="220" rx="18" fill="rgba(10, 16, 30, 0.92)" stroke="url(#skyGrad)" stroke-width="2.5" filter="url(#skyGlow)"/>

      <!-- Window Controls & Live Badge -->
      <circle cx="40" cy="38" r="4" fill="#ef4444" opacity="0.85"/>
      <circle cx="54" cy="38" r="4" fill="#f59e0b" opacity="0.85"/>
      <circle cx="68" cy="38" r="4" fill="#10b981" opacity="0.85"/>
      <rect x="188" y="30" width="114" height="16" rx="8" fill="rgba(14, 165, 233, 0.22)" stroke="#38bdf8" stroke-width="1"/>
      <circle cx="198" cy="38" r="3" fill="#34d399"/>
      <text x="250" y="41" font-family="'SF Mono', 'Consolas', monospace" font-size="8" fill="#bae6fd" text-anchor="middle" font-weight="bold">LIVE H.264 STREAM</text>

      <!-- Simulated App Window 1 with Visual Overlay Target Box -->
      <rect x="38" y="60" width="128" height="82" rx="10" fill="rgba(30, 41, 59, 0.85)" stroke="#38bdf8" stroke-width="1.8" stroke-dasharray="5 3"/>
      <rect x="46" y="68" width="66" height="14" rx="4" fill="rgba(14, 165, 233, 0.9)"/>
      <text x="79" y="78" font-family="'SF Mono', 'Consolas', monospace" font-size="7.5" fill="#ffffff" text-anchor="middle" font-weight="bold">OVERLAY BOX</text>
      <rect x="48" y="90" width="96" height="8" rx="4" fill="rgba(148, 163, 184, 0.28)"/>
      <rect x="48" y="106" width="72" height="8" rx="4" fill="rgba(148, 163, 184, 0.2)"/>
      <rect x="48" y="122" width="108" height="10" rx="5" fill="rgba(16, 185, 129, 0.25)" stroke="#10b981" stroke-width="1"/>

      <!-- Simulated App Window 2: Audio Waveform & Speed -->
      <rect x="178" y="60" width="124" height="82" rx="10" fill="rgba(255, 255, 255, 0.04)" stroke="rgba(255, 255, 255, 0.14)" stroke-width="1"/>
      <text x="190" y="76" font-family="'SF Mono', 'Consolas', monospace" font-size="8" fill="#34d399" font-weight="bold">VOICE + VIDEO</text>
      <!-- Live Audio Bars -->
      <g transform="translate(192, 92)">
        <rect x="0" y="12" width="5" height="16" rx="2.5" fill="#38bdf8"/>
        <rect x="11" y="4" width="5" height="32" rx="2.5" fill="#0ea5e9"/>
        <rect x="22" y="9" width="5" height="22" rx="2.5" fill="#34d399"/>
        <rect x="33" y="0" width="5" height="40" rx="2.5" fill="#38bdf8"/>
        <rect x="44" y="8" width="5" height="24" rx="2.5" fill="#10b981"/>
        <rect x="55" y="14" width="5" height="12" rx="2.5" fill="#38bdf8"/>
        <rect x="66" y="5" width="5" height="30" rx="2.5" fill="#0ea5e9"/>
        <rect x="77" y="11" width="5" height="18" rx="2.5" fill="#34d399"/>
        <rect x="88" y="15" width="5" height="10" rx="2.5" fill="#38bdf8"/>
      </g>

      <!-- Cursor Trajectory Curve & Pointer -->
      <path d="M 102 127 Q 150 165, 218 168" stroke="url(#skyGrad)" stroke-width="2.4" stroke-dasharray="4 3" fill="none"/>
      <circle cx="102" cy="127" r="4.5" fill="#38bdf8"/>
      <g transform="translate(214, 158)">
        <polygon points="0,0 0,20 5,15 10,23 13,21 8,13 15,13" fill="#ffffff" stroke="#0ea5e9" stroke-width="1.5"/>
      </g>

      <!-- Bottom Telemetry Pill -->
      <rect x="38" y="196" width="264" height="26" rx="13" fill="rgba(15, 23, 42, 0.92)" stroke="url(#skyGrad)" stroke-width="1.6"/>
      <text x="170" y="212" font-family="'SF Mono', 'Consolas', monospace" font-size="9" fill="#e2e8f0" text-anchor="middle">17×–26× FASTER · 300 CLICKS/MIN · 2× ESC ABORT</text>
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
    background: rgba(14, 165, 233, 0.14);
    border: 1px solid {spec['badge_color']};
    color: #7dd3fc;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 24px;
    font-family: 'SF Mono', 'Consolas', monospace;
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
    background: linear-gradient(135deg, #ffffff 0%, #bae6fd 50%, #34d399 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
  }}
  .subtitle {{
    font-size: 18px;
    line-height: 1.55;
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
    font-family: 'SF Mono', 'Consolas', monospace;
  }}
  .visual {{
    display: flex;
    align-items: center;
    justify-content: center;
    width: 360px;
    height: 280px;
    position: relative;
    filter: drop-shadow(0 0 30px rgba(14, 165, 233, 0.35));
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

    temp_html = os.path.abspath("temp_skydive_banner.html")
    temp_png = os.path.abspath("temp_skydive_banner.png")
    dest_path = os.path.join(IMAGES_DIR, spec["filename"])

    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_content)

    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        f"--screenshot={temp_png}",
        "--window-size=1376,768",
        "--hide-scrollbars",
        f"file://{temp_html}"
    ]
    subprocess.run(cmd, check=True)

    subprocess.run(
        ["sips", "-s", "format", "jpeg", "-s", "formatOptions", "95", temp_png, "--out", dest_path],
        check=True,
        stdout=subprocess.DEVNULL
    )

    if os.path.exists(temp_html):
        os.remove(temp_html)
    if os.path.exists(temp_png):
        os.remove(temp_png)

    print(f"Generated: {dest_path} ({os.path.getsize(dest_path)} bytes)")

if __name__ == "__main__":
    render()
