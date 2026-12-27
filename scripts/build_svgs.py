from pathlib import Path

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


def build_profile_svg(t: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="588" viewBox="0 0 880 588" fill="none" role="img" aria-label="Mukesh T — Live Multi-Region DR Failover Simulation">
  <defs>
    <pattern id="fg" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    </pattern>
    <filter id="fgw" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="pc"><rect x="0.5" y="0.5" width="879" height="587" rx="12"/></clipPath>
    <style>
      .sans {{ font-family: {F_SANS}; }}
      .mono {{ font-family: {F_MONO}; }}

      /* 12-second synchronized DR Failover State Machine */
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
      @keyframes dotBeat {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}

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
      .beat {{ animation: dotBeat 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#pc)">
    <rect width="880" height="588" fill="{t['bg']}"/>
    <rect width="880" height="320" fill="url(#fg)" opacity="0.85"/>

    <!-- HEADER -->
    <text x="36" y="42" class="mono" font-size="9" font-weight="700" letter-spacing="1.4" fill="{t['cyan']}">CHAOS SIMULATION · 12s LIVE FAILOVER LOOP</text>
    <text x="844" y="42" text-anchor="end" class="mono" font-size="9" fill="{t['muted']}">CHENNAI, IN · ROLE-ONLY</text>
    <text x="34" y="84" class="sans" font-size="40" font-weight="800" letter-spacing="-1.4" fill="{t['text']}">MUKESH T</text>
    <text x="278" y="80" class="sans" font-size="14" fill="{t['text2']}">Failover is my foundation. Curiosity takes me everywhere else.</text>

    <!-- LIVE FAULT-INJECTION TOPOLOGY STAGE -->
    <g transform="translate(0, 14)">
      <!-- Users / WAF -->
      <rect x="36" y="138" width="128" height="68" rx="9" fill="{t['card']}" stroke="{t['cyan']}" stroke-width="1.5"/>
      <text x="100" y="166" text-anchor="middle" class="mono" font-size="10" font-weight="800" fill="{t['text']}">USERS · WAF</text>
      <text x="100" y="182" text-anchor="middle" class="mono" font-size="8" fill="{t['cyan']}">HTTPS / TLS 1.3</text>
      <text x="100" y="195" text-anchor="middle" class="mono" font-size="7.4" fill="{t['muted']}">0 DROPPED</text>

      <!-- Route 53 Health Check Switch -->
      <line x1="164" y1="172" x2="236" y2="172" stroke="{t['cyan']}" stroke-width="2"/>
      <rect x="236" y="142" width="142" height="60" rx="8" fill="{t['card_alt']}" stroke="{t['r53_stroke']}" stroke-width="1.4"/>
      <text x="307" y="166" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="{t['text']}">ROUTE 53</text>
      <text x="307" y="181" text-anchor="middle" class="mono" font-size="7.8" fill="{t['text2']}">HEALTH CHECK</text>
      <text x="307" y="193" text-anchor="middle" class="mono" font-size="7.2" fill="{t['emerald']}">AUTO-FAILOVER</text>

      <!-- Traffic Arcs -->
      <path class="rP" d="M378 160 C446 160 450 120 518 120" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>
      <path class="rD" d="M378 184 C446 184 450 226 518 226" stroke="{t['emerald']}" stroke-width="2.4" fill="none"/>

      <!-- Synchronized live packets (no stray dots at 0,0!) -->
      <circle r="4" fill="{t['cyan']}" filter="url(#fgw)">
        <animateMotion dur="1.4s" repeatCount="indefinite" path="M164 172 L236 172"/>
      </circle>
      <circle class="pktP" r="3.8" fill="{t['emerald']}" filter="url(#fgw)">
        <animateMotion dur="1.8s" repeatCount="indefinite" path="M378 160 C446 160 450 120 518 120"/>
      </circle>
      <circle class="pktD" r="3.8" fill="{t['emerald']}" filter="url(#fgw)">
        <animateMotion dur="1.8s" repeatCount="indefinite" path="M378 184 C446 184 450 226 518 226"/>
      </circle>

      <!-- Primary Region Box -->
      <rect class="pBox" x="518" y="88" width="326" height="66" rx="9" stroke-width="1.8"/>
      <text x="538" y="114" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-south-1 (Primary)</text>
      <text x="826" y="114" text-anchor="end" class="mono pOk" font-size="8.8" font-weight="800" fill="{t['emerald']}">● HEALTHY</text>
      <text x="826" y="114" text-anchor="end" class="mono pDeg" font-size="8.8" font-weight="800" fill="{t['amber']}">▲ DEGRADED</text>
      <text x="538" y="136" class="mono" font-size="8.4" fill="{t['text2']}">ALB · ECS Fargate · RDS Multi-AZ · CloudWatch + SNS</text>

      <!-- DR Region Box -->
      <rect class="dBox" x="518" y="192" width="326" height="66" rx="9" stroke-width="1.8"/>
      <text x="538" y="218" class="mono" font-size="11" font-weight="800" fill="{t['text']}">ap-southeast-1 (DR)</text>
      <text x="826" y="218" text-anchor="end" class="mono dStd" font-size="8.8" font-weight="800" fill="{t['cyan']}">● STANDBY SYNC</text>
      <text x="826" y="218" text-anchor="end" class="mono dAct" font-size="8.8" font-weight="800" fill="{t['emerald']}">● ACTIVE TRAFFIC</text>
      <text x="538" y="240" class="mono" font-size="8.4" fill="{t['text2']}">2h RTO / 24h RPO · Nightly Backup Replication · Route 53</text>

      <!-- Synchronized Incident Log Strip -->
      <rect x="36" y="268" width="808" height="30" rx="6" fill="{t['card']}" stroke="{t['line']}"/>
      <text x="50" y="287" class="mono l1" font-size="9" fill="{t['emerald']}">[T+00s] PRIMARY HEALTHY — 100% traffic served by ap-south-1 · standby replication synced</text>
      <text x="50" y="287" class="mono l2" font-size="9" fill="{t['amber']}">[T+04s] FAULT DETECTED — Route 53 flipped active DNS to ap-southeast-1 · zero dropped requests</text>
      <text x="50" y="287" class="mono l3" font-size="9" fill="{t['cyan']}">[T+09s] RECOVERED — ap-south-1 healthy · automated failback complete · SNS incident closed</text>
    </g>

    <line x1="36" y1="336" x2="844" y2="336" stroke="{t['line_hi']}"/>
    <text x="36" y="360" class="mono" font-size="8.8" font-weight="700" letter-spacing="1.4" fill="{t['muted']}">BEYOND FAILOVER — 3 DISCIPLINES I BUILD IN</text>

    <!-- 3 Open-Canvas Pillars (ZERO card boxes, ZERO repetition!) -->
    <g transform="translate(36, 384)">
      <circle class="beat" cx="4" cy="-3" r="3" fill="{t['emerald']}"/>
      <text x="14" y="0" class="mono" font-size="9.4" font-weight="800" fill="{t['emerald']}">01 · SECURE SYSTEMS</text>
      <text x="0" y="26" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">AWS IAM &amp; MFA Audit</text>
      <text x="0" y="44" class="sans" font-size="10.2" fill="{t['text2']}">Full account user audit · MFA enforced</text>
      <text x="0" y="59" class="sans" font-size="10.2" fill="{t['text2']}">Least-privilege hardening · STS checks</text>

      <text x="0" y="88" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">ZeroTrust Chat</text>
      <text x="0" y="106" class="sans" font-size="10.2" fill="{t['text2']}">Continuous auth · device risk engine</text>
      <text x="0" y="121" class="sans" font-size="10.2" fill="{t['text2']}">WebSocket defense · Top 10 / 600</text>
    </g>

    <line x1="300" y1="376" x2="300" y2="516" stroke="{t['line']}"/>

    <g transform="translate(322, 384)">
      <circle class="beat" cx="4" cy="-3" r="3" fill="{t['cyan']}" style="animation-delay:.7s"/>
      <text x="14" y="0" class="mono" font-size="9.4" font-weight="800" fill="{t['cyan']}">02 · PIPELINES &amp; PLATFORMS</text>
      <text x="0" y="26" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">StratosOps IDP</text>
      <text x="0" y="44" class="sans" font-size="10.2" fill="{t['text2']}">21-step AWS bootstrap (60m → 30s)</text>
      <text x="0" y="59" class="sans" font-size="10.2" fill="{t['text2']}">Blast Radius S3 teardown · SSL vault</text>

      <text x="0" y="88" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">DevSecOps CI/CD &amp; GitOps</text>
      <text x="0" y="106" class="sans" font-size="10.2" fill="{t['text2']}">Gitleaks · Trivy · OWASP ZAP → ECR</text>
      <text x="0" y="121" class="sans" font-size="10.2" fill="{t['text2']}">Argo CD EKS delivery (15m → &lt;2m)</text>
    </g>

    <line x1="588" y1="376" x2="588" y2="516" stroke="{t['line']}"/>

    <g transform="translate(610, 384)">
      <circle class="beat" cx="4" cy="-3" r="3" fill="{t['violet']}" style="animation-delay:1.4s"/>
      <text x="14" y="0" class="mono" font-size="9.4" font-weight="800" fill="{t['violet']}">03 · AGENTIC &amp; APPLIED AI</text>
      <text x="0" y="26" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">DevOps Agent (Dual-Agent)</text>
      <text x="0" y="44" class="sans" font-size="10.2" fill="{t['text2']}">Infra ⇄ STS Gate ⇄ Deploy FSM</text>
      <text x="0" y="59" class="sans" font-size="10.2" fill="{t['text2']}">82 files · 93 APIs · 663 tests · 7-layer</text>

      <text x="0" y="88" class="sans" font-size="13.5" font-weight="700" fill="{t['text']}">RBQM AI · RxSync OCR</text>
      <text x="0" y="106" class="sans" font-size="10.2" fill="{t['text2']}">59.7k rows · RAG + LangChain SQL</text>
      <text x="0" y="121" class="sans" font-size="10.2" fill="{t['text2']}">Textract + Gemini XML (30m → 30s)</text>
    </g>

    <!-- Quiet Single-Line Bottom Stamp -->
    <line x1="36" y1="534" x2="844" y2="534" stroke="{t['line_hi']}"/>
    <text x="36" y="560" class="mono" font-size="8.6" fill="{t['text2']}">DevOps 10+ mos · Freelance 6 mos · VIT '26 (8.7) · AZ-104 · OCI Pro · SC-900 · AWS CCP</text>
    <text x="844" y="560" text-anchor="end" class="mono" font-size="8.6" fill="{t['muted']}">Also: BlockDAG · YOLOv8 Drone · ML IDS · #259 · Guinness</text>
  </g>
  <rect x="0.5" y="0.5" width="879" height="587" rx="12" stroke="{t['line_hi']}" fill="none"/>
</svg>'''


def main():
    # Remove all old multi-card SVGs cleanly
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()
    for name, t in THEMES.items():
        (OUT_DIR / f"profile-{name}.svg").write_text(build_profile_svg(t), encoding="utf-8")
    print(f"Generated {len(list(OUT_DIR.glob('*.svg')))} unified SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
