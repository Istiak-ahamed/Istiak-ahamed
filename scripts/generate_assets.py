"""Generate animated dark/light SVG banners and section headers for Istiak-ahamed/Istiak-ahamed.

Usage:
    python scripts/generate_assets.py

All generated files are written to assets/ and validated as well-formed XML.
No third-party dependencies required (standard library only).
"""

from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#111722",
        "card_2": "#151c29",
        "border": "#243044",
        "grid": "#1b2433",
        "text": "#f0f6fc",
        "muted": "#8b949e",
        "subtle": "#6e7681",
        "accent1": "#58a6ff",
        "accent2": "#8b5cf6",
        "accent3": "#34d399",
        "pill_bg": "#13211d",
        "pill_border": "#1f4d3b",
        "pill_text": "#34d399",
        "term_bg": "#0b0f16",
        "glow_opacity": "0.22",
        "glass_fill": "#ffffff",
        "glass_opacity": "0.04",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "card_2": "#eef2f7",
        "border": "#d0d7de",
        "grid": "#e6ebf1",
        "text": "#1f2328",
        "muted": "#57606a",
        "subtle": "#6e7781",
        "accent1": "#0969da",
        "accent2": "#6e40c9",
        "accent3": "#0e8a5c",
        "pill_bg": "#e6f6ef",
        "pill_border": "#9ed8bf",
        "pill_text": "#0e7a52",
        "term_bg": "#eef2f6",
        "glow_opacity": "0.14",
        "glass_fill": "#0969da",
        "glass_opacity": "0.05",
    },
}


def build_hero_svg(theme_name: str, t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 264" width="960" height="264" role="img" aria-label="Istiak Ahamed — Founder at Kinetix, Systems, AI Infrastructure and High-Performance Web">
  <defs>
    <linearGradient id="accentGrad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent1']}" />
      <stop offset="55%" stop-color="{t['accent2']}" />
      <stop offset="100%" stop-color="{t['accent3']}" />
    </linearGradient>
    <linearGradient id="borderGrad-{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent1']}" stop-opacity="0.55" />
      <stop offset="50%" stop-color="{t['border']}" stop-opacity="0.9" />
      <stop offset="100%" stop-color="{t['accent2']}" stop-opacity="0.45" />
    </linearGradient>
    <radialGradient id="glowA-{theme_name}" cx="20%" cy="22%" r="48%">
      <stop offset="0%" stop-color="{t['accent1']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="100%" stop-color="{t['accent1']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glowB-{theme_name}" cx="82%" cy="68%" r="46%">
      <stop offset="0%" stop-color="{t['accent2']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="100%" stop-color="{t['accent2']}" stop-opacity="0" />
    </radialGradient>
    <pattern id="grid-{theme_name}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="1" opacity="0.65" />
    </pattern>
    <clipPath id="cardClip-{theme_name}">
      <rect x="2" y="2" width="956" height="260" rx="18" />
    </clipPath>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.45; transform: scale(0.86); }}
      }}
      @keyframes blinkCursor {{
        0%, 49% {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes floatPane {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-6px); }}
      }}
      @keyframes floatPaneSlow {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(5px); }}
      }}
      @keyframes shimmerLine {{
        0% {{ transform: translateX(-340px); }}
        100% {{ transform: translateX(960px); }}
      }}
      @keyframes driftGlow {{
        0%, 100% {{ transform: translate(0px, 0px); }}
        50% {{ transform: translate(18px, -10px); }}
      }}
      .dot-pulse {{ transform-box: fill-box; transform-origin: center; animation: pulseDot 2.2s ease-in-out infinite; }}
      .cursor {{ animation: blinkCursor 1.1s steps(1) infinite; }}
      .pane-a {{ animation: floatPane 6.5s ease-in-out infinite; }}
      .pane-b {{ animation: floatPaneSlow 7.8s ease-in-out infinite; }}
      .shimmer {{ animation: shimmerLine 5.6s cubic-bezier(0.4, 0, 0.2, 1) infinite; }}
      .glow-drift {{ animation: driftGlow 10s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#cardClip-{theme_name})">
    <rect x="2" y="2" width="956" height="260" rx="18" fill="{t['card']}" />
    <rect x="2" y="2" width="956" height="260" fill="url(#grid-{theme_name})" />
    <rect class="glow-drift" x="-40" y="-20" width="1040" height="304" fill="url(#glowA-{theme_name})" />
    <rect class="glow-drift" x="-40" y="-20" width="1040" height="304" fill="url(#glowB-{theme_name})" />

    <!-- Top accent shimmer bar -->
    <rect x="2" y="2" width="956" height="3" fill="{t['border']}" opacity="0.5" />
    <rect class="shimmer" x="0" y="2" width="280" height="3" fill="url(#accentGrad-{theme_name})" />

    <!-- Right-side decorative glass layers -->
    <g opacity="0.92">
      <g class="pane-b">
        <rect x="706" y="42" width="194" height="122" rx="14" fill="{t['glass_fill']}" fill-opacity="{t['glass_opacity']}" stroke="{t['border']}" stroke-width="1.2" transform="rotate(-6 803 103)" />
        <rect x="728" y="68" width="90" height="6" rx="3" fill="{t['accent1']}" opacity="0.5" transform="rotate(-6 803 103)" />
        <rect x="728" y="84" width="132" height="5" rx="2.5" fill="{t['muted']}" opacity="0.32" transform="rotate(-6 803 103)" />
        <rect x="728" y="98" width="112" height="5" rx="2.5" fill="{t['muted']}" opacity="0.24" transform="rotate(-6 803 103)" />
      </g>
      <g class="pane-a">
        <rect x="684" y="76" width="212" height="132" rx="14" fill="{t['card_2']}" fill-opacity="0.88" stroke="{t['border']}" stroke-width="1.2" />
        <circle cx="706" cy="96" r="4" fill="#ef4444" opacity="0.85" />
        <circle cx="720" cy="96" r="4" fill="#f59e0b" opacity="0.85" />
        <circle cx="734" cy="96" r="4" fill="{t['accent3']}" opacity="0.9" />
        <line x1="684" y1="112" x2="896" y2="112" stroke="{t['border']}" stroke-width="1" />
        <text x="702" y="136" class="mono" font-size="11.5" fill="{t['accent1']}">fn</text>
        <text x="722" y="136" class="mono" font-size="11.5" fill="{t['text']}">ship_craft()</text>
        <text x="702" y="156" class="mono" font-size="11" fill="{t['muted']}">  latency: &lt;1ms</text>
        <text x="702" y="174" class="mono" font-size="11" fill="{t['muted']}">  bloat:   none</text>
        <text x="702" y="192" class="mono" font-size="11" fill="{t['accent3']}">  status:  active</text>
      </g>
    </g>

    <!-- Status pill -->
    <g>
      <rect x="48" y="38" width="290" height="28" rx="14" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1" />
      <circle class="dot-pulse" cx="65" cy="52" r="4" fill="{t['pill_text']}" />
      <text x="78" y="56" class="mono" font-size="11" font-weight="600" letter-spacing="0.6" fill="{t['pill_text']}">PRIORITIZING QUALITY OVER QUANTITY</text>
    </g>

    <!-- Name -->
    <text x="48" y="122" class="sans" font-size="52" font-weight="800" letter-spacing="-1.4" fill="{t['text']}">Istiak Ahamed</text>

    <!-- Subtitle -->
    <text x="48" y="158" class="sans" font-size="18" font-weight="500" fill="{t['muted']}">Founder @ Kinetix  ·  Systems, AI Tooling &amp; High-Performance Web</text>

    <!-- Terminal stack strip -->
    <g>
      <rect x="48" y="188" width="546" height="38" rx="10" fill="{t['term_bg']}" stroke="{t['border']}" stroke-width="1" />
      <text x="66" y="212" class="mono" font-size="12.5" fill="{t['accent3']}">$</text>
      <text x="82" y="212" class="mono" font-size="12.5" fill="{t['text']}">stack --focus</text>
      <text x="190" y="212" class="mono" font-size="12.5" fill="{t['accent1']}">rust · win32 · typescript · astro · python</text>
      <rect class="cursor" x="525" y="199" width="8" height="16" rx="1.5" fill="{t['accent1']}" />
    </g>
  </g>

  <rect x="2" y="2" width="956" height="260" rx="18" fill="none" stroke="url(#borderGrad-{theme_name})" stroke-width="1.5" />
</svg>
"""


def build_section_svg(
    slug: str, index_label: str, title: str, subtitle: str, theme_name: str, t: dict
) -> str:
    gid = f"sec-{slug}-{theme_name}"
    e_title = xml_escape(title)
    e_sub = xml_escape(subtitle)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 56" width="960" height="56" role="img" aria-label="{index_label} {e_title} — {e_sub}">
  <defs>
    <linearGradient id="line-{gid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent1']}" />
      <stop offset="50%" stop-color="{t['accent2']}" />
      <stop offset="100%" stop-color="{t['accent3']}" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="sweep-{gid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent1']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t['accent1']}" stop-opacity="0.95" />
      <stop offset="100%" stop-color="{t['accent3']}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="clip-{gid}">
      <rect x="0" y="0" width="960" height="56" />
    </clipPath>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
      @keyframes sweepBar-{gid} {{
        0% {{ transform: translateX(-220px); }}
        100% {{ transform: translateX(960px); }}
      }}
      .sweep {{ animation: sweepBar-{gid} 6.2s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#clip-{gid})">
    <rect x="0" y="0" width="960" height="56" fill="none" />
    <!-- Number pill -->
    <rect x="0" y="12" width="44" height="24" rx="6" fill="{t['card_2']}" stroke="{t['border']}" stroke-width="1" />
    <text x="22" y="28" text-anchor="middle" class="mono" font-size="11.5" font-weight="700" fill="{t['accent1']}">{index_label}</text>

    <!-- Title -->
    <text x="58" y="30" class="sans" font-size="18" font-weight="700" letter-spacing="0.4" fill="{t['text']}">{e_title}</text>

    <!-- Right-aligned subtle subtitle -->
    <text x="958" y="29" text-anchor="end" class="mono" font-size="11" letter-spacing="0.5" fill="{t['subtle']}">{e_sub}</text>

    <!-- Bottom divider line with subtle animated sweep -->
    <rect x="0" y="46" width="960" height="2" rx="1" fill="{t['border']}" opacity="0.7" />
    <rect x="0" y="46" width="240" height="2" rx="1" fill="url(#line-{gid})" />
    <rect class="sweep" x="0" y="46" width="180" height="2" rx="1" fill="url(#sweep-{gid})" />
  </g>
</svg>
"""


def build_footer_svg(theme_name: str, t: dict) -> str:
    gid = f"footer-{theme_name}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 52" width="960" height="52" role="img" aria-label="Istiak Ahamed — Built for speed, clarity, and lasting craft">
  <defs>
    <linearGradient id="fg-{gid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent1']}" stop-opacity="0.15" />
      <stop offset="35%" stop-color="{t['accent2']}" stop-opacity="0.85" />
      <stop offset="65%" stop-color="{t['accent3']}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="{t['accent1']}" stop-opacity="0.15" />
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
      @keyframes pulseLine {{
        0%, 100% {{ opacity: 0.65; }}
        50% {{ opacity: 1; }}
      }}
      .pline {{ animation: pulseLine 4.5s ease-in-out infinite; }}
    </style>
  </defs>
  <rect class="pline" x="0" y="8" width="960" height="2" rx="1" fill="url(#fg-{gid})" />
  <text x="480" y="34" text-anchor="middle" class="mono" font-size="11.5" letter-spacing="1.2" fill="{t['subtle']}">ISTIAK AHAMED  ·  QUALITY OVER QUANTITY  ·  2026</text>
</svg>
"""


def write_and_validate(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
    # Ensure well-formed XML
    ET.parse(path)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    sections = [
        ("about", "01", "About", "ENGINEERING & FOCUS"),
        ("projects", "02", "Featured Work", "SELECTED REPOSITORIES"),
        ("opensource", "03", "Open Source", "RUST & COMMUNITY PRs"),
        ("stack", "04", "Tech Stack", "LANGUAGES & INFRASTRUCTURE"),
        ("connect", "05", "Connect", "LINKS & CONTACT"),
    ]

    generated = []
    for theme_name, palette in THEMES.items():
        hero_path = ASSETS / f"hero-{theme_name}.svg"
        write_and_validate(hero_path, build_hero_svg(theme_name, palette))
        generated.append(hero_path)

        for slug, idx, title, sub in sections:
            sec_path = ASSETS / f"sec-{slug}-{theme_name}.svg"
            write_and_validate(
                sec_path, build_section_svg(slug, idx, title, sub, theme_name, palette)
            )
            generated.append(sec_path)

        footer_path = ASSETS / f"footer-{theme_name}.svg"
        write_and_validate(footer_path, build_footer_svg(theme_name, palette))
        generated.append(footer_path)

    for p in generated:
        print(f"OK  {p.relative_to(ROOT)}  ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
