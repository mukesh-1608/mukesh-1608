from pathlib import Path
from html import escape

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

F_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
F_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#090d12",
        "card": "#0e1520",
        "card_alt": "#0d1720",
        "grid": "#121a24",
        "line": "#1e2a38",
        "line_hi": "#2a3b4e",
        "text": "#f8fafc",
        "text2": "#9fb0c4",
        "muted": "#64748b",
        "emerald": "#10b981",
        "emerald_bg": "#062b22",
        "cyan": "#38bdf8",
        "cyan_bg": "#082738",
        "amber": "#f59e0b",
        "amber_bg": "#331e05",
        "violet": "#a78bfa",
        "violet_bg": "#1e1438",
        "r53_stroke": "#64748b",
        "shimmer": "#ffffff",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f8fafc",
        "card_alt": "#f1f5f9",
        "grid": "#eef2f6",
        "line": "#e2e8f0",
        "line_hi": "#cbd5e1",
        "text": "#0f172a",
        "text2": "#475569",
        "muted": "#64748b",
        "emerald": "#059669",
        "emerald_bg": "#d1fae5",
        "cyan": "#0284c7",
        "cyan_bg": "#e0f2fe",
        "amber": "#d97706",
        "amber_bg": "#fef3c7",
        "violet": "#7c3aed",
        "violet_bg": "#ede9fe",
        "r53_stroke": "#94a3b8",
        "shimmer": "#0284c7",
    },
}


# ---------------------------------------------------------------
# 1. INTRO — PURE-CSS TYPEWRITING "Hi, I'm Mukesh T" (880 x 118)
#    Uses CSS overflow/width animation (no SMIL <clipPath>!)
# ---------------------------------------------------------------
def build_intro(t: dict) -> str:
    # Draw crisp stepping curtain rect covering the text and sliding smoothly right!
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="118" viewBox="0 0 880 118" fill="none" role="img" aria-label="Hi, I'm Mukesh T">
  <defs>
    <clipPath id="ic"><rect x="0.5" y="0.5" width="879" height="117" rx="12"/></clipPath>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}
      @keyframes revealCurtain {{
        0%   {{ transform: translateX(0px); }}
        36%  {{ transform: translateX(308px); }}
        100% {{ transform: translateX(308px); }}
      }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes s1 {{ 0%, 28% {{ opacity: 1; transform: translateY(0); }} 33%, 95% {{ opacity: 0; transform: translateY(-4px); }} 100% {{ opacity: 1; transform: translateY(0); }} }}
      @keyframes s2 {{ 0%, 31% {{ opacity: 0; transform: translateY(4px); }} 35%, 61% {{ opacity: 1; transform: translateY(0); }} 66%, 100% {{ opacity: 0; transform: translateY(-4px); }} }}
      @keyframes s3 {{ 0%, 64% {{ opacity: 0; transform: translateY(4px); }} 68%, 94% {{ opacity: 1; transform: translateY(0); }} 100% {{ opacity: 0; transform: translateY(-4px); }} }}
      .curtain {{ animation: revealCurtain 4.6s steps(17, end) infinite; }}
      .cur-bl  {{ animation: blink 0.78s steps(1) infinite; }}
      .ld {{ animation: led 1.8s ease-in-out infinite; }}
      .r1 {{ animation: s1 9s ease-in-out infinite; }}
      .r2 {{ animation: s2 9s ease-in-out infinite; }}
      .r3 {{ animation: s3 9s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#ic)">
    <rect width="880" height="118" fill="{t['bg']}"/>
    <rect x="34" y="0" width="96" height="2.4" rx="1.2" fill="{t['emerald']}"/>

    <!-- Base heading text -->
    <text x="34" y="59" class="sans" font-size="38" font-weight="800" letter-spacing="-1.0" fill="{t['text']}">Hi, I'm Mukesh T</text>
    <!-- Pure-CSS sliding curtain + attached blinking cursor (100% GitHub camo safe!) -->
    <g class="curtain">
      <rect x="34" y="18" width="320" height="52" fill="{t['bg']}"/>
      <rect class="cur-bl" x="34" y="26" width="3.5" height="36" rx="1.5" fill="{t['cyan']}"/>
    </g>

    <!-- Status chip right -->
    <rect x="676" y="31" width="170" height="26" rx="13" fill="{t['card']}" stroke="{t['line_hi']}"/>
    <circle class="ld" cx="692" cy="44" r="3.6" fill="{t['emerald']}"/>
    <text x="703" y="47.5" class="mono" font-size="9.2" font-weight="600" fill="{t['text2']}">CHENNAI, IN · OPEN</text>

    <!-- Rotating 3-line focus subtitle -->
    <text x="34" y="92" class="mono" font-size="12.2" font-weight="700" fill="{t['cyan']}">&gt;</text>
    <g class="r1"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['text2']}">Cloud &amp; Multi-Region DR Engineer  ·  AWS, Azure &amp; OCI</text></g>
    <g class="r2"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['emerald']}">DevSecOps Pipelines, Kubernetes &amp; IAM Hardening</text></g>
    <g class="r3"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['violet']}">Agentic &amp; Applied AI  ·  Bedrock, Gemini &amp; RAG</text></g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="117" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 2. LIVE 12s DR FAILOVER SIMULATION (880 x 316) — KEPT INTACT
# ---------------------------------------------------------------
def build_dr_failover(t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="316" viewBox="0 0 880 316" fill="none" role="img" aria-label="Live 12-Second Multi-Region DR Failover Simulation">
  <defs>
    <pattern id="fg" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <filter id="fgw" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="dc"><rect x="0.5" y="0.5" width="879" height="315" rx="12"/></clipPath>
    <style>
      .mono {{ font-family: {F_MONO}; }}
      @keyframes pState {{
        0%, 24%   {{ stroke: {t['emerald']}; fill: {t['emerald_bg']}; }}
        28%, 63%  {{ stroke: {t['amber']};   fill: {t['amber_bg']}; }}
        69%, 100% {{ stroke: {t['emerald']}; fill: {t['emerald_bg']}; }}
      }}
      @keyframes pLblOk  {{ 0%,24%{{opacity:1}} 27%,64%{{opacity:0}} 69%,100%{{opacity:1}} }}
      @keyframes pLblDeg {{ 0%,24%{{opacity:0}} 27%,64%{{opacity:1}} 69%,100%{{opacity:0}} }}
      @keyframes pRoute  {{ 0%,25%{{opacity:1}} 28%,64%{{opacity:0.16}} 69%,100%{{opacity:1}} }}
      @keyframes dRoute  {{ 0%,25%{{opacity:0.18}} 28%,66%{{opacity:1}} 70%,100%{{opacity:0.18}} }}
      @keyframes dBoxAnim {{
        0%, 25%   {{ stroke: {t['cyan']}; fill: {t['card_alt']}; }}
        28%, 66%  {{ stroke: {t['emerald']}; fill: {t['emerald_bg']}; }}
        70%, 100% {{ stroke: {t['cyan']}; fill: {t['card_alt']}; }}
      }}
      @keyframes dStd {{ 0%,25%{{opacity:1}} 28%,66%{{opacity:0}} 70%,100%{{opacity:1}} }}
      @keyframes dAct {{ 0%,25%{{opacity:0}} 28%,66%{{opacity:1}} 70%,100%{{opacity:0}} }}
      @keyframes log1 {{ 0%,24%{{opacity:1}} 27%,100%{{opacity:0}} }}
      @keyframes log2 {{ 0%,25%{{opacity:0}} 28%,63%{{opacity:1}} 67%,100%{{opacity:0}} }}
      @keyframes log3 {{ 0%,64%{{opacity:0}} 68%,100%{{opacity:1}} }}
      @keyframes dash {{ to {{ stroke-dashoffset: -28; }} }}
      .pBox {{ animation: pState 12s ease-in-out infinite; }}
      .pOk  {{ animation: pLblOk 12s ease-in-out infinite; }}
      .pDeg {{ animation: pLblDeg 12s ease-in-out infinite; }}
      .rP   {{ stroke-dasharray: 5 5; animation: dash 1.2s linear infinite, pRoute 12s ease-in-out infinite; }}
      .rD   {{ stroke-dasharray: 5 5; animation: dash 1.2s linear infinite, dRoute 12s ease-in-out infinite; }}
      .pktP {{ animation: pRoute 12s ease-in-out infinite; }}
      .pktD {{ animation: dRoute 12s ease-in-out infinite; }}
      .dBox {{ animation: dBoxAnim 12s ease-in-out infinite; }}
      .dStd {{ animation: dStd 12s ease-in-out infinite; }}
      .dAct {{ animation: dAct 12s ease-in-out infinite; }}
      .l1   {{ animation: log1 12s ease-in-out infinite; }}
      .l2   {{ animation: log2 12s ease-in-out infinite; }}
      .l3   {{ animation: log3 12s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#dc)">
    <rect width="880" height="316" fill="{t['bg']}"/>
    <rect width="880" height="316" fill="url(#fg)" opacity="0.85"/>
    <text x="36" y="34" class="mono" font-size="9.2" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">CHAOS SIMULATION · 12s LIVE DR FAILOVER LOOP</text>
    <text x="844" y="34" text-anchor="end" class="mono" font-size="8.8" fill="{t['muted']}">AWS MULTI-REGION HA · 2h RTO / 24h RPO</text>

    <rect x="36" y="102" width="128" height="68" rx="9" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
    <text x="100" y="130" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['text']}">USERS · WAF</text>
    <text x="100" y="146" text-anchor="middle" class="mono" font-size="8" fill="{t['cyan']}">HTTPS / TLS 1.3</text>
    <text x="100" y="159" text-anchor="middle" class="mono" font-size="7.4" fill="{t['muted']}">0 DROPPED</text>

    <line x1="164" y1="136" x2="236" y2="136" stroke="{t['cyan']}" stroke-width="2"/>
    <rect x="236" y="106" width="142" height="60" rx="8" fill="{t['card_alt']}" stroke="{t['r53_stroke']}" stroke-width="1.4"/>
    <text x="307" y="130" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['text']}">ROUTE 53</text>
    <text x="307" y="145" text-anchor="middle" class="mono" font-size="7.8" fill="{t['text2']}">HEALTH CHECK</text>
    <text x="307" y="157" text-anchor="middle" class="mono" font-size="7.2" fill="{t['emerald']}">AUTO-FAILOVER</text>

    <path class="rP" d="M378 124 C446 124 450 84 518 84" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>
    <path class="rD" d="M378 148 C446 148 450 190 518 190" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>
    <circle r="4" fill="{t['cyan']}" filter="url(#fgw)"><animateMotion dur="1.4s" repeatCount="indefinite" path="M164 136 L236 136"/></circle>
    <circle class="pktP" r="3.8" fill="{t['emerald']}" filter="url(#fgw)"><animateMotion dur="1.8s" repeatCount="indefinite" path="M378 124 C446 124 450 84 518 84"/></circle>
    <circle class="pktD" r="3.8" fill="{t['emerald']}" filter="url(#fgw)"><animateMotion dur="1.8s" repeatCount="indefinite" path="M378 148 C446 148 450 190 518 190"/></circle>

    <rect class="pBox" x="518" y="52" width="326" height="66" rx="9" stroke-width="1.8"/>
    <text x="538" y="78" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-south-1 (Primary)</text>
    <text x="826" y="78" text-anchor="end" class="mono pOk" font-size="8.8" font-weight="800" fill="{t['emerald']}">● HEALTHY</text>
    <text x="826" y="78" text-anchor="end" class="mono pDeg" font-size="8.8" font-weight="800" fill="{t['amber']}">▲ DEGRADED</text>
    <text x="538" y="100" class="mono" font-size="8.4" fill="{t['text2']}">ALB · ECS Fargate · RDS Multi-AZ · CloudWatch + SNS</text>

    <rect class="dBox" x="518" y="156" width="326" height="66" rx="9" stroke-width="1.8"/>
    <text x="538" y="182" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-southeast-1 (DR)</text>
    <text x="826" y="182" text-anchor="end" class="mono dStd" font-size="8.8" font-weight="800" fill="{t['cyan']}">● STANDBY SYNC</text>
    <text x="826" y="182" text-anchor="end" class="mono dAct" font-size="8.8" font-weight="800" fill="{t['emerald']}">● ACTIVE TRAFFIC</text>
    <text x="538" y="204" class="mono" font-size="8.4" fill="{t['text2']}">2h RTO / 24h RPO · Nightly Backup Replication · Route 53</text>

    <rect x="36" y="248" width="808" height="32" rx="6" fill="{t['card']}" stroke="{t['line']}"/>
    <text x="50" y="268" class="mono l1" font-size="9" fill="{t['emerald']}">[T+00s] PRIMARY HEALTHY — 100% traffic served by ap-south-1 · standby replication synced</text>
    <text x="50" y="268" class="mono l2" font-size="9" fill="{t['amber']}">[T+04s] FAULT DETECTED — Route 53 flipped active DNS to ap-southeast-1 · zero dropped requests</text>
    <text x="50" y="268" class="mono l3" font-size="9" fill="{t['cyan']}">[T+09s] RECOVERED — ap-south-1 healthy · automated failback complete · SNS incident closed</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="315" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 3. DEVSECOPS DELIVERY PIPELINE (880 x 160) — KEPT INTACT
# ---------------------------------------------------------------
def build_pipeline(t: dict) -> str:
    stages = [
        ("CODE", "Git / PR", t["cyan"], 0.0),
        ("GITLEAKS", "Secrets", t["amber"], 0.52),
        ("TRIVY", "CVE Scan", t["amber"], 1.04),
        ("OWASP", "DAST/Dep", t["amber"], 1.56),
        ("ECR", "Registry", t["cyan"], 2.08),
        ("ARGO CD", "GitOps", t["emerald"], 2.60),
        ("EKS / ECS", "Runtime", t["emerald"], 3.12),
        ("OBSERVE", "Loki+SNS", t["violet"], 3.64),
    ]
    xs = [64, 171, 278, 385, 492, 599, 706, 813]
    nodes = []
    for (title, sub, col, delay), cx in zip(stages, xs):
        nodes.append(f'''
    <g>
      <line x1="{cx}" y1="90" x2="{cx}" y2="104" stroke="{col}" stroke-width="1.3" opacity="0.65"/>
      <rect x="{cx - 43}" y="50" width="86" height="40" rx="8" fill="{t['card_alt']}" stroke="{t['line_hi']}" stroke-width="1.1"/>
      <rect class="sg" x="{cx - 43}" y="50" width="86" height="40" rx="8" fill="none" stroke="{col}" stroke-width="1.7" style="animation-delay:{delay:.2f}s"/>
      <circle cx="{cx - 30}" cy="64" r="2.7" fill="{col}"/>
      <text x="{cx + 4}" y="67.5" text-anchor="middle" class="mono" font-size="9.4" font-weight="700" fill="{t['text']}">{escape(title)}</text>
      <text x="{cx}" y="81.5" text-anchor="middle" class="mono" font-size="8.0" fill="{t['muted']}">{escape(sub)}</text>
      <circle cx="{cx}" cy="104" r="3" fill="{t['bg']}" stroke="{col}" stroke-width="1.3"/>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="160" viewBox="0 0 880 160" fill="none" role="img" aria-label="Animated DevSecOps Delivery Pipeline">
  <defs>
    <linearGradient id="pRail" x1="64" y1="104" x2="813" y2="104" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="35%" stop-color="{t['amber']}"/>
      <stop offset="70%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <filter id="pg" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="2.8" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {F_MONO}; }}
      @keyframes gateLit {{ 0%, 82%, 100% {{ opacity: 0.14; }} 12%, 22% {{ opacity: 1; }} }}
      @keyframes liveBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @keyframes dashMove {{ to {{ stroke-dashoffset: -24; }} }}
      .sg {{ animation: gateLit 4.2s ease-in-out infinite; }}
      .led {{ animation: liveBlink 1.6s ease-in-out infinite; }}
      .bus {{ stroke-dasharray: 4 4; animation: dashMove 1.4s linear infinite; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="879" height="159" rx="12" fill="{t['bg']}" stroke="{t['line_hi']}"/>
  <circle class="led" cx="22" cy="24" r="3.6" fill="{t['emerald']}"/>
  <text x="33" y="27.5" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">DEVSECOPS DELIVERY PIPELINE</text>
  <text x="858" y="27.5" text-anchor="end" class="mono" font-size="9.0" fill="{t['emerald']}">SECURITY-GATED · 0 CRITICAL · 0 DRIFT</text>
  <line x1="16" y1="38" x2="864" y2="38" stroke="{t['line']}"/>
  <line x1="64" y1="104" x2="813" y2="104" stroke="{t['line_hi']}" stroke-width="2.4"/>
  <line x1="64" y1="104" x2="813" y2="104" stroke="url(#pRail)" stroke-width="1.8" class="bus" opacity="0.9"/>
  {''.join(nodes)}
  <circle r="4.6" fill="{t['cyan']}" filter="url(#pg)"><animateMotion dur="4.2s" repeatCount="indefinite" path="M 64 104 L 813 104"/></circle>
  <circle r="3.6" fill="{t['emerald']}" filter="url(#pg)"><animateMotion dur="4.2s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M 64 104 L 813 104"/></circle>
  <rect x="16" y="121" width="848" height="26" rx="7" fill="{t['card']}" stroke="{t['line']}"/>
  <text x="28" y="137.5" class="mono" font-size="9" fill="{t['emerald']}">● iam-mfa: hardened</text>
  <text x="168" y="137.5" class="mono" font-size="9" fill="{t['amber']}">● trivy/zap: clean</text>
  <text x="302" y="137.5" class="mono" font-size="9" fill="{t['cyan']}">● argocd: healthy</text>
  <text x="434" y="137.5" class="mono" font-size="9" fill="{t['violet']}">● loki: streaming</text>
  <text x="852" y="137.5" text-anchor="end" class="mono" font-size="9" fill="{t['text2']}">deploys: 15m → &lt;2m  ·  finops: $256 saved</text>
</svg>'''


# ---------------------------------------------------------------
# 4. ENTERPRISE & PLATFORM BUILDS — 4 LIVE MINI-DIAGRAMS (880 x 336)
# ---------------------------------------------------------------
def build_projects_enterprise(t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="336" viewBox="0 0 880 336" fill="none" role="img" aria-label="Animated Enterprise and Platform Builds">
  <defs>
    <clipPath id="peClip"><rect x="0.5" y="0.5" width="879" height="335" rx="12"/></clipPath>
    <filter id="mg" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}
      @keyframes dash {{ to {{ stroke-dashoffset: -20; }} }}
      @keyframes bar21 {{ 0% {{ width: 28px; }} 68%, 85% {{ width: 268px; }} 100% {{ width: 28px; }} }}
      @keyframes waveMv {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-80px); }} }}
      @keyframes scanX {{ 0% {{ transform: translateX(0); opacity: 0; }} 12% {{ opacity: 1; }} 88% {{ opacity: 1; }} 100% {{ transform: translateX(258px); opacity: 0; }} }}
      @keyframes gateBeat {{ 0%, 100% {{ opacity: 0.72; }} 50% {{ opacity: 1; }} }}
      @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      .fl {{ stroke-dasharray: 4 4; animation: dash 1.2s linear infinite; }}
      .b21 {{ animation: bar21 4.8s ease-in-out infinite; }}
      .wv {{ animation: waveMv 3.2s linear infinite; }}
      .scx {{ animation: scanX 3.4s ease-in-out infinite; }}
      .gb {{ animation: gateBeat 2s ease-in-out infinite; }}
      .ld {{ animation: led 1.7s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#peClip)">
    <rect width="880" height="336" fill="{t['bg']}"/>
    <circle class="ld" cx="22" cy="24" r="3.4" fill="{t['cyan']}"/>
    <text x="33" y="27.5" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">ENTERPRISE &amp; PLATFORM BUILDS</text>
    <text x="858" y="27.5" text-anchor="end" class="mono" font-size="8.8" fill="{t['muted']}">ANONYMIZED · LIVE SYSTEM SCHEMATICS</text>
    <line x1="16" y1="38" x2="864" y2="38" stroke="{t['line']}"/>

    <!-- Vertical / Horizontal crosshair dividers (no nested SaaS card bloat!) -->
    <line x1="440" y1="48" x2="440" y2="322" stroke="{t['line']}"/>
    <line x1="22" y1="186" x2="858" y2="186" stroke="{t['line']}"/>

    <!-- 01 · DEVOPS AGENT (Top Left) -->
    <g transform="translate(26, 54)">
      <text x="0" y="14" class="mono" font-size="8.8" font-weight="700" fill="{t['violet']}">01 · AGENTIC AI  ·  663 TESTS</text>
      <text x="0" y="36" class="sans" font-size="16" font-weight="800" fill="{t['text']}">DevOps Agent</text>
      <text x="0" y="53" class="sans" font-size="10.4" fill="{t['text2']}">82 files · 92.7k LOC · 93 APIs · 32 tools · 28-FSM · 7-layer guardrails</text>
      <!-- Mini Live Dual-Agent Separation Schematic -->
      <rect x="0" y="68" width="122" height="44" rx="6" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.2"/>
      <text x="61" y="87" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="{t['cyan']}">INFRA AGENT</text>
      <text x="61" y="100" text-anchor="middle" class="mono" font-size="7" fill="{t['muted']}">No AWS Write</text>

      <line x1="122" y1="90" x2="156" y2="90" stroke="{t['amber']}" stroke-width="1.6" class="fl"/>
      <circle r="3.2" fill="{t['cyan']}" filter="url(#mg)"><animateMotion dur="2s" repeatCount="indefinite" path="M122 90 L156 90"/></circle>

      <rect class="gb" x="156" y="72" width="76" height="36" rx="6" fill="{t['amber_bg']}" stroke="{t['amber']}" stroke-width="1.2" stroke-dasharray="3 2"/>
      <text x="194" y="88" text-anchor="middle" class="mono" font-size="7.6" font-weight="800" fill="{t['amber']}">STS GATE</text>
      <text x="194" y="99" text-anchor="middle" class="mono" font-size="6.8" fill="{t['text2']}">HUMAN OK</text>

      <line x1="232" y1="90" x2="266" y2="90" stroke="{t['emerald']}" stroke-width="1.6" class="fl"/>
      <circle r="3.2" fill="{t['emerald']}" filter="url(#mg)"><animateMotion dur="2s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M232 90 L266 90"/></circle>

      <rect x="266" y="68" width="122" height="44" rx="6" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1.2"/>
      <text x="327" y="87" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="{t['emerald']}">DEPLOY AGENT</text>
      <text x="327" y="100" text-anchor="middle" class="mono" font-size="7" fill="{t['muted']}">S3 Lock · 3-Way</text>
    </g>

    <!-- 02 · STRATOSOPS IDP (Top Right) -->
    <g transform="translate(464, 54)">
      <text x="0" y="14" class="mono" font-size="8.8" font-weight="700" fill="{t['amber']}">02 · INTERNAL PLATFORM  ·  97% FASTER</text>
      <text x="0" y="36" class="sans" font-size="16" font-weight="800" fill="{t['text']}">StratosOps IDP</text>
      <text x="0" y="53" class="sans" font-size="10.4" fill="{t['text2']}">21-step AWS bootstrap · Blast Radius teardown · SSL vault · Entra ID</text>
      <!-- Mini Live 21-Step Progress Schematic -->
      <rect x="0" y="68" width="388" height="44" rx="6" fill="{t['card']}" stroke="{t['line_hi']}" stroke-width="1"/>
      <text x="14" y="85" class="mono" font-size="7.8" fill="{t['amber']}">STEP 01 → 21  ·  terraform apply + route53 + certbot</text>
      <text x="374" y="85" text-anchor="end" class="mono" font-size="7.8" font-weight="700" fill="{t['emerald']}">60m → 30s</text>
      <rect x="14" y="95" width="268" height="6" rx="3" fill="{t['line']}"/>
      <rect class="b21" x="14" y="95" width="28" height="6" rx="3" fill="{t['amber']}"/>
      <rect x="294" y="92" width="80" height="12" rx="6" fill="{t['emerald_bg']}" stroke="{t['emerald']}" stroke-width="0.7"/>
      <text x="334" y="100.8" text-anchor="middle" class="mono" font-size="6.8" font-weight="700" fill="{t['emerald']}">$256 SAVED</text>
    </g>

    <!-- 03 · RBQM DASHBOARD (Bottom Left) -->
    <g transform="translate(26, 204)">
      <text x="0" y="14" class="mono" font-size="8.8" font-weight="700" fill="{t['cyan']}">03 · ENTERPRISE AI  ·  RAG + SQL</text>
      <text x="0" y="36" class="sans" font-size="16" font-weight="800" fill="{t['text']}">RBQM Dashboard</text>
      <text x="0" y="53" class="sans" font-size="10.4" fill="{t['text2']}">26 CDISC SDTM datasets (59,706 rows) · DCI · Claude 3 + ChromaDB</text>
      <!-- Mini Live KRI Scrolling Waveform Schematic -->
      <rect x="0" y="68" width="388" height="44" rx="6" fill="{t['card']}" stroke="{t['line_hi']}" stroke-width="1"/>
      <clipPath id="wvc"><rect x="12" y="72" width="234" height="36"/></clipPath>
      <g clip-path="url(#wvc)">
        <g class="wv">
          <path d="M0 94 L20 94 L30 78 L42 104 L52 84 L64 94 L80 94 L100 94 L110 78 L122 104 L132 84 L144 94 L160 94 L180 94 L190 78 L202 104 L212 84 L224 94 L240 94 L260 94 L270 78 L282 104 L292 84 L304 94 L320 94" stroke="{t['cyan']}" stroke-width="1.8" fill="none"/>
        </g>
      </g>
      <line x1="256" y1="76" x2="256" y2="104" stroke="{t['line']}"/>
      <text x="268" y="87" class="mono" font-size="7.8" font-weight="700" fill="{t['violet']}">RAG + SQL ROUTER</text>
      <text x="268" y="100" class="mono" font-size="7.2" fill="{t['muted']}">CAPA Audit · Live</text>
    </g>

    <!-- 04 · AWS IAM & MFA SECURITY AUDIT (Bottom Right) -->
    <g transform="translate(464, 204)">
      <text x="0" y="14" class="mono" font-size="8.8" font-weight="700" fill="{t['emerald']}">04 · CLOUD SECURITY  ·  100% ENFORCED</text>
      <text x="0" y="36" class="sans" font-size="16" font-weight="800" fill="{t['text']}">AWS IAM &amp; MFA Audit</text>
      <text x="0" y="53" class="sans" font-size="10.4" fill="{t['text2']}">Account-wide IAM user review · MFA enforced · least-privilege fixed</text>
      <!-- Mini Live Security Scanner Bar -->
      <rect x="0" y="68" width="388" height="44" rx="6" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="1"/>
      <rect class="scx" x="12" y="72" width="18" height="36" fill="{t['emerald']}" opacity="0.22"/>
      <g class="mono" font-size="7.8" font-weight="700">
        <text x="16" y="94" fill="{t['text2']}">IAM USERS</text>
        <text x="84" y="94" fill="{t['muted']}">→</text>
        <text x="104" y="94" fill="{t['amber']}">MFA CHECK</text>
        <text x="174" y="94" fill="{t['muted']}">→</text>
        <text x="194" y="94" fill="{t['cyan']}">RBAC FIX</text>
        <text x="256" y="94" fill="{t['muted']}">→</text>
      </g>
      <rect x="282" y="80" width="92" height="20" rx="10" fill="{t['emerald_bg']}" stroke="{t['emerald']}" stroke-width="0.8"/>
      <text x="328" y="93" text-anchor="middle" class="mono" font-size="7.4" font-weight="800" fill="{t['emerald']}">● HARDENED</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="335" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 5. PUBLIC REPOS PULSE LEDGER (880 x 204)
# ---------------------------------------------------------------
def build_projects_public(t: dict) -> str:
    rows = [
        ("ZeroTrust Chat", "ZTA messaging · device risk engine · WebSockets", "Top 10/600", t["emerald"], 0.0),
        ("RxSync", "AWS Textract + Google Gemini healthcare XML OCR", "30m → 30s", t["cyan"], 0.4),
        ("GitOps-ArgoCD", "Terraform EKS · Helm · HPA · Jenkins · Argo CD", "15m → <2m", t["emerald"], 0.8),
        ("LiveStocX", "BlockDAG RWA tokenization · fractional assets", "Live Demo", t["amber"], 1.2),
        ("Autonomous Dart Drone", "YOLOv8 + OpenCV + pymavlink wildlife drone", "Computer Vision", t["violet"], 1.6),
        ("ML Network IDS", "ML log analyzer assisting SOC intrusion detection", "Security ML", t["cyan"], 2.0),
        ("Cloud Price Calculator", "Multi-service cloud cost estimator web app", "FinOps Tool", t["amber"], 2.4),
        ("FadeAway", "Privacy-first auto-deleting chat application", "Firebase · CI/CD", t["emerald"], 2.8),
    ]
    cells = []
    for i, (title, desc, badge, col, dly) in enumerate(rows):
        cx = 24 if i % 2 == 0 else 456
        cy = 52 + (i // 2) * 48
        cells.append(f'''
    <g transform="translate({cx}, {cy})">
      <circle class="pl" cx="6" cy="11" r="3" fill="{col}" style="animation-delay:{dly:.1f}s"/>
      <text x="18" y="14.5" class="sans" font-size="12.2" font-weight="700" fill="{t['text']}">{escape(title)}</text>
      <text x="400" y="14.5" text-anchor="end" class="mono" font-size="8.4" font-weight="700" fill="{col}">{escape(badge)}</text>
      <text x="18" y="31" class="sans" font-size="10.0" fill="{t['muted']}">{escape(desc)}</text>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="248" viewBox="0 0 880 248" fill="none" role="img" aria-label="Public Repositories and Live Demos Ledger">
  <defs>
    <clipPath id="ppClip"><rect x="0.5" y="0.5" width="879" height="247" rx="12"/></clipPath>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}
      @keyframes pl {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.25; }} }}
      @keyframes sweep {{ 0% {{ transform: translateX(-180px); opacity: 0; }} 20% {{ opacity: .6; }} 80% {{ opacity: .6; }} 100% {{ transform: translateX(900px); opacity: 0; }} }}
      .pl {{ animation: pl 2.8s ease-in-out infinite; }}
      .sw {{ animation: sweep 5.5s linear infinite; }}
    </style>
  </defs>
  <g clip-path="url(#ppClip)">
    <rect width="880" height="248" fill="{t['bg']}"/>
    <text x="24" y="27" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">PUBLIC REPOSITORIES &amp; LIVE DEMOS</text>
    <text x="856" y="27" text-anchor="end" class="mono" font-size="8.6" fill="{t['muted']}">DIRECT LINKS BELOW ↓</text>
    <line x1="16" y1="38" x2="864" y2="38" stroke="{t['line']}"/>
    <rect class="sw" y="37" width="140" height="2" fill="{t['cyan']}"/>
    <line x1="440" y1="48" x2="440" y2="234" stroke="{t['line']}"/>
    {''.join(cells)}
  </g>
  <rect x="0.5" y="0.5" width="879" height="247" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 6. ANIMATED EXPERIENCE TIMELINE + SHIMMERING CERTS & CODEVITA #259 (880 x 278)
# ---------------------------------------------------------------
def build_experience_certs(t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="278" viewBox="0 0 880 278" fill="none" role="img" aria-label="Animated Experience Timeline, Certifications and Achievements">
  <defs>
    <clipPath id="ecClip"><rect x="0.5" y="0.5" width="879" height="277" rx="12"/></clipPath>
    <clipPath id="cg1"><rect x="0" y="0" width="182" height="44" rx="7"/></clipPath>
    <filter id="ef" x="-90%" y="-90%" width="280%" height="280%">
      <feGaussianBlur stdDeviation="2.8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}
      @keyframes dash {{ to {{ stroke-dashoffset: -24; }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes glint {{ 0% {{ transform: translateX(-80px) skewX(-20deg); }} 100% {{ transform: translateX(460px) skewX(-20deg); }} }}
      .tl {{ stroke-dasharray: 4 4; animation: dash 1.8s linear infinite; }}
      .now {{ animation: pulse 1.7s ease-in-out infinite; }}
      .gl {{ animation: glint 4.2s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#ecClip)">
    <rect width="880" height="278" fill="{t['bg']}"/>

    <!-- LEFT: ANIMATED CAREER TIMELINE (ROLE-ONLY) -->
    <text x="26" y="28" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">EXPERIENCE &amp; EDUCATION</text>
    <text x="424" y="28" text-anchor="end" class="mono" font-size="8.6" fill="{t['muted']}">ROLE-ONLY</text>
    <line x1="22" y1="38" x2="424" y2="38" stroke="{t['line']}"/>

    <!-- Flowing vertical timeline rail (Education -> Freelance -> Full-Time) -->
    <line x1="36" y1="74" x2="36" y2="232" stroke="{t['line_hi']}" stroke-width="2.4"/>
    <line x1="36" y1="74" x2="36" y2="232" stroke="{t['emerald']}" stroke-width="1.4" class="tl" opacity="0.8"/>
    <circle r="4" fill="{t['emerald']}" filter="url(#ef)"><animateMotion dur="3.6s" repeatCount="indefinite" path="M36 232 L36 74"/></circle>

    <!-- Node 1: Present Full-Time DevOps -->
    <circle class="now" cx="36" cy="76" r="6" fill="{t['emerald']}" filter="url(#ef)"/>
    <text x="54" y="76" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">DevOps Engineer</text>
    <rect x="172" y="63" width="66" height="17" rx="4" fill="{t['emerald_bg']}" stroke="{t['emerald']}" stroke-width="0.7"/>
    <text x="205" y="74.5" text-anchor="middle" class="mono" font-size="7.6" font-weight="700" fill="{t['emerald']}">FULL-TIME</text>
    <text x="424" y="75" text-anchor="end" class="mono" font-size="8.8" fill="{t['muted']}">10+ mos · Now</text>
    <text x="54" y="94" class="sans" font-size="10.2" fill="{t['text2']}">Multi-region AWS DR, DevSecOps gates, IAM/MFA audit,</text>
    <text x="54" y="108" class="sans" font-size="10.2" fill="{t['text2']}">StratosOps IDP, DevOps Agent &amp; RBQM AI platform.</text>

    <!-- Node 2: Freelance DevOps -->
    <circle cx="36" cy="154" r="5" fill="{t['amber']}"/>
    <text x="54" y="155" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">Freelance DevOps Engineer</text>
    <text x="424" y="154" text-anchor="end" class="mono" font-size="8.8" fill="{t['muted']}">6 mos · 2025–26</text>
    <text x="54" y="173" class="sans" font-size="10.2" fill="{t['text2']}">Containerized healthcare OCR on ECS + Textract + Bedrock,</text>
    <text x="54" y="187" class="sans" font-size="10.2" fill="{t['text2']}">cutting PDF time 30m → 30s (98%) across 1,000+ records.</text>

    <!-- Node 3: VIT Bhopal -->
    <circle cx="36" cy="230" r="5" fill="{t['violet']}"/>
    <text x="54" y="231" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">VIT Bhopal</text>
    <rect x="134" y="218" width="60" height="17" rx="4" fill="{t['violet_bg']}" stroke="{t['violet']}" stroke-width="0.7"/>
    <text x="164" y="229.5" text-anchor="middle" class="mono" font-size="7.6" font-weight="700" fill="{t['violet']}">8.7 CGPA</text>
    <text x="424" y="230" text-anchor="end" class="mono" font-size="8.8" fill="{t['muted']}">2022 – 2026</text>
    <text x="54" y="249" class="sans" font-size="10.2" fill="{t['text2']}">B.Tech CSE — Cybersecurity &amp; Digital Forensics</text>

    <line x1="444" y1="18" x2="444" y2="260" stroke="{t['line']}"/>

    <!-- RIGHT: SHIMMERING CERTIFICATIONS + ACHIEVEMENTS & CODEVITA #259 -->
    <g transform="translate(466, 0)">
      <text x="0" y="28" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">CERTIFICATIONS &amp; ACHIEVEMENTS</text>
      <text x="388" y="28" text-anchor="end" class="mono" font-size="8.6" fill="{t['cyan']}">CREDLY</text>
      <line x1="0" y1="38" x2="388" y2="38" stroke="{t['line']}"/>

      <!-- 2x2 Shimmering Cert Chips -->
      <clipPath id="certSweep"><rect x="0" y="50" width="388" height="96" rx="8"/></clipPath>
      <g>
        <rect x="0" y="50" width="188" height="44" rx="7" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="0.9"/>
        <text x="14" y="69" class="mono" font-size="10.4" font-weight="800" fill="{t['cyan']}">AZ-104</text>
        <text x="14" y="84" class="sans" font-size="9.4" fill="{t['text2']}">Azure Administrator (2026)</text>

        <rect x="200" y="50" width="188" height="44" rx="7" fill="{t['card']}" stroke="{t['amber']}" stroke-width="0.9"/>
        <text x="214" y="69" class="mono" font-size="10.4" font-weight="800" fill="{t['amber']}">OCI PRO</text>
        <text x="214" y="84" class="sans" font-size="9.4" fill="{t['text2']}">Architect &amp; DevOps (2025)</text>

        <rect x="0" y="102" width="188" height="44" rx="7" fill="{t['card']}" stroke="{t['violet']}" stroke-width="0.9"/>
        <text x="14" y="121" class="mono" font-size="10" font-weight="800" fill="{t['violet']}">SC-900 · AZ-900</text>
        <text x="14" y="136" class="sans" font-size="9.4" fill="{t['text2']}">Security &amp; Cloud (2026)</text>

        <rect x="200" y="102" width="188" height="44" rx="7" fill="{t['card']}" stroke="{t['emerald']}" stroke-width="0.9"/>
        <text x="214" y="121" class="mono" font-size="10.4" font-weight="800" fill="{t['emerald']}">AWS CCP</text>
        <text x="214" y="136" class="sans" font-size="9.4" fill="{t['text2']}">Cloud Practitioner (2025)</text>

        <!-- Single subtle diagonal glint sweeping across all 4 certs -->
        <g clip-path="url(#certSweep)">
          <rect class="gl" x="0" y="42" width="38" height="114" fill="{t['shimmer']}" opacity="0.10"/>
        </g>
      </g>

      <line x1="0" y1="162" x2="388" y2="162" stroke="{t['line']}"/>

      <!-- Achievements & CodeVita #259 -->
      <g transform="translate(4, 180)">
        <circle class="now" cx="4" cy="-3" r="3" fill="{t['amber']}"/>
        <text x="16" y="1" class="mono" font-size="9.8" font-weight="800" fill="{t['amber']}">#259 Global</text>
        <text x="114" y="1" class="sans" font-size="10.2" fill="{t['text']}">TCS CodeVita Season 13</text>

        <circle cx="4" cy="19" r="2.6" fill="{t['emerald']}"/>
        <text x="16" y="23" class="mono" font-size="9.4" font-weight="700" fill="{t['emerald']}">Top 10 / 600</text>
        <text x="114" y="23" class="sans" font-size="10" fill="{t['text2']}">Operation Trinetra Cybersec</text>

        <circle cx="4" cy="40" r="2.6" fill="{t['cyan']}"/>
        <text x="16" y="44" class="mono" font-size="9.4" font-weight="700" fill="{t['cyan']}">Top 25 / 3.5k+</text>
        <text x="114" y="44" class="sans" font-size="10" fill="{t['text2']}">aOS Buildathon (RWA)</text>

        <circle cx="4" cy="61" r="2.6" fill="{t['violet']}"/>
        <text x="16" y="65" class="mono" font-size="9.4" font-weight="700" fill="{t['violet']}">Top 100 / 5k+</text>
        <text x="114" y="65" class="sans" font-size="10" fill="{t['text2']}">BlockDAG Hackathon</text>

        <circle cx="4" cy="82" r="2.6" fill="{t['text2']}"/>
        <text x="16" y="86" class="mono" font-size="9.2" font-weight="700" fill="{t['text']}">Guinness Record</text>
        <text x="122" y="86" class="sans" font-size="10" fill="{t['muted']}">104,708-cup mosaic contributor</text>
      </g>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="277" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 7. SMOOTH DUAL-ROW GLIDING TECH STACK MARQUEE (880 x 112)
# ---------------------------------------------------------------
def build_tech_stack(t: dict) -> str:
    row1 = ["AWS EKS · ECS · WAF · RDS", "AZURE", "OCI", "GCP", "DOCKER", "KUBERNETES", "HELM", "TERRAFORM", "ANSIBLE", "ARGO CD", "JENKINS", "GITHUB ACTIONS", "TRIVY", "GITLEAKS", "OWASP ZAP"]
    row2 = ["AMAZON BEDROCK", "GOOGLE GEMINI", "OLLAMA IN-VPC", "CHROMADB RAG", "LANGCHAIN", "AWS TEXTRACT", "YOLOV8", "FASTAPI", "NODE.JS", "PYTHON", "GO", "BASH", "SQL", "PROMETHEUS", "GRAFANA", "LOKI"]

    def make_track(items, y, col):
        segs = []
        x = 0
        # Repeat twice so the marquee loops seamlessly!
        for _ in range(2):
            for it in items:
                w = max(58, int(len(it) * 6.7 + 22))
                segs.append(
                    f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="6" fill="{t["card"]}" stroke="{t["line_hi"]}" stroke-width="0.9"/>'
                    f'<text x="{x + w/2:.1f}" y="{y + 15.5}" text-anchor="middle" class="mono" font-size="8.8" font-weight="600" fill="{col}">{escape(it)}</text>'
                )
                x += w + 8
        return "".join(segs), x // 2

    s1, w1 = make_track(row1, 44, t["cyan"])
    s2, w2 = make_track(row2, 76, t["emerald"])

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="112" viewBox="0 0 880 112" fill="none" role="img" aria-label="Gliding Tech Stack Marquee">
  <defs>
    <clipPath id="tsClip"><rect x="0.5" y="0.5" width="879" height="111" rx="12"/></clipPath>
    <linearGradient id="fadeL" x1="0" y1="0" x2="54" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg']}"/><stop offset="100%" stop-color="{t['bg']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fadeR" x1="826" y1="0" x2="880" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg']}" stop-opacity="0"/><stop offset="100%" stop-color="{t['bg']}"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {F_MONO}; }}
      @keyframes mqL {{ from {{ transform: translateX(0px); }} to {{ transform: translateX(-{w1}px); }} }}
      @keyframes mqR {{ from {{ transform: translateX(-{w2}px); }} to {{ transform: translateX(0px); }} }}
      .m1 {{ animation: mqL 26s linear infinite; }}
      .m2 {{ animation: mqR 30s linear infinite; }}
    </style>
  </defs>
  <g clip-path="url(#tsClip)">
    <rect width="880" height="112" fill="{t['bg']}"/>
    <text x="24" y="25" class="mono" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">TECH STACK  ·  CLOUD · DEVSECOPS · AI · BACKEND</text>
    <line x1="16" y1="34" x2="864" y2="34" stroke="{t['line']}"/>
    <g class="m1">{s1}</g>
    <g class="m2">{s2}</g>
    <!-- Smooth edge fades -->
    <rect x="0" y="36" width="54" height="75" fill="url(#fadeL)"/>
    <rect x="826" y="36" width="54" height="75" fill="url(#fadeR)"/>
  </g>
  <rect x="0.5" y="0.5" width="879" height="111" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


def main():
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()
    for name, t in THEMES.items():
        (OUT_DIR / f"intro-{name}.svg").write_text(build_intro(t), encoding="utf-8")
        (OUT_DIR / f"dr-failover-{name}.svg").write_text(build_dr_failover(t), encoding="utf-8")
        (OUT_DIR / f"devsecops-pipeline-{name}.svg").write_text(build_pipeline(t), encoding="utf-8")
        (OUT_DIR / f"projects-enterprise-{name}.svg").write_text(build_projects_enterprise(t), encoding="utf-8")
        (OUT_DIR / f"projects-public-{name}.svg").write_text(build_projects_public(t), encoding="utf-8")
        (OUT_DIR / f"experience-certs-{name}.svg").write_text(build_experience_certs(t), encoding="utf-8")
        (OUT_DIR / f"tech-stack-{name}.svg").write_text(build_tech_stack(t), encoding="utf-8")
    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} cohesive SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
