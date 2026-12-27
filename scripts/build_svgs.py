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
        "amber": "#f59e0b",
        "amber_bg": "#331e05",
        "violet": "#a78bfa",
        "r53_stroke": "#64748b",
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
        "amber": "#d97706",
        "amber_bg": "#fef3c7",
        "violet": "#7c3aed",
        "r53_stroke": "#94a3b8",
    },
}


# ---------------------------------------------------------------
# 1. ANIMATED TYPEWRITING INTRODUCTION (880 x 118)
# ---------------------------------------------------------------
def build_intro(t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="118" viewBox="0 0 880 118" fill="none" role="img" aria-label="Hi, I'm Mukesh T — Animated Typewriting Introduction">
  <defs>
    <clipPath id="ic"><rect x="0.5" y="0.5" width="879" height="117" rx="12"/></clipPath>
    <clipPath id="typeMask">
      <rect x="34" y="18" width="460" height="52">
        <animate attributeName="width" values="0;460;460" keyTimes="0;0.34;1" dur="5.2s" repeatCount="indefinite"/>
      </rect>
    </clipPath>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}
      @keyframes curMove {{
        0%   {{ transform: translateX(0px); }}
        34%  {{ transform: translateX(298px); }}
        100% {{ transform: translateX(298px); }}
      }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes led {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes s1 {{ 0%, 28% {{ opacity: 1; transform: translateY(0); }} 33%, 95% {{ opacity: 0; transform: translateY(-4px); }} 100% {{ opacity: 1; transform: translateY(0); }} }}
      @keyframes s2 {{ 0%, 31% {{ opacity: 0; transform: translateY(4px); }} 35%, 61% {{ opacity: 1; transform: translateY(0); }} 66%, 100% {{ opacity: 0; transform: translateY(-4px); }} }}
      @keyframes s3 {{ 0%, 64% {{ opacity: 0; transform: translateY(4px); }} 68%, 94% {{ opacity: 1; transform: translateY(0); }} 100% {{ opacity: 0; transform: translateY(-4px); }} }}
      .cur-pos {{ animation: curMove 5.2s steps(17, end) infinite; }}
      .cur-bl  {{ animation: blink 0.8s steps(1) infinite; }}
      .ld {{ animation: led 1.8s ease-in-out infinite; }}
      .r1 {{ animation: s1 9s ease-in-out infinite; }}
      .r2 {{ animation: s2 9s ease-in-out infinite; }}
      .r3 {{ animation: s3 9s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#ic)">
    <rect width="880" height="118" fill="{t['bg']}"/>
    <!-- Subtle top hairline beam -->
    <line x1="0" y1="1" x2="880" y2="1" stroke="{t['line']}" stroke-width="1"/>
    <rect x="34" y="0" width="96" height="2.4" rx="1.2" fill="{t['emerald']}"/>

    <!-- Animated typing heading -->
    <g clip-path="url(#typeMask)">
      <text x="34" y="59" class="sans" font-size="38" font-weight="800" letter-spacing="-1.0" fill="{t['text']}">Hi, I'm Mukesh T</text>
    </g>
    <g class="cur-pos">
      <rect class="cur-bl" x="34" y="27" width="3.5" height="36" rx="1.5" fill="{t['cyan']}"/>
    </g>

    <!-- Status chip right -->
    <rect x="676" y="31" width="170" height="26" rx="13" fill="{t['card']}" stroke="{t['line_hi']}"/>
    <circle class="ld" cx="692" cy="44" r="3.6" fill="{t['emerald']}"/>
    <text x="703" y="47.5" class="mono" font-size="9.2" font-weight="600" fill="{t['text2']}">CHENNAI, IN · OPEN</text>

    <!-- Rotating 3-line subtitle -->
    <text x="34" y="92" class="mono" font-size="12.2" font-weight="700" fill="{t['cyan']}">&gt;</text>
    <g class="r1"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['text2']}">Cloud &amp; Multi-Region DR Engineer  ·  AWS, Azure &amp; OCI</text></g>
    <g class="r2"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['emerald']}">DevSecOps Pipelines, Kubernetes &amp; IAM Hardening</text></g>
    <g class="r3"><text x="48" y="92" class="mono" font-size="12.2" fill="{t['violet']}">Agentic &amp; Applied AI  ·  Bedrock, Gemini &amp; RAG</text></g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="117" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 2. LIVE 12s FAULT-INJECTION DR FAILOVER SIMULATION (880 x 316)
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

    <!-- Users / WAF -->
    <rect x="36" y="102" width="128" height="68" rx="9" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
    <text x="100" y="130" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['text']}">USERS · WAF</text>
    <text x="100" y="146" text-anchor="middle" class="mono" font-size="8" fill="{t['cyan']}">HTTPS / TLS 1.3</text>
    <text x="100" y="159" text-anchor="middle" class="mono" font-size="7.4" fill="{t['muted']}">0 DROPPED</text>

    <!-- Route 53 -->
    <line x1="164" y1="136" x2="236" y2="136" stroke="{t['cyan']}" stroke-width="2"/>
    <rect x="236" y="106" width="142" height="60" rx="8" fill="{t['card_alt']}" stroke="{t['r53_stroke']}" stroke-width="1.4"/>
    <text x="307" y="130" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['text']}">ROUTE 53</text>
    <text x="307" y="145" text-anchor="middle" class="mono" font-size="7.8" fill="{t['text2']}">HEALTH CHECK</text>
    <text x="307" y="157" text-anchor="middle" class="mono" font-size="7.2" fill="{t['emerald']}">AUTO-FAILOVER</text>

    <!-- Traffic Arcs & Synchronized Packets -->
    <path class="rP" d="M378 124 C446 124 450 84 518 84" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>
    <path class="rD" d="M378 148 C446 148 450 190 518 190" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>
    <circle r="4" fill="{t['cyan']}" filter="url(#fgw)"><animateMotion dur="1.4s" repeatCount="indefinite" path="M164 136 L236 136"/></circle>
    <circle class="pktP" r="3.8" fill="{t['emerald']}" filter="url(#fgw)"><animateMotion dur="1.8s" repeatCount="indefinite" path="M378 124 C446 124 450 84 518 84"/></circle>
    <circle class="pktD" r="3.8" fill="{t['emerald']}" filter="url(#fgw)"><animateMotion dur="1.8s" repeatCount="indefinite" path="M378 148 C446 148 450 190 518 190"/></circle>

    <!-- Primary Region -->
    <rect class="pBox" x="518" y="52" width="326" height="66" rx="9" stroke-width="1.8"/>
    <text x="538" y="78" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-south-1 (Primary)</text>
    <text x="826" y="78" text-anchor="end" class="mono pOk" font-size="8.8" font-weight="800" fill="{t['emerald']}">● HEALTHY</text>
    <text x="826" y="78" text-anchor="end" class="mono pDeg" font-size="8.8" font-weight="800" fill="{t['amber']}">▲ DEGRADED</text>
    <text x="538" y="100" class="mono" font-size="8.4" fill="{t['text2']}">ALB · ECS Fargate · RDS Multi-AZ · CloudWatch + SNS</text>

    <!-- DR Region -->
    <rect class="dBox" x="518" y="156" width="326" height="66" rx="9" stroke-width="1.8"/>
    <text x="538" y="182" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-southeast-1 (DR)</text>
    <text x="826" y="182" text-anchor="end" class="mono dStd" font-size="8.8" font-weight="800" fill="{t['cyan']}">● STANDBY SYNC</text>
    <text x="826" y="182" text-anchor="end" class="mono dAct" font-size="8.8" font-weight="800" fill="{t['emerald']}">● ACTIVE TRAFFIC</text>
    <text x="538" y="204" class="mono" font-size="8.4" fill="{t['text2']}">2h RTO / 24h RPO · Nightly Backup Replication · Route 53</text>

    <!-- Synchronized Incident Log -->
    <rect x="36" y="248" width="808" height="32" rx="6" fill="{t['card']}" stroke="{t['line']}"/>
    <text x="50" y="268" class="mono l1" font-size="9" fill="{t['emerald']}">[T+00s] PRIMARY HEALTHY — 100% traffic served by ap-south-1 · standby replication synced</text>
    <text x="50" y="268" class="mono l2" font-size="9" fill="{t['amber']}">[T+04s] FAULT DETECTED — Route 53 flipped active DNS to ap-southeast-1 · zero dropped requests</text>
    <text x="50" y="268" class="mono l3" font-size="9" fill="{t['cyan']}">[T+09s] RECOVERED — ap-south-1 healthy · automated failback complete · SNS incident closed</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="315" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


# ---------------------------------------------------------------
# 3. ANIMATED DEVSECOPS PIPELINE (880 x 160) — PLACED RIGHT AFTER FAILOVER!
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

  <rect x="0.5" y="0.5" width="879" height="159" rx="12" fill="{t['bg']}" stroke="{t['line_hi']}" stroke-width="1"/>
  <circle class="led" cx="22" cy="24" r="3.6" fill="{t['emerald']}"/>
  <text x="33" y="27.5" class="mono" font-size="10" font-weight="700" letter-spacing="1.1" fill="{t['text']}">DEVSECOPS DELIVERY PIPELINE</text>
  <text x="858" y="27.5" text-anchor="end" class="mono" font-size="9.0" fill="{t['emerald']}">SECURITY-GATED · 0 CRITICAL · 0 DRIFT</text>
  <line x1="16" y1="38" x2="864" y2="38" stroke="{t['line']}" stroke-width="1"/>

  <line x1="64" y1="104" x2="813" y2="104" stroke="{t['line_hi']}" stroke-width="2.4"/>
  <line x1="64" y1="104" x2="813" y2="104" stroke="url(#pRail)" stroke-width="1.8" class="bus" opacity="0.9"/>

  {''.join(nodes)}

  <circle r="4.6" fill="{t['cyan']}" filter="url(#pg)"><animateMotion dur="4.2s" repeatCount="indefinite" path="M 64 104 L 813 104"/></circle>
  <circle r="3.6" fill="{t['emerald']}" filter="url(#pg)"><animateMotion dur="4.2s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M 64 104 L 813 104"/></circle>

  <rect x="16" y="121" width="848" height="26" rx="7" fill="{t['card']}" stroke="{t['line']}" stroke-width="0.9"/>
  <text x="28" y="137.5" class="mono" font-size="9" fill="{t['emerald']}">● iam-mfa: hardened</text>
  <text x="168" y="137.5" class="mono" font-size="9" fill="{t['amber']}">● trivy/zap: clean</text>
  <text x="302" y="137.5" class="mono" font-size="9" fill="{t['cyan']}">● argocd: healthy</text>
  <text x="434" y="137.5" class="mono" font-size="9" fill="{t['violet']}">● loki: streaming</text>
  <text x="852" y="137.5" text-anchor="end" class="mono" font-size="9" fill="{t['text2']}">deploys: 15m → &lt;2m  ·  finops: $256 saved</text>
</svg>'''


def main():
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()
    for name, t in THEMES.items():
        (OUT_DIR / f"intro-{name}.svg").write_text(build_intro(t), encoding="utf-8")
        (OUT_DIR / f"dr-failover-{name}.svg").write_text(build_dr_failover(t), encoding="utf-8")
        (OUT_DIR / f"devsecops-pipeline-{name}.svg").write_text(build_pipeline(t), encoding="utf-8")
    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
