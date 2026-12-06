from __future__ import annotations

import html
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "contributions.json"
ASSETS_DIR = ROOT / "assets"

# ─────────────────────────────────────────────────────────────────────────────
# Profile Configuration (Edit here to customize everything in one place)
# ─────────────────────────────────────────────────────────────────────────────

PROFILE = {
    "name": "Shubh Srivastava",
    "handle": "shubh-srivastava",
    "status": "OPEN TO COLLABORATION",
    "headline": "Computer Science Student · Systems, Cryptography & Full-Stack Builder",
    "terminal_cmd": "building from first principles — C++, ZKP, ML & React",
    "whoami": [
        ("role", "CS Student & Full-Stack Builder"),
        ("focus", "Blockchain · ZK Proofs · ML · Systems"),
        ("languages", "C++ · Python · JS · Java · SQL"),
        ("frontend", "React · Vite · HTML5 · CSS3"),
        ("security", "Schnorr ZKP · Hashing · Signatures"),
        ("exploring", "Distributed Systems & Agentic AI"),
        ("ethos", "Depth over quantity."),
    ],
}

STACK_ROWS: list[list[tuple[str, str]]] = [
    [
        ("C++", "#f34b7d"),
        ("Python", "#3572A5"),
        ("JavaScript", "#eab308"),
        ("Java", "#d97706"),
    ],
    [
        ("React", "#38bdf8"),
        ("SQL / MySQL", "#f97316"),
        ("Vite", "#818cf8"),
        ("REST APIs", "#10b981"),
    ],
    [
        ("ZK Proofs", "#a78bfa"),
        ("Blockchain", "#22d3ee"),
        ("Scikit-learn", "#f59e0b"),
    ],
]

PROJECTS = [
    {
        "slug": "project-zkp",
        "eyebrow": "CRYPTOGRAPHY · C++",
        "title": "Secure IP Ownership (Blockchain + ZKP)",
        "lines": [
            "Custom C++ blockchain integrating Schnorr Zero-Knowledge",
            "Proofs & REST API for privacy-preserving IP verification.",
        ],
        "tags": [("C++", "#f34b7d"), ("Schnorr ZKP", "#818cf8"), ("Blockchain", "#22d3ee")],
        "icon": "shield",
    },
    {
        "slug": "project-ml",
        "eyebrow": "MACHINE LEARNING · PYTHON",
        "title": "End-to-End ML Pipeline & Benchmark",
        "lines": [
            "Reproducible workflow covering preprocessing, feature",
            "engineering, multi-model comparison, and evaluation metrics.",
        ],
        "tags": [("Python", "#3572A5"), ("Scikit-learn", "#f59e0b"), ("CNNs", "#10b981")],
        "icon": "nodes",
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# Dual Dark / Light Theme System (Native GitHub Canvas Matched)
# ─────────────────────────────────────────────────────────────────────────────

THEMES: dict[str, dict[str, Any]] = {
    "dark": {
        "bg": "#0d1117",
        "bg_grad_end": "#101624",
        "surface": "#111620",
        "surface_alt": "#171e2b",
        "surface_header": "#141a26",
        "border": "#242d3d",
        "border_soft": "#1c2330",
        "text": "#f1f5f9",
        "text_secondary": "#94a3b8",
        "text_muted": "#64748b",
        "accent": "#818cf8",
        "accent_strong": "#6366f1",
        "cyan": "#22d3ee",
        "emerald": "#34d399",
        "amber": "#fbbf24",
        "grid_dot": "#334155",
        "glow_opacity": "0.24",
        "line_stroke": "#334155",
        "spark_fill_top": "0.28",
        "spark_fill_bot": "0.0",
        "heatmap": ["#161b22", "#1e2952", "#312e81", "#4f46e5", "#6366f1", "#22d3ee"],
    },
    "light": {
        "bg": "#ffffff",
        "bg_grad_end": "#f5f7ff",
        "surface": "#f8fafc",
        "surface_alt": "#ffffff",
        "surface_header": "#f1f5f9",
        "border": "#dbe2ec",
        "border_soft": "#e2e8f0",
        "text": "#0f172a",
        "text_secondary": "#475569",
        "text_muted": "#64748b",
        "accent": "#4f46e5",
        "accent_strong": "#4338ca",
        "cyan": "#0891b2",
        "emerald": "#059669",
        "amber": "#d97706",
        "grid_dot": "#cbd5e1",
        "glow_opacity": "0.14",
        "line_stroke": "#cbd5e1",
        "spark_fill_top": "0.18",
        "spark_fill_bot": "0.0",
        "heatmap": ["#edf2f7", "#e0e7ff", "#a5b4fc", "#6366f1", "#4338ca", "#0891b2"],
    },
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def load_data() -> dict[str, Any]:
    if not DATA_FILE.exists():
        return {
            "total": 0,
            "active_days": 0,
            "current_streak": 0,
            "longest_streak": 0,
            "best_day": {"date": "-", "count": 0},
            "monthly": {},
            "days": [],
            "source": "empty",
        }
    payload = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    if "active_days" not in payload:
        payload["active_days"] = sum(
            1 for item in payload.get("days", []) if int(item.get("count", 0)) > 0
        )
    return payload


# ─────────────────────────────────────────────────────────────────────────────
# 1. Hero Banner SVG (880 x 236)
# ─────────────────────────────────────────────────────────────────────────────

def render_hero(theme_name: str, t: dict[str, Any]) -> str:
    w, h = 880, 236

    # Cryptographic / ZKP hexagonal node constellation on the right side
    cx, cy = 738, 118
    ring_r = 68
    outer_nodes: list[tuple[float, float]] = []
    for i in range(6):
        angle = math.radians(i * 60 - 30)
        outer_nodes.append((cx + ring_r * math.cos(angle), cy + ring_r * math.sin(angle)))

    inner_r = 32
    inner_nodes: list[tuple[float, float]] = []
    for i in range(3):
        angle = math.radians(i * 120 - 90)
        inner_nodes.append((cx + inner_r * math.cos(angle), cy + inner_r * math.sin(angle)))

    # Edges for the cryptographic lattice
    edges: list[tuple[tuple[float, float], tuple[float, float]]] = []
    for i in range(6):
        edges.append((outer_nodes[i], outer_nodes[(i + 1) % 6]))
    for i in range(3):
        edges.append((inner_nodes[i], inner_nodes[(i + 1) % 3]))
        edges.append((inner_nodes[i], (cx, cy)))
    # Cross-links from inner triangle to outer hex
    cross_pairs = [(0, 5), (0, 0), (1, 1), (1, 2), (2, 3), (2, 4)]
    for inner_idx, outer_idx in cross_pairs:
        edges.append((inner_nodes[inner_idx], outer_nodes[outer_idx]))

    edge_svg = "\n".join(
        f'    <line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" '
        f'stroke="{t["accent"]}" stroke-opacity="0.28" stroke-width="1.1" />'
        for p1, p2 in edges
    )

    outer_node_svg = "\n".join(
        f'    <circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="1.5" />'
        for x, y in outer_nodes
    )
    inner_node_svg = "\n".join(
        f'    <circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" fill="{t["cyan"]}" fill-opacity="0.9" />'
        for x, y in inner_nodes
    )

    # Smooth animated proof-packets traversing the lattice
    path_hex = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in outer_nodes) + " Z"
    path_tri = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in inner_nodes) + " Z"
    path_diag = (
        f"M {outer_nodes[4][0]:.1f} {outer_nodes[4][1]:.1f} "
        f"L {inner_nodes[2][0]:.1f} {inner_nodes[2][1]:.1f} "
        f"L {cx:.1f} {cy:.1f} "
        f"L {inner_nodes[0][0]:.1f} {inner_nodes[0][1]:.1f} "
        f"L {outer_nodes[0][0]:.1f} {outer_nodes[0][1]:.1f}"
    )

    status_text = f'{PROFILE["status"]}  ·  @{PROFILE["handle"]}'
    status_pill_w = len(status_text) * 6.9 + 40
    cursor_x = 18 + len(PROFILE["terminal_cmd"]) * 7.55 + 6

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(PROFILE['name'])} — {esc(PROFILE['headline'])}">
  <title>{esc(PROFILE['name'])} — GitHub Profile</title>
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}" />
      <stop offset="100%" stop-color="{t['bg_grad_end']}" />
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['cyan']}" />
    </linearGradient>
    <radialGradient id="auroraRight" cx="78%" cy="48%" r="42%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['glow_opacity']}" />
      <stop offset="55%" stop-color="{t['cyan']}" stop-opacity="0.08" />
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="dotMaskGrad" cx="80%" cy="50%" r="55%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.7" />
      <stop offset="65%" stop-color="#ffffff" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </radialGradient>
    <pattern id="dotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.15" fill="{t['grid_dot']}" />
    </pattern>
    <mask id="dotFadeMask">
      <rect width="{w}" height="{h}" fill="url(#dotMaskGrad)" />
    </mask>
    <clipPath id="heroClip">
      <rect width="{w}" height="{h}" rx="16" />
    </clipPath>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="{w}" height="{h}" fill="url(#heroBg)" />
    <rect width="{w}" height="{h}" fill="url(#dotGrid)" mask="url(#dotFadeMask)" />
    <rect width="{w}" height="{h}" fill="url(#auroraRight)" />

    <!-- Subtle top accent hairline -->
    <rect x="0" y="0" width="{w}" height="2" fill="url(#accentGrad)" opacity="0.75" />

    <!-- Right-side ZKP Cryptographic Lattice -->
    <g>
      <circle cx="{cx}" cy="{cy}" r="88" fill="none" stroke="{t['accent']}" stroke-opacity="0.14" stroke-dasharray="3 6" />
      <circle cx="{cx}" cy="{cy}" r="50" fill="none" stroke="{t['cyan']}" stroke-opacity="0.12" stroke-dasharray="2 5" />
{edge_svg}
{outer_node_svg}
{inner_node_svg}

      <!-- Central Verifier Core -->
      <circle cx="{cx}" cy="{cy}" r="14" fill="{t['accent']}" fill-opacity="0.14">
        <animate attributeName="r" values="12;19;12" dur="4.2s" repeatCount="indefinite" />
        <animate attributeName="fill-opacity" values="0.22;0.04;0.22" dur="4.2s" repeatCount="indefinite" />
      </circle>
      <polygon points="{cx},{cy-8} {cx+8},{cy} {cx},{cy+8} {cx-8},{cy}" fill="url(#accentGrad)" />
      <circle cx="{cx}" cy="{cy}" r="2.2" fill="{t['bg']}" />

      <!-- Animated Proof Packets -->
      <circle r="2.6" fill="{t['cyan']}">
        <animateMotion dur="9s" repeatCount="indefinite" path="{path_hex}" />
      </circle>
      <circle r="2.3" fill="{t['accent']}">
        <animateMotion dur="6.5s" repeatCount="indefinite" path="{path_tri}" />
      </circle>
      <circle r="2.2" fill="{t['emerald']}">
        <animateMotion dur="5.2s" repeatCount="indefinite" path="{path_diag}" />
      </circle>
    </g>

    <!-- Left Editorial Content -->
    <g transform="translate(38, 32)">
      <!-- Status Badge -->
      <rect x="0" y="0" width="{status_pill_w:.0f}" height="26" rx="13" fill="{t['surface_alt']}" stroke="{t['border']}" />
      <circle cx="15" cy="13" r="4" fill="{t['emerald']}">
        <animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite" />
      </circle>
      <text x="27" y="17" fill="{t['text_secondary']}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="0.4">{esc(status_text)}</text>

      <!-- Display Name -->
      <text x="0" y="82" fill="{t['text']}" font-family="{SANS}" font-size="42" font-weight="800" letter-spacing="-1.2">{esc(PROFILE['name'])}<tspan fill="url(#accentGrad)">.</tspan></text>

      <!-- Positioning Line -->
      <text x="0" y="112" fill="{t['text_secondary']}" font-family="{SANS}" font-size="15" font-weight="500">{esc(PROFILE['headline'])}</text>

      <!-- Divider -->
      <line x1="0" y1="136" x2="515" y2="136" stroke="{t['border']}" stroke-width="1" />

      <!-- Terminal Prompt Line -->
      <g transform="translate(0, 165)">
        <text x="0" y="0" fill="{t['accent']}" font-family="{MONO}" font-size="13" font-weight="700">❯</text>
        <text x="18" y="0" fill="{t['text']}" font-family="{MONO}" font-size="12.5" font-weight="500">{esc(PROFILE['terminal_cmd'])}</text>
        <rect x="{cursor_x:.1f}" y="-11" width="7.5" height="14" rx="1.5" fill="{t['cyan']}">
          <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.49;0.5;1" dur="1.1s" repeatCount="indefinite" />
        </rect>
      </g>
    </g>
  </g>

  <!-- Crisp Outer Border -->
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{t['border']}" />
</svg>
"""


# ─────────────────────────────────────────────────────────────────────────────
# 2. Bento Dashboard SVG (880 x 320): Whoami + Live Telemetry + Core Stack
# ─────────────────────────────────────────────────────────────────────────────

def build_sparkline(
    monthly: dict[str, int],
    x0: float,
    y0: float,
    width: float,
    height: float,
    t: dict[str, Any],
) -> str:
    items = sorted(monthly.items())
    # Keep the last 8 months that show actual momentum (or last 8 available)
    non_zero_indices = [idx for idx, (_, val) in enumerate(items) if val > 0]
    if non_zero_indices:
        first_active = max(0, non_zero_indices[0])
        window = items[first_active:]
        if len(window) > 8:
            window = window[-8:]
        elif len(window) < 6:
            window = items[-min(8, len(items)):]
    else:
        window = items[-8:]

    if len(window) < 2:
        return ""

    values = [v for _, v in window]
    max_val = max(max(values), 1)
    step_x = width / (len(values) - 1)

    pts: list[tuple[float, float]] = []
    for idx, val in enumerate(values):
        px = x0 + idx * step_x
        py = y0 + height - (val / max_val) * (height - 8) - 4
        pts.append((px, py))

    # Smooth quadratic/cubic path through points
    line_parts = [f"M {pts[0][0]:.1f} {pts[0][1]:.1f}"]
    for i in range(1, len(pts)):
        prev_x, prev_y = pts[i - 1]
        cur_x, cur_y = pts[i]
        mid_x = (prev_x + cur_x) / 2
        line_parts.append(f"C {mid_x:.1f} {prev_y:.1f}, {mid_x:.1f} {cur_y:.1f}, {cur_x:.1f} {cur_y:.1f}")
    line_d = " ".join(line_parts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {y0 + height:.1f} L {pts[0][0]:.1f} {y0 + height:.1f} Z"

    # Format start & end month labels
    def fmt_month(ym: str) -> str:
        try:
            return datetime.strptime(ym, "%Y-%m").strftime("%b '%y")
        except ValueError:
            return ym

    start_lbl = fmt_month(window[0][0])
    end_lbl = fmt_month(window[-1][0])
    peak_idx = values.index(max(values))
    peak_x, peak_y = pts[peak_idx]
    peak_val = values[peak_idx]

    dots = []
    for idx, (px, py) in enumerate(pts):
        if idx == peak_idx:
            dots.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.4" fill="{t["cyan"]}" stroke="{t["surface"]}" stroke-width="1.6" />'
            )
        elif idx == len(pts) - 1:
            dots.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{t["accent"]}" stroke="{t["surface"]}" stroke-width="1.5" />'
            )
        else:
            dots.append(
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2" fill="{t["accent"]}" fill-opacity="0.65" />'
            )

    return f"""    <line x1="{x0:.1f}" y1="{y0 + height:.1f}" x2="{x0 + width:.1f}" y2="{y0 + height:.1f}" stroke="{t['border_soft']}" stroke-width="1" />
    <path d="{area_d}" fill="url(#sparkArea)" />
    <path d="{line_d}" fill="none" stroke="url(#sparkStroke)" stroke-width="2" stroke-linecap="round" />
    {''.join(dots)}
    <text x="{x0:.1f}" y="{y0 + height + 14:.1f}" fill="{t['text_muted']}" font-family="{MONO}" font-size="9.5">{esc(start_lbl)}</text>
    <text x="{x0 + width / 2:.1f}" y="{y0 + height + 14:.1f}" text-anchor="middle" fill="{t['text_muted']}" font-family="{MONO}" font-size="9.5">peak {peak_val}/mo</text>
    <text x="{x0 + width:.1f}" y="{y0 + height + 14:.1f}" text-anchor="end" fill="{t['text_muted']}" font-family="{MONO}" font-size="9.5">{esc(end_lbl)}</text>"""


def render_bento(theme_name: str, t: dict[str, Any], data: dict[str, Any]) -> str:
    w, h = 880, 320
    left_w = 480
    gutter = 16
    right_x = left_w + gutter
    right_w = w - right_x  # 384

    # Card 1: IDE / JSON whoami lines
    whoami_rows = PROFILE["whoami"]
    code_lines: list[str] = []
    start_y = 74
    row_h = 28

    # Line 01: opening brace
    code_lines.append(
        f'    <text x="18" y="{start_y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11" opacity="0.55">01</text>'
        f'<text x="44" y="{start_y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11.8">{{</text>'
    )
    for idx, (key, val) in enumerate(whoami_rows, start=2):
        y = start_y + (idx - 1) * row_h
        comma = "," if idx - 1 < len(whoami_rows) else ""
        code_lines.append(
            f'    <text x="18" y="{y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11" opacity="0.55">{idx:02d}</text>'
            f'<text x="58" y="{y}" fill="{t["accent"]}" font-family="{MONO}" font-size="11.8" font-weight="600">"{esc(key)}"</text>'
            f'<text x="144" y="{y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11.8">:</text>'
            f'<text x="156" y="{y}" fill="{t["text"]}" font-family="{MONO}" font-size="11.8">"{esc(val)}"<tspan fill="{t["text_muted"]}">{comma}</tspan></text>'
        )
    closing_idx = len(whoami_rows) + 2
    closing_y = start_y + (closing_idx - 1) * row_h
    code_lines.append(
        f'    <text x="18" y="{closing_y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11" opacity="0.55">{closing_idx:02d}</text>'
        f'<text x="44" y="{closing_y}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="11.8">}}</text>'
    )

    # Card 2: Telemetry KPIs + Sparkline
    total = int(data.get("total", 0))
    longest = int(data.get("longest_streak", 0))
    active_days = int(data.get("active_days", 0))
    sparkline_svg = build_sparkline(
        data.get("monthly", {}),
        x0=right_x + 22,
        y0=102,
        width=right_w - 44,
        height=40,
        t=t,
    )

    # Card 3: Core Stack Pills
    pill_svgs: list[str] = []
    pill_y_start = 224
    pill_row_h = 30
    for r_idx, row in enumerate(STACK_ROWS):
        cur_x = right_x + 20
        py = pill_y_start + r_idx * pill_row_h
        for label, dot_color in row:
            pill_w = max(56, int(len(label) * 6.9 + 28))
            pill_svgs.append(
                f'    <g transform="translate({cur_x}, {py})">'
                f'<rect width="{pill_w}" height="23" rx="7" fill="{t["surface_alt"]}" stroke="{t["border"]}" />'
                f'<circle cx="11" cy="11.5" r="3.2" fill="{dot_color}" />'
                f'<text x="20" y="15.2" fill="{t["text"]}" font-family="{MONO}" font-size="10.8" font-weight="500">{esc(label)}</text>'
                f"</g>"
            )
            cur_x += pill_w + 8

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Shubh Srivastava profile overview, GitHub telemetry, and tech stack">
  <title>Profile Bento Dashboard</title>
  <defs>
    <linearGradient id="sparkStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" />
      <stop offset="100%" stop-color="{t['cyan']}" />
    </linearGradient>
    <linearGradient id="sparkArea" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="{t['spark_fill_top']}" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="{t['spark_fill_bot']}" />
    </linearGradient>
    <clipPath id="leftCardClip">
      <rect x="0" y="0" width="{left_w}" height="{h}" rx="16" />
    </clipPath>
  </defs>

  <!-- CARD 1: whoami.json -->
  <g clip-path="url(#leftCardClip)">
    <rect x="0" y="0" width="{left_w}" height="{h}" fill="{t['surface']}" />
    <rect x="0" y="0" width="{left_w}" height="42" fill="{t['surface_header']}" />
    <line x1="0" y1="42" x2="{left_w}" y2="42" stroke="{t['border']}" stroke-width="1" />

    <!-- Subtle window controls -->
    <circle cx="22" cy="21" r="4.5" fill="#ff5f56" fill-opacity="0.82" />
    <circle cx="37" cy="21" r="4.5" fill="#ffbd2e" fill-opacity="0.82" />
    <circle cx="52" cy="21" r="4.5" fill="#27c93f" fill-opacity="0.82" />
    <text x="72" y="25" fill="{t['text_secondary']}" font-family="{MONO}" font-size="11.5" font-weight="500">~/shubh/whoami.json</text>
    <rect x="{left_w - 64}" y="12" width="46" height="18" rx="5" fill="{t['surface_alt']}" stroke="{t['border']}" />
    <text x="{left_w - 41}" y="24.5" text-anchor="middle" fill="{t['text_muted']}" font-family="{MONO}" font-size="9.5" font-weight="600">JSON</text>

{chr(10).join(code_lines)}
  </g>
  <rect x="0.5" y="0.5" width="{left_w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{t['border']}" />

  <!-- CARD 2: Live GitHub Telemetry -->
  <g>
    <rect x="{right_x}" y="0" width="{right_w}" height="168" rx="16" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="{right_x + 20}" y="27" fill="{t['text_muted']}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9">GITHUB TELEMETRY</text>
    <rect x="{right_x + right_w - 88}" y="14" width="68" height="19" rx="9.5" fill="{t['surface_alt']}" stroke="{t['border']}" />
    <circle cx="{right_x + right_w - 75}" cy="23.5" r="3" fill="{t['emerald']}" />
    <text x="{right_x + right_w - 66}" y="27" fill="{t['text_secondary']}" font-family="{MONO}" font-size="9.5" font-weight="600">SYNCED</text>

    <!-- 3 KPIs -->
    <g transform="translate({right_x + 22}, 68)">
      <text x="0" y="0" fill="{t['text']}" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6">{total:,}</text>
      <text x="0" y="16" fill="{t['text_muted']}" font-family="{MONO}" font-size="10">1y contribs</text>
    </g>
    <g transform="translate({right_x + 144}, 68)">
      <text x="0" y="0" fill="{t['accent']}" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6">{longest}d</text>
      <text x="0" y="16" fill="{t['text_muted']}" font-family="{MONO}" font-size="10">best streak</text>
    </g>
    <g transform="translate({right_x + 264}, 68)">
      <text x="0" y="0" fill="{t['cyan']}" font-family="{SANS}" font-size="26" font-weight="800" letter-spacing="-0.6">{active_days}</text>
      <text x="0" y="16" fill="{t['text_muted']}" font-family="{MONO}" font-size="10">active days</text>
    </g>

    <!-- Monthly Momentum Sparkline -->
{sparkline_svg}
  </g>

  <!-- CARD 3: Core Stack -->
  <g>
    <rect x="{right_x}" y="184" width="{right_w}" height="136" rx="16" fill="{t['surface']}" stroke="{t['border']}" />
    <text x="{right_x + 20}" y="210" fill="{t['text_muted']}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9">CORE STACK &amp; DOMAINS</text>
{chr(10).join(pill_svgs)}
  </g>
</svg>
"""


# ─────────────────────────────────────────────────────────────────────────────
# 3. Clickable Featured Project Cards (432 x 154 each)
# ─────────────────────────────────────────────────────────────────────────────

def project_icon_svg(icon: str, color: str) -> str:
    if icon == "shield":
        return (
            f'<path d="M12 2.5L4.5 5.6v5.2c0 4.6 3.2 8.8 7.5 10.2 4.3-1.4 7.5-5.6 7.5-10.2V5.6L12 2.5z" '
            f'fill="none" stroke="{color}" stroke-width="1.7" stroke-linejoin="round" />'
            f'<path d="M9.2 11.7l2 2 3.8-4" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" />'
        )
    return (
        f'<circle cx="6" cy="7" r="2.2" fill="none" stroke="{color}" stroke-width="1.6" />'
        f'<circle cx="18" cy="7" r="2.2" fill="none" stroke="{color}" stroke-width="1.6" />'
        f'<circle cx="12" cy="17.5" r="2.2" fill="none" stroke="{color}" stroke-width="1.6" />'
        f'<line x1="8" y1="8.2" x2="10.8" y2="15.5" stroke="{color}" stroke-width="1.4" />'
        f'<line x1="16" y1="8.2" x2="13.2" y2="15.5" stroke="{color}" stroke-width="1.4" />'
        f'<line x1="8.2" y1="7" x2="15.8" y2="7" stroke="{color}" stroke-width="1.4" />'
    )


def render_project_card(project: dict[str, Any], theme_name: str, t: dict[str, Any]) -> str:
    w, h = 432, 154
    accent_color = t["accent"] if project["icon"] == "shield" else t["cyan"]

    tag_svgs: list[str] = []
    tx = 22
    for label, dot_color in project["tags"]:
        tw = max(54, int(len(label) * 6.6 + 26))
        tag_svgs.append(
            f'  <g transform="translate({tx}, 115)">'
            f'<rect width="{tw}" height="22" rx="6.5" fill="{t["surface_alt"]}" stroke="{t["border"]}" />'
            f'<circle cx="10.5" cy="11" r="3" fill="{dot_color}" />'
            f'<text x="19" y="14.6" fill="{t["text_secondary"]}" font-family="{MONO}" font-size="10.2" font-weight="500">{esc(label)}</text>'
            f"</g>"
        )
        tx += tw + 8

    line1 = esc(project["lines"][0])
    line2 = esc(project["lines"][1])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(project['title'])}">
  <title>{esc(project['title'])}</title>
  <defs>
    <radialGradient id="projGlow" cx="92%" cy="10%" r="55%">
      <stop offset="0%" stop-color="{accent_color}" stop-opacity="0.16" />
      <stop offset="100%" stop-color="{t['surface']}" stop-opacity="0" />
    </radialGradient>
    <clipPath id="projClip">
      <rect width="{w}" height="{h}" rx="16" />
    </clipPath>
  </defs>

  <g clip-path="url(#projClip)">
    <rect width="{w}" height="{h}" fill="{t['surface']}" />
    <rect width="{w}" height="{h}" fill="url(#projGlow)" />

    <!-- Top Row: Icon + Eyebrow + External Arrow -->
    <rect x="22" y="18" width="30" height="30" rx="8" fill="{t['surface_alt']}" stroke="{t['border']}" />
    <g transform="translate(25, 21)">
      {project_icon_svg(project['icon'], accent_color)}
    </g>
    <text x="62" y="37" fill="{t['text_muted']}" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="0.8">{esc(project['eyebrow'])}</text>
    <text x="{w - 22}" y="37" text-anchor="end" fill="{t['text_muted']}" font-family="{SANS}" font-size="15" font-weight="600">↗</text>

    <!-- Title & Description -->
    <text x="22" y="70" fill="{t['text']}" font-family="{SANS}" font-size="16" font-weight="700" letter-spacing="-0.25">{esc(project['title'])}</text>
    <text x="22" y="90" fill="{t['text_secondary']}" font-family="{SANS}" font-size="12.2">{line1}</text>
    <text x="22" y="106" fill="{t['text_secondary']}" font-family="{SANS}" font-size="12.2">{line2}</text>

    <!-- Bottom Tags -->
{chr(10).join(tag_svgs)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{t['border']}" />
</svg>
"""


# ─────────────────────────────────────────────────────────────────────────────
# 4. Contribution Activity Heatmap Card (880 x 212)
# ─────────────────────────────────────────────────────────────────────────────

def level_for(count: int, stored_level: int) -> int:
    if 0 <= stored_level <= 5:
        return stored_level
    if count <= 0:
        return 0
    if count == 1:
        return 1
    if count <= 3:
        return 2
    if count <= 6:
        return 3
    if count <= 10:
        return 4
    return 5


def render_activity(theme_name: str, t: dict[str, Any], data: dict[str, Any]) -> str:
    w, h = 880, 212
    days_map: dict[date, dict[str, Any]] = {}
    for item in data.get("days", []):
        d = datetime.strptime(str(item["date"]), "%Y-%m-%d").date()
        days_map[d] = item

    anchor_day = max(days_map) if days_map else date.today()
    # Anchor grid so the final column contains anchor_day
    days_since_sunday = (anchor_day.weekday() + 1) % 7
    last_sunday = anchor_day - timedelta(days=days_since_sunday)
    cols = 53
    rows = 7
    start = last_sunday - timedelta(weeks=cols - 1)

    cell = 12
    gap = 3
    step = cell + gap  # 15px
    left = 54  # 54 + 53*15 - 3 = 846, right margin = 34
    top = 64

    palette = t["heatmap"]
    rects: list[str] = []
    month_labels: list[str] = []
    seen_months: set[str] = set()

    for week in range(cols):
        week_start = start + timedelta(days=week * 7)
        month_key = week_start.strftime("%Y-%m")
        if week_start.day <= 7 and month_key not in seen_months and week < cols - 1:
            seen_months.add(month_key)
            month_labels.append(
                f'  <text x="{left + week * step}" y="53" fill="{t["text_muted"]}" font-family="{MONO}" font-size="10">{week_start.strftime("%b")}</text>'
            )
        for weekday in range(rows):
            current = week_start + timedelta(days=weekday)
            if current > anchor_day:
                continue
            item = days_map.get(current, {"count": 0, "level": 0})
            count = int(item.get("count", 0))
            level = level_for(count, int(item.get("level", 0)))
            color = palette[level]
            delay = (week * 0.011) + (weekday * 0.015)
            label = f"{count} contributions on {current.isoformat()}"
            rects.append(
                f'    <rect x="{left + week * step}" y="{top + weekday * step}" width="{cell}" height="{cell}" rx="3" fill="{color}" opacity="0">'
                f"<title>{esc(label)}</title>"
                f'<animate attributeName="opacity" from="0" to="1" dur="0.32s" begin="{delay:.3f}s" fill="freeze" />'
                "</rect>"
            )

    weekday_labels = [
        (1, "Mon"),
        (3, "Wed"),
        (5, "Fri"),
    ]
    day_svg = "\n".join(
        f'  <text x="22" y="{top + row_idx * step + 10}" fill="{t["text_muted"]}" font-family="{MONO}" font-size="9.5">{lbl}</text>'
        for row_idx, lbl in weekday_labels
    )

    total = int(data.get("total", 0))
    longest = int(data.get("longest_streak", 0))
    current = int(data.get("current_streak", 0))
    best = data.get("best_day", {"date": "-", "count": 0})
    summary_text = f"{total:,} contributions  ·  {longest}d best streak  ·  {current}d current"
    summary_w = int(len(summary_text) * 6.3 + 22)

    legend_x = w - 168
    legend_parts = [
        f'  <text x="{legend_x - 32}" y="191" fill="{t["text_muted"]}" font-family="{MONO}" font-size="10">Less</text>'
    ]
    for idx, color in enumerate(palette):
        legend_parts.append(
            f'  <rect x="{legend_x + idx * 15}" y="182" width="11" height="11" rx="2.5" fill="{color}" />'
        )
    legend_parts.append(
        f'  <text x="{legend_x + len(palette) * 15 + 6}" y="191" fill="{t["text_muted"]}" font-family="{MONO}" font-size="10">More</text>'
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub contribution heatmap for {esc(PROFILE['handle'])}">
  <title>Contribution Activity — {esc(PROFILE['name'])}</title>
  <rect width="{w}" height="{h}" rx="16" fill="{t['surface']}" />
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{t['border']}" />

  <!-- Header -->
  <text x="22" y="29" fill="{t['text_muted']}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9">CONTRIBUTION GRAPH</text>
  <rect x="{w - 22 - summary_w}" y="14" width="{summary_w}" height="22" rx="11" fill="{t['surface_alt']}" stroke="{t['border']}" />
  <text x="{w - 22 - summary_w / 2:.1f}" y="28.5" text-anchor="middle" fill="{t['text_secondary']}" font-family="{MONO}" font-size="10" font-weight="500">{esc(summary_text)}</text>

  <!-- Month & Weekday Labels -->
{chr(10).join(month_labels)}
{day_svg}

  <!-- Heatmap Grid -->
  <g>
{chr(10).join(rects)}
  </g>

  <!-- Footer -->
  <text x="22" y="191" fill="{t['text_muted']}" font-family="{MONO}" font-size="10">Peak day: {best.get('count', 0)} on {esc(str(best.get('date', '-')))}  ·  Auto-updated daily via GitHub Actions</text>
{chr(10).join(legend_parts)}
</svg>
"""


# ─────────────────────────────────────────────────────────────────────────────
# 5. Minimal Connect Pill Buttons (212 x 40)
# ─────────────────────────────────────────────────────────────────────────────

def render_link_pill(kind: str, label: str, theme_name: str, t: dict[str, Any]) -> str:
    w, h = 212, 40
    if kind == "github":
        icon = (
            f'<path fill="{t["text"]}" fill-rule="evenodd" clip-rule="evenodd" '
            'd="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
            '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 '
            '1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 '
            '0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 '
            '1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 '
            '3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z" />'
        )
    else:
        icon = (
            f'<path fill="{t["accent"]}" '
            'd="M14.22 0H1.78C.8 0 0 .77 0 1.72v12.56C0 15.23.8 16 1.78 16h12.44c.98 0 1.78-.77 1.78-1.72V1.72C16 .77 15.2 0 14.22 0zM4.75 13.64H2.37V6h2.38v7.64zM3.56 4.96a1.38 1.38 0 110-2.76 1.38 1.38 0 010 2.76zM13.64 13.64h-2.37V9.92c0-.89-.02-2.03-1.24-2.03-1.24 0-1.43.97-1.43 1.96v3.79H6.23V6h2.28v1.04h.03c.32-.6 1.09-1.24 2.25-1.24 2.41 0 2.85 1.58 2.85 3.64v4.2z" />'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <title>{esc(label)}</title>
  <rect width="{w}" height="{h}" rx="12" fill="{t['surface']}" />
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="11.5" fill="none" stroke="{t['border']}" />
  <g transform="translate(18, 12)">{icon}</g>
  <text x="44" y="24.5" fill="{t['text']}" font-family="{SANS}" font-size="12.5" font-weight="600">{esc(label)}</text>
  <text x="{w - 18}" y="24.5" text-anchor="end" fill="{t['text_muted']}" font-family="{SANS}" font-size="13" font-weight="600">↗</text>
</svg>
"""


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()

    for theme_name, palette in THEMES.items():
        (ASSETS_DIR / f"hero-{theme_name}.svg").write_text(
            render_hero(theme_name, palette), encoding="utf-8"
        )
        (ASSETS_DIR / f"bento-{theme_name}.svg").write_text(
            render_bento(theme_name, palette, data), encoding="utf-8"
        )
        for project in PROJECTS:
            (ASSETS_DIR / f"{project['slug']}-{theme_name}.svg").write_text(
                render_project_card(project, theme_name, palette), encoding="utf-8"
            )
        (ASSETS_DIR / f"activity-{theme_name}.svg").write_text(
            render_activity(theme_name, palette, data), encoding="utf-8"
        )
        (ASSETS_DIR / f"link-github-{theme_name}.svg").write_text(
            render_link_pill("github", "Explore Repositories", theme_name, palette),
            encoding="utf-8",
        )
        (ASSETS_DIR / f"link-linkedin-{theme_name}.svg").write_text(
            render_link_pill("linkedin", "Connect on LinkedIn", theme_name, palette),
            encoding="utf-8",
        )

    print(f"Generated {len(list(ASSETS_DIR.glob('*.svg')))} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
