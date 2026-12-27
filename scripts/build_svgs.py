from pathlib import Path
from html import escape

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#070b12",
        "card": "#0d1117",
        "panel": "#111824",
        "panel2": "#0e1520",
        "border": "#1f2a3a",
        "border_hi": "#2d3c52",
        "grid": "#162030",
        "text": "#f0f6fc",
        "text2": "#a3b5ca",
        "muted": "#64748b",
        "emerald": "#10b981",
        "emerald_soft": "#064e3b",
        "cyan": "#38bdf8",
        "cyan_soft": "#0c4a6e",
        "amber": "#f59e0b",
        "amber_soft": "#451a03",
        "violet": "#a78bfa",
        "violet_soft": "#2e1065",
        "pill_bg": "#131c2a",
        "dot_r": "#ff5f56",
        "dot_y": "#ffbd2e",
        "dot_g": "#27c93f",
        "glow_opacity": "0.22",
        "px_sky_top": "#100e22",
        "px_sky_bot": "#1e1a3a",
        "px_turf": "#10b981",
        "px_turf_hi": "#6ee7b7",
        "px_earth": "#17142b",
        "px_mtn": "#161430",
        "px_star": "#fde047",
        "px_jacket": "#1e293b",
        "px_hair": "#ffbe0b",
        "px_hair2": "#ff9f1c",
        "px_skin": "#ffd7ba",
        "px_legs": "#0f172a",
    },
    "light": {
        "bg": "#f1f5f9",
        "card": "#ffffff",
        "panel": "#f8fafc",
        "panel2": "#f1f5f9",
        "border": "#cbd5e1",
        "border_hi": "#94a3b8",
        "grid": "#e2e8f0",
        "text": "#0f172a",
        "text2": "#334155",
        "muted": "#64748b",
        "emerald": "#059669",
        "emerald_soft": "#d1fae5",
        "cyan": "#0284c7",
        "cyan_soft": "#e0f2fe",
        "amber": "#d97706",
        "amber_soft": "#fef3c7",
        "violet": "#7c3aed",
        "violet_soft": "#ede9fe",
        "pill_bg": "#f1f5f9",
        "dot_r": "#ff5f56",
        "dot_y": "#ffbd2e",
        "dot_g": "#27c93f",
        "glow_opacity": "0.14",
        "px_sky_top": "#e0f2fe",
        "px_sky_bot": "#f0f9ff",
        "px_turf": "#059669",
        "px_turf_hi": "#34d399",
        "px_earth": "#cbd5e1",
        "px_mtn": "#bae6fd",
        "px_star": "#0284c7",
        "px_jacket": "#0f172a",
        "px_hair": "#d97706",
        "px_hair2": "#b45309",
        "px_skin": "#fdba74",
        "px_legs": "#1e293b",
    },
}

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def px(x: float, y: float, w: float, h: float, c: str) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'


def build_hero(name: str, t: dict) -> str:
    title_grad = (
        '<stop offset="0%" stop-color="#f8fafc"/>'
        '<stop offset="60%" stop-color="#e0f2fe"/>'
        '<stop offset="100%" stop-color="#7dd3fc"/>'
        if name == "dark"
        else '<stop offset="0%" stop-color="#0f172a"/>'
        '<stop offset="65%" stop-color="#0c4a6e"/>'
        '<stop offset="100%" stop-color="#0284c7"/>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="320" viewBox="0 0 880 320" fill="none" role="img" aria-label="Mukesh T — Cloud, DevSecOps and Agentic AI Engineer">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="880" y2="320" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="55%" stop-color="{t['card']}"/>
      <stop offset="100%" stop-color="{t['panel']}"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="320" y2="0" gradientUnits="userSpaceOnUse">
      {title_grad}
    </linearGradient>
    <linearGradient id="arcAmberEmerald" x1="510" y1="145" x2="770" y2="145" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['amber']}"/>
      <stop offset="50%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
    <linearGradient id="arcAi" x1="510" y1="198" x2="640" y2="232" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <linearGradient id="topBeam" x1="0" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['emerald']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['cyan']}"/>
      <stop offset="56%" stop-color="{t['violet']}"/>
      <stop offset="82%" stop-color="{t['amber']}"/>
      <stop offset="100%" stop-color="{t['amber']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="glowCyan" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(650 140) scale(210 145)">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowViolet" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(640 245) scale(165 95)">
      <stop offset="0%" stop-color="{t['violet']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowAmber" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(505 135) scale(110 85)">
      <stop offset="0%" stop-color="{t['amber']}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{t['amber']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="bpGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{t['grid']}" stroke-width="1"/>
      <circle cx="0" cy="0" r="1" fill="{t['border_hi']}" opacity="0.55"/>
    </pattern>
    <clipPath id="cardClip"><rect x="1" y="1" width="878" height="318" rx="14"/></clipPath>
    <filter id="softGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes pulseRing {{ 0% {{ r: 6; opacity: 0.9; }} 100% {{ r: 24; opacity: 0; }} }}
      @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes dashFlow {{ to {{ stroke-dashoffset: -40; }} }}
      @keyframes sweep {{ 0% {{ transform: translateX(-420px); opacity: 0; }} 18% {{ opacity: 1; }} 82% {{ opacity: 1; }} 100% {{ transform: translateX(920px); opacity: 0; }} }}
      @keyframes spinSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes roleCycle1 {{ 0%, 28% {{ opacity: 1; transform: translateY(0); }} 33%, 95% {{ opacity: 0; transform: translateY(-5px); }} 100% {{ opacity: 1; transform: translateY(0); }} }}
      @keyframes roleCycle2 {{ 0%, 31% {{ opacity: 0; transform: translateY(5px); }} 35%, 61% {{ opacity: 1; transform: translateY(0); }} 66%, 100% {{ opacity: 0; transform: translateY(-5px); }} }}
      @keyframes roleCycle3 {{ 0%, 64% {{ opacity: 0; transform: translateY(5px); }} 68%, 94% {{ opacity: 1; transform: translateY(0); }} 100% {{ opacity: 0; transform: translateY(-5px); }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      .ring-a {{ animation: pulseRing 2.6s ease-out infinite; }}
      .ring-b {{ animation: pulseRing 2.6s ease-out 0.9s infinite; }}
      .ring-c {{ animation: pulseRing 2.6s ease-out 1.7s infinite; }}
      .live-dot {{ animation: pulseDot 1.8s ease-in-out infinite; }}
      .flow-line {{ stroke-dasharray: 5 5; animation: dashFlow 1.8s linear infinite; }}
      .flow-line-slow {{ stroke-dasharray: 4 6; animation: dashFlow 2.6s linear infinite; }}
      .beam {{ animation: sweep 5.5s ease-in-out infinite; }}
      .orbit {{ transform-origin: 640px 232px; animation: spinSlow 24s linear infinite; }}
      .role1 {{ animation: roleCycle1 9s ease-in-out infinite; }}
      .role2 {{ animation: roleCycle2 9s ease-in-out infinite; }}
      .role3 {{ animation: roleCycle3 9s ease-in-out infinite; }}
      .cursor {{ animation: blink 0.95s steps(1) infinite; }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="880" height="320" fill="url(#bgGrad)"/>
    <rect width="880" height="320" fill="url(#bpGrid)" opacity="0.68"/>
    <rect width="880" height="320" fill="url(#glowAmber)"/>
    <rect width="880" height="320" fill="url(#glowCyan)"/>
    <rect width="880" height="320" fill="url(#glowViolet)"/>

    <rect x="0" y="1" width="880" height="2" fill="{t['border']}" opacity="0.6"/>
    <rect class="beam" x="0" y="1" width="320" height="2.4" fill="url(#topBeam)"/>
    <line x1="432" y1="36" x2="432" y2="286" stroke="{t['border']}" stroke-width="1" stroke-dasharray="3 5" opacity="0.7"/>

    <!-- LEFT: Identity & Positioning (STRICTLY ANONYMIZED) -->
    <g transform="translate(38, 38)">
      <rect width="318" height="26" rx="13" fill="{t['pill_bg']}" stroke="{t['border_hi']}"/>
      <circle class="live-dot" cx="15" cy="13" r="4" fill="{t['emerald']}"/>
      <text x="26" y="17" class="mono" font-size="10.2" font-weight="600" letter-spacing="0.8" fill="{t['emerald']}">PROD ONLINE</text>
      <text x="112" y="17" class="mono" font-size="10" fill="{t['muted']}">·</text>
      <text x="123" y="17" class="mono" font-size="10" letter-spacing="0.5" fill="{t['text2']}">CLOUD · DEVSECOPS · AI</text>

      <text x="0" y="92" class="sans" font-size="52" font-weight="800" letter-spacing="-1.2" fill="url(#titleGrad)">MUKESH T</text>

      <rect x="0" y="110" width="376" height="30" rx="6" fill="{t['panel2']}" stroke="{t['border']}"/>
      <text x="12" y="129.5" class="mono" font-size="11.5" font-weight="700" fill="{t['cyan']}">&gt;</text>
      <g class="role1"><text x="26" y="129.5" class="mono" font-size="11.2" font-weight="500" fill="{t['text']}">Cloud, DevSecOps &amp; Agentic AI</text></g>
      <g class="role2"><text x="26" y="129.5" class="mono" font-size="11.2" font-weight="500" fill="{t['emerald']}">StratosOps IDP · K8s · GitOps</text></g>
      <g class="role3"><text x="26" y="129.5" class="mono" font-size="11.2" font-weight="500" fill="{t['violet']}">DevOps Agent · IAM &amp; MFA Audit</text></g>
      <rect class="cursor" x="288" y="119" width="6.5" height="12" rx="1" fill="{t['cyan']}"/>
      <circle cx="339" cy="125" r="2.6" fill="{t['cyan']}" opacity="0.95"/>
      <circle cx="349" cy="125" r="2.6" fill="{t['emerald']}" opacity="0.65"/>
      <circle cx="359" cy="125" r="2.6" fill="{t['violet']}" opacity="0.65"/>

      <text x="0" y="168" class="sans" font-size="13.5" fill="{t['text2']}">Designing fault-tolerant multi-region cloud infrastructure,</text>
      <text x="0" y="188" class="sans" font-size="13.5" fill="{t['text2']}">human-gated AI agents &amp; zero-trust security gates.</text>

      <g transform="translate(0, 212)">
        <rect width="136" height="27" rx="7" fill="{t['pill_bg']}" stroke="{t['border']}"/>
        <circle cx="13" cy="13.5" r="3" fill="{t['emerald']}"/>
        <text x="23" y="17.5" class="mono" font-size="10" fill="{t['text']}">DevOps · 10+ mos</text>

        <rect x="144" width="106" height="27" rx="7" fill="{t['pill_bg']}" stroke="{t['border']}"/>
        <circle cx="157" cy="13.5" r="3" fill="{t['cyan']}"/>
        <text x="167" y="17.5" class="mono" font-size="10" fill="{t['text']}">Chennai, IN</text>

        <rect x="258" width="118" height="27" rx="7" fill="{t['pill_bg']}" stroke="{t['border']}"/>
        <circle cx="271" cy="13.5" r="3" fill="{t['violet']}"/>
        <text x="281" y="17.5" class="mono" font-size="10" fill="{t['text']}">VIT Bhopal '26</text>
      </g>
    </g>

    <!-- RIGHT: Animated Multi-Region Cloud + DevOps Agent AI Topology -->
    <text x="462" y="48" class="mono" font-size="9.6" font-weight="600" letter-spacing="1.2" fill="{t['muted']}">MULTI-REGION DR · DEVOPS AGENT TOPOLOGY</text>
    <rect x="760" y="34" width="84" height="20" rx="10" fill="{t['emerald_soft']}" stroke="{t['emerald']}" stroke-width="0.9"/>
    <text x="802" y="47.5" text-anchor="middle" class="mono" font-size="9.2" font-weight="700" fill="{t['emerald']}">99.98% HA</text>

    <path d="M 526 122 Q 640 62 754 122" stroke="url(#arcAmberEmerald)" stroke-width="2" class="flow-line" fill="none"/>
    <path d="M 516 200 Q 536 234 606 232" stroke="url(#arcAi)" stroke-width="1.6" class="flow-line-slow" fill="none" opacity="0.9"/>
    <path d="M 674 232 Q 744 234 764 200" stroke="url(#arcAi)" stroke-width="1.6" class="flow-line-slow" fill="none" opacity="0.9"/>

    <rect x="593" y="75" width="94" height="19" rx="9.5" fill="{t['card']}" stroke="{t['border_hi']}"/>
    <text x="640" y="88" text-anchor="middle" class="mono" font-size="8.6" font-weight="600" fill="{t['cyan']}">ROUTE 53 · DR</text>

    <!-- Continuous loop packets (keyPoints avoids stray dot at 0,0!) -->
    <circle r="4" fill="{t['cyan']}" filter="url(#softGlow)">
      <animateMotion dur="2.9s" repeatCount="indefinite" path="M 526 122 Q 640 62 754 122"/>
    </circle>
    <circle r="3" fill="{t['amber']}" filter="url(#softGlow)">
      <animateMotion dur="2.9s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M 526 122 Q 640 62 754 122"/>
    </circle>
    <circle r="3.4" fill="{t['violet']}" filter="url(#softGlow)">
      <animateMotion dur="3.0s" repeatCount="indefinite" path="M 516 200 Q 536 234 606 232"/>
    </circle>
    <circle r="3.4" fill="{t['emerald']}" filter="url(#softGlow)">
      <animateMotion dur="3.0s" keyPoints="0.4;1;0;0.4" keyTimes="0;0.6;0.6;1" calcMode="linear" repeatCount="indefinite" path="M 674 232 Q 744 234 764 200"/>
    </circle>

    <!-- Primary Region -->
    <circle class="ring-a" cx="516" cy="128" r="10" stroke="{t['amber']}" stroke-width="1.4" fill="none"/>
    <circle cx="516" cy="128" r="18" fill="{t['amber_soft']}" stroke="{t['amber']}" stroke-width="1.6"/>
    <circle cx="516" cy="128" r="6" fill="{t['amber']}"/>
    <text x="516" y="160" text-anchor="middle" class="mono" font-size="10.2" font-weight="700" fill="{t['text']}">ap-south-1</text>
    <text x="516" y="173" text-anchor="middle" class="sans" font-size="9.5" fill="{t['muted']}">Primary · Multi-AZ</text>
    <g transform="translate(463, 181)">
      <rect width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="16" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['amber']}">WAF</text>
      <rect x="36" width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="52" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['text2']}">ECS</text>
      <rect x="72" width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="88" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['text2']}">RDS</text>
    </g>

    <!-- DR Region -->
    <circle class="ring-b" cx="764" cy="128" r="10" stroke="{t['emerald']}" stroke-width="1.4" fill="none"/>
    <circle cx="764" cy="128" r="18" fill="{t['emerald_soft']}" stroke="{t['emerald']}" stroke-width="1.6"/>
    <circle cx="764" cy="128" r="6" fill="{t['emerald']}"/>
    <text x="764" y="160" text-anchor="middle" class="mono" font-size="10.2" font-weight="700" fill="{t['text']}">ap-southeast-1</text>
    <text x="764" y="173" text-anchor="middle" class="sans" font-size="9.5" fill="{t['muted']}">DR · 2h RTO / 24h</text>
    <g transform="translate(711, 181)">
      <rect width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="16" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['emerald']}">EKS</text>
      <rect x="36" width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="52" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['text2']}">ALB</text>
      <rect x="72" width="32" height="16" rx="4" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-width="0.9"/><text x="88" y="11" text-anchor="middle" class="mono" font-size="8" fill="{t['text2']}">R53</text>
    </g>

    <!-- AI / DevOps Agent Core -->
    <g class="orbit">
      <circle cx="640" cy="232" r="32" stroke="{t['violet']}" stroke-width="1" stroke-dasharray="4 6" opacity="0.65" fill="none"/>
      <circle cx="640" cy="200" r="2.6" fill="{t['violet']}"/>
      <circle cx="672" cy="232" r="2.2" fill="{t['cyan']}"/>
    </g>
    <circle class="ring-c" cx="640" cy="232" r="10" stroke="{t['violet']}" stroke-width="1.3" fill="none"/>
    <circle cx="640" cy="232" r="20" fill="{t['violet_soft']}" stroke="{t['violet']}" stroke-width="1.6"/>
    <path d="M640 222 L642.8 229.2 L650 232 L642.8 234.8 L640 242 L637.2 234.8 L630 232 L637.2 229.2 Z" fill="{t['violet']}"/>
    <text x="640" y="268" text-anchor="middle" class="mono" font-size="10" font-weight="700" fill="{t['violet']}">DEVOPS AGENT CORE</text>
    <text x="640" y="281" text-anchor="middle" class="mono" font-size="8.6" fill="{t['muted']}">Bedrock · Gemini · Ollama · RAG</text>
  </g>
  <rect x="1" y="1" width="878" height="318" rx="14" stroke="{t['border_hi']}" stroke-width="1.2" fill="none"/>
</svg>'''


def build_pixel_runner(name: str, t: dict) -> str:
    # BIGGER, CRISP, STANDALONE 16-BIT PIXEL CI/CD RUNNER STRIP (880 x 110)
    gates = [
        (118, "CODE", t["amber"]),
        (244, "GITLEAKS", "#ef4444"),
        (372, "TRIVY", t["cyan"]),
        (500, "OWASP", t["amber"]),
        (628, "ARGO CD", t["violet"]),
        (742, "EKS/ECS", t["cyan"]),
    ]
    g_svg = "".join(
        f'<g class="gg" style="animation-delay:{i*1.15:.2f}s">'
        + px(gx - 5, 36, 10, 56, col)
        + px(gx - 9, 32, 18, 6, col)
        + f'<text x="{gx}" y="24" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{col}">{lbl}</text>'
        + '</g>'
        for i, (gx, lbl, col) in enumerate(gates)
    )
    # Taller, richer pixel engineer sprite with spiky hair + laptop!
    eng = (
        f'<g class="run"><g class="bob">'
        + px(0, 0, 16, 6, t["px_hair"])
        + px(-2, 4, 20, 4, t["px_hair2"])
        + px(2, 8, 12, 10, t["px_skin"])
        + px(9, 10, 4, 4, "#0f172a")
        + px(0, 18, 16, 16, t["px_jacket"])
        + px(4, 22, 8, 6, t["cyan"])
        + px(16, 20, 10, 8, "#f8fafc")
        + px(18, 22, 6, 4, t["emerald"])
        + px(2, 34, 5, 10, t["px_legs"])
        + px(9, 34, 5, 10, t["px_legs"])
        + '</g></g>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="110" viewBox="0 0 880 110" fill="none" role="img" aria-label="Animated 16-bit Pixel CI/CD Runner">
  <defs>
    <linearGradient id="pxBg" x1="0" y1="0" x2="0" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['px_sky_top']}"/>
      <stop offset="100%" stop-color="{t['px_sky_bot']}"/>
    </linearGradient>
    <clipPath id="prClip"><rect x="1" y="1" width="878" height="108" rx="12"/></clipPath>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes runAcross {{ 0% {{ transform: translateX(20px); }} 100% {{ transform: translateX(808px); }} }}
      @keyframes bob {{ 0%, 100% {{ transform: translateY(48px); }} 50% {{ transform: translateY(43px); }} }}
      @keyframes gg {{ 0%, 75%, 100% {{ opacity: 0.62; }} 12%, 24% {{ opacity: 1; }} }}
      @keyframes tw {{ 0%, 100% {{ opacity: 0.9; }} 50% {{ opacity: 0.25; }} }}
      @keyframes cld {{ from {{ transform: translateX(-60px); }} to {{ transform: translateX(920px); }} }}
      .run {{ animation: runAcross 8.6s linear infinite; }}
      .bob {{ animation: bob 0.36s steps(2) infinite; }}
      .gg {{ animation: gg 8.6s ease-in-out infinite; }}
      .tw {{ animation: tw 2.4s ease-in-out infinite; }}
      .cld {{ animation: cld 26s linear infinite; }}
    </style>
  </defs>

  <g clip-path="url(#prClip)" shape-rendering="crispEdges">
    <rect width="880" height="110" fill="url(#pxBg)"/>
    <!-- Subtle pixel mountain silhouettes -->
    <polygon points="0,92 80,46 160,92" fill="{t['px_mtn']}" opacity="0.7"/>
    <polygon points="180,92 280,42 380,92" fill="{t['px_mtn']}" opacity="0.55"/>
    <polygon points="480,92 590,40 700,92" fill="{t['px_mtn']}" opacity="0.65"/>
    <polygon points="680,92 780,50 880,92" fill="{t['px_mtn']}" opacity="0.55"/>

    <!-- Twinkling pixel stars -->
    <g class="tw">{px(46, 16, 4, 4, t["px_star"])}{px(292, 14, 3, 3, t["cyan"])}{px(566, 18, 4, 4, t["px_star"])}{px(714, 14, 3, 3, t["emerald"])}</g>
    <!-- Drifting tiny pixel cloud -->
    <g class="cld" opacity="0.22">{px(40, 24, 42, 8, "#ffffff")}{px(50, 18, 22, 6, "#ffffff")}</g>

    <!-- Security & Delivery Checkpoint Gates -->
    {g_svg}

    <!-- Final MFA Flag Finish Line -->
    <g>
      {px(826, 34, 10, 58, t["emerald"])}
      {px(826, 34, 34, 18, t["emerald"])}
      {px(832, 39, 22, 8, "#ffffff")}
      <text x="843" y="24" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['emerald']}">MFA ✓</text>
    </g>

    <!-- Ground turf & earth -->
    {px(0, 92, 880, 7, t["px_turf"])}
    {px(0, 92, 880, 2, t["px_turf_hi"])}
    {px(0, 99, 880, 11, t["px_earth"])}

    <!-- Walking Cloud Engineer -->
    {eng}
  </g>
  <rect x="1" y="1" width="878" height="108" rx="12" stroke="{t['border_hi']}" stroke-width="1.2" fill="none"/>
</svg>'''


def build_pipeline(name: str, t: dict) -> str:
    stages = [
        ("CODE", "Git / PR", t["cyan"], 0.0),
        ("GITLEAKS", "Secrets", t["amber"], 0.52),
        ("TRIVY", "CVE Scan", t["amber"], 1.04),
        ("OWASP", "DAST/Dep", t["amber"], 1.56),
        ("ECR", "Registry", t["cyan"], 2.08),
        ("ARGO CD", "GitOps", t["emerald"], 2.60),
        ("EKS / ECS", "Runtime", t["emerald"], 3.12),
        ("AI OPS", "Loki+LLM", t["violet"], 3.64),
    ]
    xs = [64, 171, 278, 385, 492, 599, 706, 813]
    nodes_svg = []
    for (title, sub, col, delay), cx in zip(stages, xs):
        nodes_svg.append(f'''
      <g>
        <line x1="{cx}" y1="90" x2="{cx}" y2="103" stroke="{col}" stroke-width="1.3" opacity="0.65"/>
        <rect x="{cx - 43}" y="50" width="86" height="40" rx="8" fill="{t['panel2']}" stroke="{t['border_hi']}" stroke-width="1.2"/>
        <rect class="stage-glow" x="{cx - 43}" y="50" width="86" height="40" rx="8" fill="none" stroke="{col}" stroke-width="1.7" style="animation-delay:{delay:.2f}s"/>
        <circle cx="{cx - 30}" cy="64" r="2.8" fill="{col}"/>
        <text x="{cx + 4}" y="67.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{t['text']}">{escape(title)}</text>
        <text x="{cx}" y="81.5" text-anchor="middle" class="mono" font-size="8.2" fill="{t['muted']}">{escape(sub)}</text>
        <circle cx="{cx}" cy="103" r="3" fill="{t['card']}" stroke="{col}" stroke-width="1.3"/>
      </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="162" viewBox="0 0 880 162" fill="none" role="img" aria-label="DevSecOps and AI Delivery Pipeline">
  <defs>
    <linearGradient id="railGrad" x1="64" y1="103" x2="813" y2="103" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="35%" stop-color="{t['amber']}"/>
      <stop offset="70%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <filter id="glow2" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes gateLit {{ 0%, 82%, 100% {{ opacity: 0.14; }} 12%, 22% {{ opacity: 1; }} }}
      @keyframes liveBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes dashMove {{ to {{ stroke-dashoffset: -24; }} }}
      .stage-glow {{ animation: gateLit 4.2s ease-in-out infinite; }}
      .live-led {{ animation: liveBlink 1.5s ease-in-out infinite; }}
      .bus-dash {{ stroke-dasharray: 4 4; animation: dashMove 1.4s linear infinite; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="879" height="161" rx="12" fill="{t['card']}" stroke="{t['border_hi']}" stroke-width="1"/>
  <circle class="live-led" cx="20" cy="24" r="3.6" fill="{t['emerald']}"/>
  <text x="31" y="27.5" class="mono" font-size="10.2" font-weight="700" letter-spacing="1.1" fill="{t['text']}">DEVSECOPS × AGENTIC AI DELIVERY PIPELINE</text>
  <text x="860" y="27.5" text-anchor="end" class="mono" font-size="9.2" fill="{t['emerald']}">IAM AUDIT: ZERO UNPROTECTED USERS · 0 CRITICAL</text>
  <line x1="16" y1="39" x2="864" y2="39" stroke="{t['border']}" stroke-width="1"/>

  <line x1="64" y1="103" x2="813" y2="103" stroke="{t['border_hi']}" stroke-width="2.4"/>
  <line x1="64" y1="103" x2="813" y2="103" stroke="url(#railGrad)" stroke-width="1.8" class="bus-dash" opacity="0.9"/>

  {''.join(nodes_svg)}

  <circle r="4.8" fill="{t['cyan']}" filter="url(#glow2)"><animateMotion dur="4.2s" repeatCount="indefinite" path="M 64 103 L 813 103"/></circle>
  <circle r="3.6" fill="{t['emerald']}" filter="url(#glow2)"><animateMotion dur="4.2s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M 64 103 L 813 103"/></circle>

  <rect x="16" y="121" width="848" height="27" rx="7" fill="{t['panel2']}" stroke="{t['border']}" stroke-width="0.9"/>
  <text x="28" y="138" class="mono" font-size="9.2" fill="{t['emerald']}">● iam-mfa:</text>
  <text x="98" y="138" class="mono" font-size="9.2" fill="{t['text2']}">hardened</text>
  <text x="166" y="138" class="mono" font-size="9.2" fill="{t['amber']}">● trivy/zap:</text>
  <text x="242" y="138" class="mono" font-size="9.2" fill="{t['text2']}">clean</text>
  <text x="294" y="138" class="mono" font-size="9.2" fill="{t['cyan']}">● argocd:</text>
  <text x="352" y="138" class="mono" font-size="9.2" fill="{t['text2']}">healthy</text>
  <text x="416" y="138" class="mono" font-size="9.2" fill="{t['violet']}">● devops-agent:</text>
  <text x="514" y="138" class="mono" font-size="9.2" fill="{t['text2']}">28-FSM</text>
  <text x="572" y="138" class="mono" font-size="9.2" fill="{t['emerald']}">● promtail-loki:</text>
  <text x="676" y="138" class="mono" font-size="9.2" fill="{t['text2']}">streaming</text>
  <text x="852" y="138" text-anchor="end" class="mono" font-size="9.2" fill="{t['amber']}">finops: $256 saved</text>
</svg>'''


def build_bento_core(name: str, t: dict) -> str:
    # ROLE-ONLY EXPERIENCE.LOG (ZERO COMPANY NAMES!)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="272" viewBox="0 0 880 272" fill="none" role="img" aria-label="Experience, IAM Audit, Certifications and Achievements">
  <defs>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes pulseC {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
      .cur {{ animation: blink 1s steps(1) infinite; }}
      .dot-now {{ animation: pulseC 1.8s ease-in-out infinite; }}
    </style>
  </defs>

  <!-- LEFT: experience.log Terminal (Role-Only, Zero Company Names) -->
  <rect x="0.5" y="0.5" width="513" height="271" rx="12" fill="{t['card']}" stroke="{t['border_hi']}" stroke-width="1"/>
  <path d="M 0.5 12.5 A 12 12 0 0 1 12.5 0.5 L 501.5 0.5 A 12 12 0 0 1 513.5 12.5 L 513.5 34 L 0.5 34 Z" fill="{t['panel']}"/>
  <line x1="0.5" y1="34" x2="513.5" y2="34" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="20" cy="17.5" r="5" fill="{t['dot_r']}" opacity="0.88"/>
  <circle cx="37" cy="17.5" r="5" fill="{t['dot_y']}" opacity="0.88"/>
  <circle cx="54" cy="17.5" r="5" fill="{t['dot_g']}" opacity="0.88"/>
  <text x="256" y="21" text-anchor="middle" class="mono" font-size="10.2" fill="{t['muted']}">mukesh@cloud-ops: ~/experience-and-audit.log</text>

  <text x="20" y="59" class="mono" font-size="10.5" font-weight="600" fill="{t['emerald']}">$</text>
  <text x="32" y="59" class="mono" font-size="10.5" fill="{t['text2']}">cat experience.log --role-only</text>
  <rect class="cur" x="220" y="49" width="6.5" height="11.5" rx="1" fill="{t['cyan']}"/>

  <line x1="29" y1="84" x2="29" y2="220" stroke="{t['border_hi']}" stroke-width="1.3" stroke-dasharray="3 3"/>

  <!-- Item 1: Full-Time DevOps Role -->
  <circle class="dot-now" cx="29" cy="86" r="5" fill="{t['emerald']}"/>
  <text x="46" y="89" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">DevOps Engineer</text>
  <rect x="166" y="76" width="68" height="18" rx="4" fill="{t['emerald_soft']}" stroke="{t['emerald']}" stroke-width="0.7"/>
  <text x="200" y="88" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="{t['emerald']}">FULL-TIME</text>
  <text x="494" y="88" text-anchor="end" class="mono" font-size="9.5" fill="{t['muted']}">10+ mos · Present</text>
  <text x="46" y="106" class="mono" font-size="10" fill="{t['cyan']}">Multi-Region AWS DR · DevSecOps · Agentic AI · IAM Audit</text>
  <text x="46" y="122" class="sans" font-size="10.6" fill="{t['text2']}">Built StratosOps IDP, DevOps Agent, RBQM AI &amp; full AWS IAM/MFA hardening</text>

  <!-- Item 2: Freelance DevOps Role -->
  <circle cx="29" cy="152" r="4.5" fill="{t['amber']}"/>
  <text x="46" y="155" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">Freelance DevOps Engineer</text>
  <rect x="234" y="142" width="68" height="18" rx="4" fill="{t['amber_soft']}" stroke="{t['amber']}" stroke-width="0.7"/>
  <text x="268" y="154" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="{t['amber']}">CONTRACT</text>
  <text x="494" y="154" text-anchor="end" class="mono" font-size="9.5" fill="{t['muted']}">6 mos · 2025–26</text>
  <text x="46" y="172" class="mono" font-size="10" fill="{t['amber']}">Healthcare AI OCR · AWS ECS · Terraform</text>
  <text x="46" y="188" class="sans" font-size="10.6" fill="{t['text2']}">Containerized Textract + Bedrock pipeline cutting PDF time 30m → 30s (98%)</text>

  <!-- Item 3: Education -->
  <circle cx="29" cy="218" r="4.5" fill="{t['violet']}"/>
  <text x="46" y="221" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">VIT Bhopal</text>
  <rect x="130" y="208" width="64" height="18" rx="4" fill="{t['violet_soft']}" stroke="{t['violet']}" stroke-width="0.7"/>
  <text x="162" y="220" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="{t['violet']}">8.7 CGPA</text>
  <text x="494" y="220" text-anchor="end" class="mono" font-size="9.5" fill="{t['muted']}">2022 – 2026</text>
  <text x="46" y="238" class="sans" font-size="10.6" fill="{t['text2']}">B.Tech CSE — Cybersecurity &amp; Digital Forensics</text>

  <!-- RIGHT: Certifications & Honors -->
  <g transform="translate(530, 0)">
    <rect x="0.5" y="0.5" width="349" height="271" rx="12" fill="{t['card']}" stroke="{t['border_hi']}" stroke-width="1"/>
    <text x="18" y="26" class="mono" font-size="10.2" font-weight="700" letter-spacing="1.0" fill="{t['text']}">CERTIFICATIONS &amp; HONORS</text>
    <text x="331" y="26" text-anchor="end" class="mono" font-size="9.2" fill="{t['cyan']}">CREDLY</text>
    <line x1="16" y1="36" x2="333" y2="36" stroke="{t['border']}" stroke-width="1"/>

    <g transform="translate(16, 48)">
      <rect width="152" height="52" rx="8" fill="{t['panel2']}" stroke="{t['border']}"/>
      <rect x="0" y="8" width="3" height="36" rx="1.5" fill="{t['cyan']}"/>
      <text x="12" y="23" class="mono" font-size="11.2" font-weight="700" fill="{t['cyan']}">AZ-104</text>
      <text x="12" y="39" class="sans" font-size="10.2" fill="{t['text2']}">Azure Administrator</text>

      <rect x="164" width="153" height="52" rx="8" fill="{t['panel2']}" stroke="{t['border']}"/>
      <rect x="164" y="8" width="3" height="36" rx="1.5" fill="{t['amber']}"/>
      <text x="176" y="23" class="mono" font-size="11.2" font-weight="700" fill="{t['amber']}">OCI PRO</text>
      <text x="176" y="39" class="sans" font-size="10.2" fill="{t['text2']}">Architect &amp; DevOps</text>

      <rect y="62" width="152" height="52" rx="8" fill="{t['panel2']}" stroke="{t['border']}"/>
      <rect x="0" y="70" width="3" height="36" rx="1.5" fill="{t['violet']}"/>
      <text x="12" y="85" class="mono" font-size="11.2" font-weight="700" fill="{t['violet']}">SC-900 · AZ-900</text>
      <text x="12" y="101" class="sans" font-size="10.2" fill="{t['text2']}">Security &amp; Cloud</text>

      <rect x="164" y="62" width="153" height="52" rx="8" fill="{t['panel2']}" stroke="{t['border']}"/>
      <rect x="164" y="70" width="3" height="36" rx="1.5" fill="{t['emerald']}"/>
      <text x="176" y="85" class="mono" font-size="11.2" font-weight="700" fill="{t['emerald']}">AWS CCP</text>
      <text x="176" y="101" class="sans" font-size="10.2" fill="{t['text2']}">Cloud Practitioner</text>
    </g>

    <line x1="16" y1="176" x2="333" y2="176" stroke="{t['border']}" stroke-width="1"/>
    <g transform="translate(18, 194)">
      <circle cx="4" cy="-3" r="2.8" fill="{t['amber']}"/>
      <text x="14" y="1" class="mono" font-size="9.5" font-weight="700" fill="{t['text']}">#259 Global</text>
      <text x="106" y="1" class="sans" font-size="10.2" fill="{t['text2']}">TCS CodeVita Season 13</text>

      <circle cx="4" cy="17" r="2.8" fill="{t['emerald']}"/>
      <text x="14" y="21" class="mono" font-size="9.5" font-weight="700" fill="{t['text']}">Top 10 / 600</text>
      <text x="106" y="21" class="sans" font-size="10.2" fill="{t['text2']}">Operation Trinetra Cybersec</text>

      <circle cx="4" cy="37" r="2.8" fill="{t['cyan']}"/>
      <text x="14" y="41" class="mono" font-size="9.5" font-weight="700" fill="{t['text']}">Top 25 / 3.5k+</text>
      <text x="106" y="41" class="sans" font-size="10.2" fill="{t['text2']}">aOS Buildathon (RWA)</text>

      <circle cx="4" cy="56" r="2.8" fill="{t['violet']}"/>
      <text x="14" y="59.5" class="mono" font-size="9.1" font-weight="700" fill="{t['violet']}">Guinness Record</text>
      <text x="115" y="59.5" class="sans" font-size="10" fill="{t['muted']}">104,708-cup mosaic</text>
    </g>
  </g>
</svg>'''


def build_project_card(
    name: str, t: dict, tag: str, title: str, desc1: str, desc2: str,
    badge: str, stack: str, accent: str, soft: str, icon_svg: str,
) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="432" height="156" viewBox="0 0 432 156" fill="none" role="img" aria-label="{escape(title)}">
  <defs>
    <radialGradient id="cg" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(382 32) scale(120 80)">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{t['glow_opacity']}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes rot {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes pDot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes floatY {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-2.5px); }} }}
      .spin {{ transform-origin: 20px 20px; animation: rot 9s linear infinite; }}
      .p-dot {{ animation: pDot 1.9s ease-in-out infinite; }}
      .flt {{ animation: floatY 3.2s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="431" height="155" rx="12" fill="{t['card']}" stroke="{t['border_hi']}" stroke-width="1"/>
  <rect x="1" y="1" width="430" height="154" rx="11" fill="url(#cg)"/>
  <rect x="18" y="0.5" width="60" height="2.6" rx="1.3" fill="{accent}"/>

  <g transform="translate(372, 16)">
    <rect width="40" height="40" rx="10" fill="{soft}" stroke="{accent}" stroke-width="1" opacity="0.95"/>
    {icon_svg}
  </g>

  <text x="20" y="29" class="mono" font-size="9.4" font-weight="700" letter-spacing="0.9" fill="{accent}">● {escape(tag)}</text>
  <text x="20" y="56" class="sans" font-size="18.5" font-weight="800" letter-spacing="-0.3" fill="{t['text']}">{escape(title)}</text>
  <text x="20" y="80" class="sans" font-size="11.4" fill="{t['text2']}">{escape(desc1)}</text>
  <text x="20" y="97" class="sans" font-size="11.4" fill="{t['text2']}">{escape(desc2)}</text>

  <line x1="20" y1="114" x2="412" y2="114" stroke="{t['border']}" stroke-width="1"/>
  <text x="20" y="137" class="mono" font-size="9.4" fill="{t['muted']}">{escape(stack)}</text>
  <rect x="306" y="122" width="106" height="22" rx="11" fill="{soft}" stroke="{accent}" stroke-width="0.9"/>
  <text x="359" y="136.5" text-anchor="middle" class="mono" font-size="9.1" font-weight="700" fill="{accent}">{escape(badge)}</text>
</svg>'''


def build_stack_footer(name: str, t: dict) -> str:
    rows = [
        ("CLOUD", t["amber"], ["AWS (EKS · ECS · WAF · RDS)", "Lambda · Route 53", "Azure", "OCI", "GCP"]),
        ("DEVOPS & IAC", t["cyan"], ["Docker", "Kubernetes", "Helm", "Terraform", "Ansible", "Argo CD", "Jenkins", "GitHub Actions"]),
        ("SEC & OBS", t["emerald"], ["IAM / MFA", "Trivy", "Gitleaks", "OWASP ZAP", "Prometheus", "Grafana", "Loki", "CloudWatch"]),
        ("AI & CODE", t["violet"], ["Bedrock", "Gemini", "Ollama", "ChromaDB", "Textract", "YOLOv8", "FastAPI", "Python", "Go", "Bash"]),
    ]
    row_svg = []
    y = 48
    for label, col, items in rows:
        row_svg.append(f'<text x="20" y="{y + 15}" class="mono" font-size="9.6" font-weight="700" letter-spacing="0.8" fill="{col}">{escape(label)}</text>')
        px_x = 132
        for item in items:
            w = max(46, int(len(item) * 6.2 + 16))
            row_svg.append(
                f'<rect x="{px_x}" y="{y}" width="{w}" height="22" rx="6" fill="{t["panel2"]}" stroke="{t["border_hi"]}" stroke-width="0.9"/>'
                f'<text x="{px_x + w/2:.1f}" y="{y + 14.5}" text-anchor="middle" class="mono" font-size="9.2" fill="{t["text"]}">{escape(item)}</text>'
            )
            px_x += w + 7
        y += 33

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="206" viewBox="0 0 880 206" fill="none" role="img" aria-label="Cloud, DevOps, Security and AI Tech Stack">
  <defs>
    <linearGradient id="horizon" x1="0" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['amber']}" stop-opacity="0"/>
      <stop offset="28%" stop-color="{t['cyan']}"/>
      <stop offset="56%" stop-color="{t['emerald']}"/>
      <stop offset="80%" stop-color="{t['violet']}"/>
      <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes waveGlow {{ 0%, 100% {{ opacity: 0.65; }} 50% {{ opacity: 1; }} }}
      @keyframes glide {{ 0% {{ transform: translateX(-20px); }} 100% {{ transform: translateX(890px); }} }}
      .hg {{ animation: waveGlow 3.2s ease-in-out infinite; }}
      .gp {{ animation: glide 4.8s linear infinite; }}
    </style>
    <clipPath id="sc"><rect x="0.5" y="0.5" width="879" height="205" rx="12"/></clipPath>
  </defs>

  <g clip-path="url(#sc)">
    <rect x="0.5" y="0.5" width="879" height="205" rx="12" fill="{t['card']}" stroke="{t['border_hi']}" stroke-width="1"/>
    <text x="20" y="27" class="mono" font-size="10.2" font-weight="700" letter-spacing="1.0" fill="{t['text']}">INFRASTRUCTURE &amp; AI STACK</text>
    <text x="860" y="27" text-anchor="end" class="mono" font-size="9.2" fill="{t['muted']}">MULTI-CLOUD · ZERO-TRUST · AGENTIC AI</text>
    <line x1="16" y1="36" x2="864" y2="36" stroke="{t['border']}" stroke-width="1"/>

    {''.join(row_svg)}

    <line x1="0" y1="184" x2="880" y2="184" stroke="url(#horizon)" stroke-width="1.6" class="hg"/>
    <rect class="gp" x="0" y="182.5" width="68" height="3" rx="1.5" fill="{t['cyan']}" opacity="0.85"/>
    <text x="440" y="198.5" text-anchor="middle" class="mono" font-size="8.8" letter-spacing="1.4" fill="{t['muted']}">MUKESH T · CLOUD, DEVSECOPS &amp; AGENTIC AI · 2026</text>
  </g>
</svg>'''


def main():
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()

    for name, t in THEMES.items():
        (OUT_DIR / f"hero-{name}.svg").write_text(build_hero(name, t), encoding="utf-8")
        (OUT_DIR / f"pixel-runner-{name}.svg").write_text(build_pixel_runner(name, t), encoding="utf-8")
        (OUT_DIR / f"pipeline-{name}.svg").write_text(build_pipeline(name, t), encoding="utf-8")
        (OUT_DIR / f"bento-core-{name}.svg").write_text(build_bento_core(name, t), encoding="utf-8")
        (OUT_DIR / f"stack-footer-{name}.svg").write_text(build_stack_footer(name, t), encoding="utf-8")

        (OUT_DIR / f"card-stratosops-{name}.svg").write_text(
            build_project_card(
                name, t,
                "PLATFORM · 21-STEP BOOTSTRAP",
                "STRATOSOPS IDP",
                "Self-service AWS bootstrapper, Blast Radius S3-state teardown,",
                "Cert Spectrum SSL vault, Loki logs & Entra ID RBAC.",
                "97% faster ↗",
                "FastAPI · React · Terraform",
                t["amber"], t["amber_soft"],
                f'<rect x="9" y="11" width="22" height="18" rx="3" stroke="{t["amber"]}" stroke-width="1.6"/>'
                f'<path d="M13 17l4 3-4 3" stroke="{t["amber"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<line class="p-dot" x1="20" y1="23" x2="26" y2="23" stroke="{t["amber"]}" stroke-width="1.8" stroke-linecap="round"/>',
            ),
            encoding="utf-8",
        )
        (OUT_DIR / f"card-agent-{name}.svg").write_text(
            build_project_card(
                name, t,
                "AGENTIC AI · DUAL-AGENT",
                "DEVOPS AGENT",
                "Infra Agent (Bedrock/Gemini/Ollama) + STS-gated Deploy Agent.",
                "82 files, 92k LOC, 93 APIs, 32 tools, 28-FSM & 7-layer guardrails.",
                "663 tests ↗",
                "Bedrock · TF · 28-State FSM",
                t["cyan"], t["cyan_soft"],
                f'<circle class="spin" cx="20" cy="20" r="10" stroke="{t["cyan"]}" stroke-width="1.6" stroke-dasharray="14 6"/>'
                f'<circle cx="20" cy="20" r="3.4" fill="{t["cyan"]}"/>',
            ),
            encoding="utf-8",
        )
        (OUT_DIR / f"card-rbqm-{name}.svg").write_text(
            build_project_card(
                name, t,
                "ENTERPRISE AI · RAG + SQL",
                "RBQM DASHBOARD",
                "26 CDISC SDTM datasets (59.7k rows), composite risk & DCI engine,",
                "Bedrock Claude 3 + ChromaDB RAG + LangChain SQL Agent.",
                "59.7k rows ↗",
                "Bedrock · ChromaDB · RDS",
                t["violet"], t["violet_soft"],
                f'<g class="flt"><path d="M20 9l2.6 7.4L30 19l-7.4 2.6L20 29l-2.6-7.4L10 19l7.4-2.6L20 9z" fill="{t["violet"]}"/></g>'
                f'<circle class="p-dot" cx="30" cy="11" r="2" fill="{t["cyan"]}"/>',
            ),
            encoding="utf-8",
        )
        (OUT_DIR / f"card-zerotrust-{name}.svg").write_text(
            build_project_card(
                name, t,
                "SECURITY · ZERO-TRUST",
                "ZEROTRUST CHAT",
                "Continuous authentication, device-fingerprint risk engine,",
                "rate limiting & encrypted real-time WebSocket defense.",
                "Top 10/600 ↗",
                "Node.js · PostgreSQL · ZTA",
                t["emerald"], t["emerald_soft"],
                f'<path d="M20 9l9 4v6c0 5.5-3.8 9.7-9 11-5.2-1.3-9-5.5-9-11v-6l9-4z" stroke="{t["emerald"]}" stroke-width="1.6" stroke-linejoin="round"/>'
                f'<circle class="p-dot" cx="20" cy="20" r="3" fill="{t["emerald"]}"/>',
            ),
            encoding="utf-8",
        )

    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} SVG files in {OUT_DIR}")


if __name__ == "__main__":
    main()
