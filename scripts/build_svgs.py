from pathlib import Path
from html import escape

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

F_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
F_MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', Consolas, monospace"
F_SERIF = "Georgia, 'Times New Roman', serif"


def px(x: float, y: float, w: float, h: float, c: str) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'


# =====================================================================
# DARK EDITION — EVO 1: TACTICAL ENGINEERING MONOGRAPH + PIXEL CI/CD
# Stark Ink #0d0e11 · Archival Bone #f2efe9 · Razor Crimson #e63946
# =====================================================================

def hero_dark() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="226" viewBox="0 0 880 226" fill="none" role="img" aria-label="Mukesh T — Cloud, DevSecOps and Agentic AI Engineer">
  <defs>
    <pattern id="htD" width="8" height="8" patternUnits="userSpaceOnUse">
      <circle cx="4" cy="4" r="1.2" fill="#e63946" opacity="0.18"/>
    </pattern>
    <pattern id="dgD" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#1e2024" stroke-width="0.9"/>
    </pattern>
    <pattern id="hazD" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="6" height="12" fill="#0d0e11"/>
    </pattern>
    <clipPath id="hClipD"><rect x="1" y="1" width="878" height="224" rx="2"/></clipPath>
    <style>
      .sans{{font-family:{F_SANS};}} .mono{{font-family:{F_MONO};}}
      @keyframes dash{{to{{stroke-dashoffset:-28}}}}
      @keyframes speed{{from{{transform:translateX(-18px)}}to{{transform:translateX(18px)}}}}
      @keyframes sweepX{{0%{{transform:translateX(-260px);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateX(900px);opacity:0}}}}
      @keyframes led{{0%,100%{{opacity:1}}50%{{opacity:.28}}}}
      @keyframes r1{{0%,28%{{opacity:1;transform:translateY(0)}}33%,95%{{opacity:0;transform:translateY(-4px)}}100%{{opacity:1;transform:translateY(0)}}}}
      @keyframes r2{{0%,31%{{opacity:0;transform:translateY(4px)}}35%,61%{{opacity:1;transform:translateY(0)}}66%,100%{{opacity:0;transform:translateY(-4px)}}}}
      @keyframes r3{{0%,64%{{opacity:0;transform:translateY(4px)}}68%,94%{{opacity:1;transform:translateY(0)}}100%{{opacity:0;transform:translateY(-4px)}}}}
      @keyframes rot{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}
      @keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
      .fl{{stroke-dasharray:5 4;animation:dash 1.4s linear infinite}}
      .sl{{animation:speed 2.2s ease-in-out infinite alternate}}
      .sw{{animation:sweepX 4.2s ease-in-out infinite}}
      .led{{animation:led 1.5s ease-in-out infinite}}
      .role1{{animation:r1 9s ease-in-out infinite}}
      .role2{{animation:r2 9s ease-in-out infinite}}
      .role3{{animation:r3 9s ease-in-out infinite}}
      .ret{{transform-origin:674px 104px;animation:rot 16s linear infinite}}
      .cur{{animation:blink .9s steps(1) infinite}}
    </style>
  </defs>

  <g clip-path="url(#hClipD)">
    <rect width="880" height="226" fill="#0d0e11"/>
    <rect width="880" height="226" fill="url(#dgD)" opacity="0.7"/>

    <!-- Top hazard accent bar -->
    <rect width="880" height="5" fill="#e63946"/>
    <rect width="120" height="5" fill="url(#hazD)"/>
    <rect x="760" width="120" height="5" fill="url(#hazD)"/>
    <rect class="sw" y="0" width="220" height="5" fill="#f2efe9" opacity="0.55"/>

    <!-- Serial header strip -->
    <text x="26" y="25" class="mono" font-size="9" font-weight="700" letter-spacing="1.5" fill="#e63946">SPEC // MK-1608  ·  TACTICAL ENGINEERING MONOGRAPH</text>
    <text x="854" y="25" text-anchor="end" class="mono" font-size="8.8" fill="#8b9099">REV.2026.12  ·  LIVE PRODUCTION ARCHITECTURE</text>
    <line x1="26" y1="33" x2="854" y2="33" stroke="#2c2f36"/>

    <!-- Main Hero Split Card -->
    <g transform="translate(26, 43)">
      <rect width="828" height="168" fill="#f2efe9" stroke="#0d0e11" stroke-width="2"/>
      <rect x="466" y="0" width="362" height="168" fill="#121418"/>
      <rect x="466" y="0" width="362" height="168" fill="url(#htD)"/>

      <!-- Subtle kinetic diagonal speed-lines inside dark schematic panel -->
      <g class="sl" stroke="#e63946" stroke-width="1" opacity="0.16">
        <line x1="472" y1="42" x2="824" y2="42"/>
        <line x1="484" y1="104" x2="824" y2="104"/>
        <line x1="468" y1="154" x2="824" y2="154"/>
      </g>

      <!-- Rotating subtle crosshair behind DR schematic -->
      <g class="ret" opacity="0.16">
        <circle cx="674" cy="104" r="56" stroke="#f2efe9" stroke-width="1" stroke-dasharray="10 8" fill="none"/>
      </g>

      <!-- Razor crimson diagonal slash divider -->
      <polygon points="466,0 482,0 452,168 436,168" fill="#e63946"/>

      <!-- Left: Bold Ink Identity -->
      <circle class="led" cx="29" cy="28" r="3.6" fill="#e63946"/>
      <text x="40" y="31.5" class="mono" font-size="9.4" font-weight="800" letter-spacing="1.2" fill="#e63946">SYSTEMS ONLINE · PRODUCTION</text>

      <!-- Slight brutalist offset shadow -->
      <text x="25" y="92" class="sans" font-size="52" font-weight="900" letter-spacing="-2.2" fill="#e63946">MUKESH T</text>
      <text x="22" y="89" class="sans" font-size="52" font-weight="900" letter-spacing="-2.2" fill="#0d0e11">MUKESH T</text>

      <!-- Rotating Role Typewriter -->
      <rect x="24" y="102" width="388" height="24" fill="#0d0e11"/>
      <text x="34" y="117.5" class="mono" font-size="9.6" font-weight="700" fill="#e63946">&gt;</text>
      <g class="role1"><text x="48" y="117.5" class="mono" font-size="9.6" font-weight="600" fill="#f2efe9">Cloud, DevSecOps &amp; Agentic AI Engineer</text></g>
      <g class="role2"><text x="48" y="117.5" class="mono" font-size="9.6" font-weight="600" fill="#f2efe9">Multi-Region AWS · StratosOps IDP · K8s</text></g>
      <g class="role3"><text x="48" y="117.5" class="mono" font-size="9.6" font-weight="600" fill="#f2efe9">Autonomous IaC Agents · IAM Hardening</text></g>
      <rect class="cur" x="386" y="109" width="6" height="10" fill="#e63946"/>

      <!-- Crisp Stamped Badges -->
      <rect x="24" y="135" width="124" height="21" fill="#0d0e11"/>
      <text x="86" y="149" text-anchor="middle" class="mono" font-size="8.4" font-weight="700" fill="#f2efe9">DEVOPS · 10+ MOS</text>
      <rect x="155" y="135" width="110" height="21" fill="#e63946"/>
      <text x="210" y="149" text-anchor="middle" class="mono" font-size="8.4" font-weight="800" fill="#f2efe9">MFA HARDENED</text>
      <rect x="272" y="135" width="100" height="21" fill="none" stroke="#0d0e11" stroke-width="1.6"/>
      <text x="322" y="149" text-anchor="middle" class="mono" font-size="8.4" font-weight="800" fill="#0d0e11">VIT '26 · 8.7</text>

      <!-- Right: Live Animated Multi-Region DR + Agent Schematic -->
      <text x="498" y="24" class="mono" font-size="8.5" font-weight="700" letter-spacing="1" fill="#e63946">DR TOPOLOGY · ap-south-1 ⇄ ap-southeast-1</text>
      <path d="M540 68 Q650 26 762 68" stroke="#f2efe9" stroke-width="1.5" class="fl" fill="none"/>
      <circle r="3.4" fill="#e63946"><animateMotion dur="2.6s" repeatCount="indefinite" path="M540 68 Q650 26 762 68"/></circle>
      <circle r="3.0" fill="#10b981"><animateMotion dur="2.6s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M762 68 Q650 26 540 68"/></circle>

      <rect x="614" y="38" width="76" height="16" fill="#121418" stroke="#e63946" stroke-width="1"/>
      <text x="652" y="49" text-anchor="middle" class="mono" font-size="7.2" font-weight="800" fill="#e63946">ROUTE 53</text>

      <rect x="498" y="68" width="88" height="38" fill="#0d0e11" stroke="#f2efe9" stroke-width="1.3"/>
      <circle class="led" cx="508" cy="79" r="2.4" fill="#10b981"/>
      <text x="546" y="84" text-anchor="middle" class="mono" font-size="8.4" font-weight="800" fill="#f2efe9">PRIMARY</text>
      <text x="542" y="98" text-anchor="middle" class="mono" font-size="7" fill="#a1a1aa">WAF·ECS·RDS</text>

      <rect x="718" y="68" width="88" height="38" fill="#0d0e11" stroke="#e63946" stroke-width="1.3"/>
      <circle class="led" cx="728" cy="79" r="2.4" fill="#e63946" style="animation-delay:.7s"/>
      <text x="766" y="84" text-anchor="middle" class="mono" font-size="8.4" font-weight="800" fill="#e63946">DR · SG</text>
      <text x="762" y="98" text-anchor="middle" class="mono" font-size="7" fill="#a1a1aa">2h RTO / 24h</text>

      <!-- Feedback paths into DevOps Agent -->
      <path d="M542 106 V132 H762 V106" stroke="#64748b" stroke-width="1.2" class="fl" fill="none"/>
      <circle r="2.8" fill="#f2efe9"><animateMotion dur="3.4s" repeatCount="indefinite" path="M542 106 V132 H762 V106"/></circle>
      <rect x="562" y="118" width="180" height="28" fill="#e63946" stroke="#f2efe9" stroke-width="0.9"/>
      <text x="652" y="135.5" text-anchor="middle" class="mono" font-size="8.4" font-weight="800" fill="#f2efe9">DEVOPS AGENT · 28-FSM</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="879" height="225" stroke="#2c2f36" fill="none"/>
</svg>'''


def runner_kpis_dark() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="132" viewBox="0 0 880 132" fill="none" role="img" aria-label="Animated Pixel CI/CD Runner and Key Metrics">
  <defs>
    <style>
      .sans{{font-family:{F_SANS};}} .mono{{font-family:{F_MONO};}}
      @keyframes runner{{0%{{transform:translateX(8px)}}100%{{transform:translateX(798px)}}}}
      @keyframes legBob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-2px)}}}}
      @keyframes gateGlow{{0%,78%,100%{{opacity:0.45}}10%,22%{{opacity:1}}}}
      @keyframes led{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
      .run{{animation:runner 8.4s linear infinite}}
      .bob{{animation:legBob 0.36s steps(2) infinite}}
      .gg{{animation:gateGlow 8.4s ease-in-out infinite}}
      .ld{{animation:led 1.4s steps(1) infinite}}
    </style>
  </defs>
  <rect width="880" height="132" fill="#0d0e11" stroke="#2c2f36"/>

  <!-- Slim 16-bit Pixel CI/CD Runner Easter Egg -->
  <g transform="translate(26, 12)" shape-rendering="crispEdges">
    <rect width="828" height="44" fill="#171226" stroke="#3b2659" stroke-width="1.4"/>
    {px(0, 36, 828, 8, "#10b981")}
    {px(0, 36, 828, 2, "#6ee7b7")}
    <!-- Twinkling sky pixels -->
    {px(64, 9, 3, 3, "#fde047")}{px(320, 7, 2, 2, "#fff")}{px(604, 10, 3, 3, "#7dd3fc")}{px(744, 7, 2, 2, "#fde047")}
    <!-- Checkpoints -->
    <g class="gg" style="animation-delay:1.1s">{px(120, 14, 6, 22, "#f59e0b")}<text x="123" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#fde047">CODE</text></g>
    <g class="gg" style="animation-delay:2.4s">{px(255, 14, 6, 22, "#e63946")}<text x="258" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#fda4af">GITLEAKS</text></g>
    <g class="gg" style="animation-delay:3.8s">{px(395, 14, 6, 22, "#38bdf8")}<text x="398" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#7dd3fc">TRIVY</text></g>
    <g class="gg" style="animation-delay:5.2s">{px(535, 14, 6, 22, "#f59e0b")}<text x="538" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#fde047">OWASP</text></g>
    <g class="gg" style="animation-delay:6.6s">{px(675, 14, 6, 22, "#a78bfa")}<text x="678" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#c4b5fd">ARGO CD</text></g>
    <g>{px(794, 14, 8, 22, "#10b981")}{px(794, 14, 18, 8, "#10b981")}<text x="798" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#6ee7b7">MFA✓</text></g>
    <!-- Walking spiky-haired anime pixel Cloud Engineer + glowing laptop -->
    <g class="run"><g class="bob">
      {px(0, 14, 9, 4, "#ffbe0b")}{px(-1, 16, 11, 2, "#ff9f1c")}
      {px(1, 18, 7, 5, "#ffd7ba")}{px(5, 19, 2, 2, "#111")}
      {px(0, 23, 9, 8, "#1e293b")}{px(2, 25, 5, 3, "#38bdf8")}
      {px(9, 24, 5, 4, "#f8fafc")}{px(10, 25, 3, 2, "#10b981")}
      {px(1, 31, 3, 5, "#0f172a")}{px(5, 31, 3, 5, "#0f172a")}
    </g></g>
  </g>

  <!-- Stark KPI Strip -->
  <g transform="translate(26, 66)">
    <rect width="159" height="56" fill="#14161b" stroke="#2c2f36"/><rect width="42" height="2.4" fill="#e63946"/>
    <text x="14" y="32" class="sans" font-size="25" font-weight="900" fill="#f2efe9">97%</text>
    <text x="14" y="48" class="mono" font-size="7.8" fill="#e63946">PROVISION · 60M→30S</text>

    <rect x="167" width="159" height="56" fill="#14161b" stroke="#2c2f36"/><rect x="167" width="42" height="2.4" fill="#f2efe9"/>
    <text x="181" y="32" class="sans" font-size="25" font-weight="900" fill="#f2efe9">98%</text>
    <text x="181" y="48" class="mono" font-size="7.8" fill="#a1a1aa">OCR SPEEDUP · 30M→30S</text>

    <rect x="334" width="159" height="56" fill="#14161b" stroke="#2c2f36"/><rect x="334" width="42" height="2.4" fill="#e63946"/>
    <text x="348" y="32" class="sans" font-size="25" font-weight="900" fill="#e63946">663</text>
    <text x="348" y="48" class="mono" font-size="7.8" fill="#f2efe9">AGENT TESTS · 92K LOC</text>

    <rect x="501" width="159" height="56" fill="#14161b" stroke="#2c2f36"/><rect x="501" width="42" height="2.4" fill="#10b981"/>
    <text x="515" y="32" class="sans" font-size="25" font-weight="900" fill="#10b981">100%</text>
    <text x="515" y="48" class="mono" font-size="7.8" fill="#10b981">IAM &amp; MFA HARDENED</text>

    <rect x="668" width="160" height="56" fill="#14161b" stroke="#2c2f36"/><rect x="668" width="42" height="2.4" fill="#f2efe9"/>
    <text x="682" y="32" class="sans" font-size="25" font-weight="900" fill="#f2efe9">#259</text>
    <text x="682" y="48" class="mono" font-size="7.8" fill="#a1a1aa">CODEVITA S13 · GLOBAL</text>
  </g>
</svg>'''


def systems_dark() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="238" viewBox="0 0 880 238" fill="none" role="img" aria-label="DevOps Agent Architecture, StratosOps IDP, RBQM AI, IAM Audit and Credentials">
  <defs>
    <style>
      .sans{{font-family:{F_SANS};}} .mono{{font-family:{F_MONO};}}
      @keyframes dash{{to{{stroke-dashoffset:-20}}}}
      @keyframes gp{{0%,100%{{opacity:0.75}}50%{{opacity:1}}}}
      @keyframes bar{{0%{{width:34px}}55%{{width:168px}}100%{{width:34px}}}}
      @keyframes led{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
      @keyframes scanR{{0%{{transform:translateY(0);opacity:0}}15%{{opacity:.12}}85%{{opacity:.12}}100%{{transform:translateY(112px);opacity:0}}}}
      .fl{{stroke-dasharray:4 4;animation:dash 1.2s linear infinite}}
      .gp{{animation:gp 2s ease-in-out infinite}}
      .pbar{{animation:bar 3.8s ease-in-out infinite}}
      .ld{{animation:led 1.5s ease-in-out infinite}}
      .sr{{animation:scanR 4.4s ease-in-out infinite}}
    </style>
  </defs>
  <rect width="880" height="238" fill="#0d0e11" stroke="#2c2f36"/>

  <!-- LEFT: SEC.01 DEVOPS AGENT + STRATOSOPS + RBQM -->
  <g transform="translate(26, 12)">
    <rect width="464" height="214" fill="#121418" stroke="#2c2f36"/>
    <rect width="464" height="25" fill="#e63946"/>
    <text x="12" y="16.5" class="mono" font-size="9" font-weight="800" fill="#f2efe9">SEC.01 // DEVOPS AGENT — DUAL-AGENT ISOLATION</text>
    <text x="452" y="16.5" text-anchor="end" class="mono" font-size="8.2" font-weight="800" fill="#0d0e11">82 FILES · 93 APIS</text>

    <!-- Animated connector lines + dots -->
    <line x1="180" y1="88" x2="196" y2="88" stroke="#e63946" stroke-width="2" class="fl"/>
    <line x1="268" y1="88" x2="284" y2="88" stroke="#10b981" stroke-width="2" class="fl"/>
    <circle r="3" fill="#f2efe9"><animateMotion dur="1.8s" repeatCount="indefinite" path="M180 88 L196 88"/></circle>
    <circle r="3" fill="#10b981"><animateMotion dur="1.8s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M268 88 L284 88"/></circle>

    <rect x="14" y="40" width="166" height="96" fill="#0d0e11" stroke="#f2efe9" stroke-width="1"/>
    <circle class="ld" cx="24" cy="54" r="2.6" fill="#f2efe9"/>
    <text x="33" y="57.5" class="mono" font-size="9.4" font-weight="800" fill="#f2efe9">INFRA AGENT</text>
    <text x="24" y="75" class="mono" font-size="8" fill="#a1a1aa">Bedrock · Gemini · Ollama</text>
    <text x="24" y="90" class="mono" font-size="8" fill="#a1a1aa">20-pt Well-Architected</text>
    <text x="24" y="105" class="mono" font-size="8" fill="#a1a1aa">8-file TF Synth &amp; Heal</text>
    <text x="24" y="122" class="mono" font-size="7.6" font-weight="800" fill="#e63946">NO LIVE AWS WRITES</text>

    <rect class="gp" x="196" y="64" width="72" height="48" fill="#e63946"/>
    <text x="232" y="85" text-anchor="middle" class="mono" font-size="8.2" font-weight="800" fill="#f2efe9">STS</text>
    <text x="232" y="98" text-anchor="middle" class="mono" font-size="7.4" font-weight="800" fill="#0d0e11">HUMAN GATE</text>

    <rect x="284" y="40" width="166" height="96" fill="#0d0e11" stroke="#10b981" stroke-width="1"/>
    <circle class="ld" cx="294" cy="54" r="2.6" fill="#10b981" style="animation-delay:.6s"/>
    <text x="303" y="57.5" class="mono" font-size="9.4" font-weight="800" fill="#10b981">DEPLOY AGENT</text>
    <text x="294" y="75" class="mono" font-size="8" fill="#a1a1aa">32 Tools · 28-State FSM</text>
    <text x="294" y="90" class="mono" font-size="8" fill="#a1a1aa">S3 Lock + Plan Digest TTL</text>
    <text x="294" y="105" class="mono" font-size="8" fill="#a1a1aa">Pinned-SHA TF Apply</text>
    <text x="294" y="122" class="mono" font-size="7.6" font-weight="800" fill="#10b981">3-WAY RECON · JSONL</text>

    <line x1="14" y1="150" x2="450" y2="150" stroke="#2c2f36"/>
    <text x="14" y="169" class="mono" font-size="8.8" font-weight="700" fill="#f2efe9">STRATOSOPS IDP:</text>
    <text x="118" y="169" class="mono" font-size="8.2" fill="#a1a1aa">21-step bootstrap · Blast Radius · SSL Vault</text>
    <rect x="14" y="176" width="168" height="3" fill="#22252b"/>
    <rect class="pbar" x="14" y="176" width="60" height="3" fill="#e63946"/>
    <text x="192" y="180" class="mono" font-size="7.2" fill="#e63946">60m → 30s (97%)</text>

    <text x="14" y="200" class="mono" font-size="8.8" font-weight="700" fill="#e63946">RBQM AI:</text>
    <text x="72" y="200" class="mono" font-size="8.2" fill="#a1a1aa">26 SDTM (59.7k rows) · Bedrock + ChromaDB RAG + SQL</text>
  </g>

  <!-- RIGHT: SEC.02 AUDIT, BUILDS & ROLES -->
  <g transform="translate(502, 12)">
    <rect width="352" height="214" fill="#121418" stroke="#2c2f36"/>
    <rect width="352" height="25" fill="#f2efe9"/>
    <text x="12" y="16.5" class="mono" font-size="9" font-weight="800" fill="#0d0e11">SEC.02 // AUDIT · BUILDS · ROLES</text>

    <!-- Scanning row highlight -->
    <rect class="sr" x="8" y="34" width="336" height="24" fill="#e63946"/>

    <circle class="ld" cx="20" cy="46" r="2.8" fill="#10b981"/>
    <text x="30" y="49.5" class="mono" font-size="8.8" font-weight="700" fill="#10b981">AWS IAM &amp; MFA AUDIT</text>
    <text x="338" y="49.5" text-anchor="end" class="mono" font-size="8" font-weight="700" fill="#10b981">HARDENED</text>

    <line x1="14" y1="61" x2="338" y2="61" stroke="#22252b"/>
    <text x="14" y="79" class="mono" font-size="8.8" font-weight="700" fill="#f2efe9">● ZEROTRUST CHAT</text>
    <text x="338" y="79" text-anchor="end" class="mono" font-size="8" fill="#e63946">TOP 10/600</text>

    <line x1="14" y1="90" x2="338" y2="90" stroke="#22252b"/>
    <text x="14" y="108" class="mono" font-size="8.8" font-weight="700" fill="#f2efe9">● RXSYNC AI OCR</text>
    <text x="338" y="108" text-anchor="end" class="mono" font-size="8" fill="#a1a1aa">TEXTRACT+GEMINI</text>

    <line x1="14" y1="119" x2="338" y2="119" stroke="#22252b"/>
    <text x="14" y="138" class="mono" font-size="8.5" fill="#d4d4d8">DevOps Engineer (Full-Time)</text>
    <text x="338" y="138" text-anchor="end" class="mono" font-size="8.2" fill="#8b9099">10+ mos</text>
    <text x="14" y="157" class="mono" font-size="8.5" fill="#d4d4d8">Freelance DevOps Engineer</text>
    <text x="338" y="157" text-anchor="end" class="mono" font-size="8.2" fill="#8b9099">6 mos</text>

    <line x1="14" y1="170" x2="338" y2="170" stroke="#2c2f36"/>
    <text x="14" y="188" class="mono" font-size="8" font-weight="700" fill="#e63946">AZ-104 · OCI PRO · SC-900 · AZ-900 · AWS CCP</text>
    <text x="14" y="203" class="mono" font-size="7.8" fill="#8b9099">Top 25 aOS · Top 100 BlockDAG · Guinness Record</text>
  </g>
</svg>'''


def footer_dark() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="44" viewBox="0 0 880 44" fill="none" role="img" aria-label="Footer Banner">
  <defs>
    <style>
      .mono{{font-family:{F_MONO};}}
      @keyframes sw{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(900px)}}}}
      .sw{{animation:sw 4.6s linear infinite}}
    </style>
    <clipPath id="fc"><rect width="880" height="44"/></clipPath>
  </defs>
  <g clip-path="url(#fc)">
    <rect width="880" height="44" fill="#0d0e11" stroke="#2c2f36"/>
    <text x="440" y="22" text-anchor="middle" class="mono" font-size="8.6" letter-spacing="0.7" fill="#9ca3af">DEVSECOPS STACK: AWS · AZURE · OCI · KUBERNETES · TERRAFORM · ARGO CD · TRIVY · GITLEAKS · OWASP · LOKI · BEDROCK · GEMINI</text>
    <rect y="35" width="880" height="9" fill="#e63946"/>
    <rect class="sw" y="35" width="160" height="9" fill="#f2efe9" opacity="0.35"/>
  </g>
</svg>'''


# =====================================================================
# LIGHT EDITION — EVO 3: SUNLIT ARCHITECTURAL CLOUD STUDIO
# Cream #f8f2e7 · Forest #1f4b3b · Terracotta #c45d3c · Brass #b8882f
# =====================================================================

def hero_light() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="226" viewBox="0 0 880 226" fill="none" role="img" aria-label="Mukesh T — Cloud, DevSecOps and Agentic AI Engineer">
  <defs>
    <pattern id="dGridL" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="#e5d9c4" stroke-width="0.8"/>
    </pattern>
    <filter id="psL" x="-6%" y="-6%" width="112%" height="125%">
      <feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#2a2117" flood-opacity="0.09"/>
    </filter>
    <clipPath id="hClipL"><rect x="0.5" y="0.5" width="879" height="225" rx="12"/></clipPath>
    <style>
      .serif{{font-family:{F_SERIF};}} .sans{{font-family:{F_SANS};}} .mono{{font-family:{F_MONO};}}
      @keyframes spin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}
      @keyframes dash{{to{{stroke-dashoffset:-24}}}}
      @keyframes led{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
      .sp{{transform-origin:796px 68px;animation:spin 28s linear infinite}}
      .fl{{stroke-dasharray:5 5;animation:dash 1.7s linear infinite}}
      .ld{{animation:led 1.8s ease-in-out infinite}}
    </style>
  </defs>
  <g clip-path="url(#hClipL)">
    <rect width="880" height="226" fill="#f8f2e7"/>
    <rect width="880" height="226" fill="url(#dGridL)" opacity="0.7"/>
    <g class="sp" opacity="0.38">
      <circle cx="796" cy="68" r="64" stroke="#b8882f" stroke-width="1.2" stroke-dasharray="6 10" fill="none"/>
      <circle cx="796" cy="68" r="46" stroke="#c45d3c" stroke-width="1" stroke-dasharray="3 8" fill="none"/>
    </g>

    <circle class="ld" cx="44" cy="30" r="3.4" fill="#1f4b3b"/>
    <text x="54" y="33.5" class="mono" font-size="9.2" font-weight="700" letter-spacing="1.5" fill="#c45d3c">EDITION 2026  ·  CLOUD, DEVSECOPS &amp; AGENTIC AI</text>
    <text x="40" y="84" class="serif" font-size="50" font-weight="700" fill="#1e2b26">Mukesh T</text>
    <text x="42" y="106" class="sans" font-size="13" fill="#4f5e57">Architecting multi-region clouds, self-service platforms &amp; human-gated AI agents.</text>

    <!-- Live Sunlit Architecture Flow Strip (ZERO stray dots!) -->
    <g transform="translate(40, 122)" filter="url(#psL)">
      <rect width="800" height="88" rx="9" fill="#fffdf8" stroke="#d5c6ad" stroke-width="1.2"/>
      <path d="M138 44 H640" stroke="#c45d3c" stroke-width="1.7" class="fl"/>
      <!-- Clean animated motion dots strictly active from t=0 -->
      <circle r="4" fill="#c45d3c">
        <animateMotion dur="3.8s" repeatCount="indefinite" path="M138 44 H640"/>
      </circle>
      <circle r="3.6" fill="#1f4b3b">
        <animateMotion dur="3.8s" keyPoints="0.5;1;0;0.5" keyTimes="0;0.5;0.5;1" calcMode="linear" repeatCount="indefinite" path="M138 44 H640"/>
      </circle>

      <rect x="20" y="16" width="118" height="56" rx="7" fill="#f7efe0" stroke="#c45d3c" stroke-width="1.4"/>
      <text x="79" y="40" text-anchor="middle" class="serif" font-size="12.5" font-weight="700" fill="#1e2b26">StratosOps</text>
      <text x="79" y="57" text-anchor="middle" class="mono" font-size="7.6" fill="#c45d3c">21-STEP · 97%</text>

      <rect x="212" y="16" width="140" height="56" rx="7" fill="#eef4f0" stroke="#1f4b3b" stroke-width="1.4"/>
      <text x="282" y="40" text-anchor="middle" class="serif" font-size="12.5" font-weight="700" fill="#1e2b26">Security Gates</text>
      <text x="282" y="57" text-anchor="middle" class="mono" font-size="7.4" fill="#1f4b3b">IAM·MFA·TRIVY·ZAP</text>

      <rect x="426" y="16" width="140" height="56" rx="7" fill="#faf3e3" stroke="#b8882f" stroke-width="1.4"/>
      <text x="496" y="40" text-anchor="middle" class="serif" font-size="12.5" font-weight="700" fill="#1e2b26">DevOps Agent</text>
      <text x="496" y="57" text-anchor="middle" class="mono" font-size="7.4" fill="#8b6b3e">28-FSM · STS GATE</text>

      <rect x="640" y="16" width="140" height="56" rx="7" fill="#1f4b3b"/>
      <text x="710" y="40" text-anchor="middle" class="serif" font-size="12.5" font-weight="700" fill="#fffdf8">Multi-Region</text>
      <text x="710" y="57" text-anchor="middle" class="mono" font-size="7.4" fill="#e5c882">MUM ⇄ SG · 2H RTO</text>
    </g>
  </g>
  <rect x="0.7" y="0.7" width="878.6" height="224.6" rx="12" stroke="#d5c6ad" stroke-width="1.2" fill="none"/>
</svg>'''


def runner_kpis_light() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="132" viewBox="0 0 880 132" fill="none" role="img" aria-label="Animated CI/CD Journey and Key Metrics">
  <defs>
    <style>
      .serif{{font-family:{F_SERIF};}} .mono{{font-family:{F_MONO};}}
      @keyframes runner{{0%{{transform:translateX(8px)}}100%{{transform:translateX(798px)}}}}
      @keyframes legBob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-2px)}}}}
      .run{{animation:runner 8.4s linear infinite}}
      .bob{{animation:legBob 0.36s steps(2) infinite}}
    </style>
  </defs>
  <rect width="880" height="132" rx="10" fill="#f8f2e7" stroke="#d5c6ad" stroke-width="1.2"/>

  <!-- Warm Daylight Pixel CI/CD Strip -->
  <g transform="translate(26, 12)" shape-rendering="crispEdges">
    <rect width="828" height="44" fill="#efe4d0" stroke="#cbbba0" stroke-width="1.2"/>
    {px(0, 36, 828, 8, "#1f4b3b")}
    {px(0, 36, 828, 2, "#3b755f")}
    {px(120, 14, 6, 22, "#c45d3c")}<text x="123" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#8f3d23">CODE</text>
    {px(255, 14, 6, 22, "#b8882f")}<text x="258" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#7c5a1b">GITLEAKS</text>
    {px(395, 14, 6, 22, "#1f4b3b")}<text x="398" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#1f4b3b">TRIVY</text>
    {px(535, 14, 6, 22, "#c45d3c")}<text x="538" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#8f3d23">OWASP</text>
    {px(675, 14, 6, 22, "#b8882f")}<text x="678" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#7c5a1b">ARGO CD</text>
    {px(794, 14, 8, 22, "#1f4b3b")}{px(794, 14, 18, 8, "#1f4b3b")}<text x="798" y="10" text-anchor="middle" class="mono" font-size="6.8" font-weight="800" fill="#1f4b3b">MFA✓</text>
    <g class="run"><g class="bob">
      {px(0, 14, 9, 4, "#c45d3c")}{px(1, 18, 7, 5, "#f2c6a0")}
      {px(0, 23, 9, 8, "#1f4b3b")}{px(9, 24, 5, 4, "#fffdf8")}{px(10, 25, 3, 2, "#b8882f")}
      {px(1, 31, 3, 5, "#23302b")}{px(5, 31, 3, 5, "#23302b")}
    </g></g>
  </g>

  <!-- Open Serif KPI Strip -->
  <g transform="translate(40, 68)">
    <text x="76" y="31" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="#c45d3c">97%</text><text x="76" y="48" text-anchor="middle" class="mono" font-size="8" fill="#5e6862">PROVISION CUT</text>
    <line x1="160" y1="8" x2="160" y2="50" stroke="#d5c6ad"/>
    <text x="240" y="31" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="#1f4b3b">98%</text><text x="240" y="48" text-anchor="middle" class="mono" font-size="8" fill="#5e6862">OCR SPEEDUP</text>
    <line x1="320" y1="8" x2="320" y2="50" stroke="#d5c6ad"/>
    <text x="400" y="31" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="#1e2b26">663</text><text x="400" y="48" text-anchor="middle" class="mono" font-size="8" fill="#5e6862">AGENT TESTS</text>
    <line x1="480" y1="8" x2="480" y2="50" stroke="#d5c6ad"/>
    <text x="560" y="31" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="#1f4b3b">100%</text><text x="560" y="48" text-anchor="middle" class="mono" font-size="8" fill="#5e6862">MFA HARDENED</text>
    <line x1="640" y1="8" x2="640" y2="50" stroke="#d5c6ad"/>
    <text x="720" y="31" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="#b8882f">#259</text><text x="720" y="48" text-anchor="middle" class="mono" font-size="8" fill="#5e6862">CODEVITA S13</text>
  </g>
</svg>'''


def systems_light() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="238" viewBox="0 0 880 238" fill="none" role="img" aria-label="Selected Systems, Security Audit, Experience and Certifications">
  <defs>
    <style>
      .serif{{font-family:{F_SERIF};}} .sans{{font-family:{F_SANS};}} .mono{{font-family:{F_MONO};}}
      @keyframes bar{{0%{{width:34px}}55%{{width:168px}}100%{{width:34px}}}}
      .pbar{{animation:bar 3.8s ease-in-out infinite}}
    </style>
  </defs>
  <rect width="880" height="238" rx="10" fill="#fffdf8" stroke="#d5c6ad" stroke-width="1.2"/>

  <g transform="translate(36, 36)">
    <text x="0" y="0" class="serif" font-size="16" font-weight="700" fill="#1e2b26">DevOps Agent</text>
    <text x="384" y="0" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#1f4b3b">92K LOC · 663 TESTS</text>
    <text x="0" y="18" class="sans" font-size="10.8" fill="#4f5e57">Dual-agent Infra + STS-gated Deploy FSM · 32 tools · 7-layer guardrails.</text>
    <line x1="0" y1="34" x2="384" y2="34" stroke="#e6dcc9"/>

    <text x="0" y="60" class="serif" font-size="16" font-weight="700" fill="#1e2b26">StratosOps IDP</text>
    <text x="384" y="60" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#c45d3c">21 STEPS · 97%</text>
    <text x="0" y="78" class="sans" font-size="10.8" fill="#4f5e57">Headless AWS bootstrap, Blast Radius teardown &amp; Cert Spectrum SSL.</text>
    <rect x="0" y="87" width="168" height="3" rx="1.5" fill="#e6dcc9"/>
    <rect class="pbar" x="0" y="87" width="60" height="3" rx="1.5" fill="#c45d3c"/>
    <line x1="0" y1="100" x2="384" y2="100" stroke="#e6dcc9"/>

    <text x="0" y="128" class="serif" font-size="16" font-weight="700" fill="#1e2b26">Risk-Based Quality Mgmt Dashboard</text>
    <text x="384" y="128" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#b8882f">59.7K ROWS</text>
    <text x="0" y="146" class="sans" font-size="10.8" fill="#4f5e57">26 SDTM datasets · Bedrock Claude 3 + ChromaDB RAG + SQL Agent.</text>
    <text x="0" y="176" class="mono" font-size="8.2" font-weight="700" fill="#8b6b3e">ROLE-ONLY · ZERO COMPANY NAMES · PUBLIC PORTFOLIO</text>
  </g>

  <line x1="444" y1="22" x2="444" y2="216" stroke="#e6dcc9"/>

  <g transform="translate(466, 36)">
    <text x="0" y="0" class="serif" font-size="16" font-weight="700" fill="#1e2b26">AWS IAM &amp; MFA Security Audit</text>
    <text x="378" y="0" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#1f4b3b">HARDENED</text>
    <text x="0" y="18" class="sans" font-size="10.8" fill="#4f5e57">Complete account user review, MFA enforcement &amp; least-privilege fixes.</text>
    <line x1="0" y1="34" x2="378" y2="34" stroke="#e6dcc9"/>

    <text x="0" y="60" class="serif" font-size="16" font-weight="700" fill="#1e2b26">ZeroTrust Chat · RxSync OCR</text>
    <text x="378" y="60" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="#c45d3c">98% FASTER</text>
    <text x="0" y="78" class="sans" font-size="10.8" fill="#4f5e57">ZTA chat (Top 10/600) &amp; Textract + Gemini healthcare XML pipeline.</text>
    <line x1="0" y1="100" x2="378" y2="100" stroke="#e6dcc9"/>

    <text x="0" y="128" class="serif" font-size="15" font-weight="700" fill="#1e2b26">Experience &amp; Credentials</text>
    <text x="0" y="148" class="mono" font-size="8.4" fill="#4f5e57">DevOps (10+ mos) · Freelance (6 mos) · VIT '26 (8.7 CGPA)</text>
    <text x="0" y="166" class="mono" font-size="8.2" font-weight="700" fill="#1f4b3b">AZ-104 · OCI PRO · SC-900 · AZ-900 · AWS CCP</text>
    <text x="0" y="182" class="mono" font-size="8" fill="#8b6b3e">Top 25 aOS · Top 100 BlockDAG · Guinness Record</text>
  </g>
</svg>'''


def footer_light() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="44" viewBox="0 0 880 44" fill="none" role="img" aria-label="Footer Banner">
  <defs>
    <style>
      .mono{{font-family:{F_MONO};}}
      @keyframes sw{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(900px)}}}}
      .sw{{animation:sw 4.6s linear infinite}}
    </style>
    <clipPath id="fcL"><rect width="880" height="44" rx="8"/></clipPath>
  </defs>
  <g clip-path="url(#fcL)">
    <rect width="880" height="44" rx="8" fill="#f8f2e7" stroke="#d5c6ad" stroke-width="1.2"/>
    <text x="440" y="22" text-anchor="middle" class="mono" font-size="8.6" letter-spacing="0.7" fill="#4f5e57">DEVSECOPS STACK: AWS · AZURE · OCI · KUBERNETES · TERRAFORM · ARGO CD · TRIVY · GITLEAKS · OWASP · LOKI · BEDROCK · GEMINI</text>
    <rect y="36" width="880" height="8" fill="#1f4b3b"/>
    <rect class="sw" y="36" width="160" height="8" fill="#e5c882" opacity="0.55"/>
  </g>
</svg>'''


def main():
    # Clean old v1 SVGs so assets/ stays spotless
    for old in OUT_DIR.glob("*.svg"):
        old.unlink()

    files = {
        "hero-dark.svg": hero_dark(),
        "hero-light.svg": hero_light(),
        "runner-kpis-dark.svg": runner_kpis_dark(),
        "runner-kpis-light.svg": runner_kpis_light(),
        "systems-dark.svg": systems_dark(),
        "systems-light.svg": systems_light(),
        "footer-dark.svg": footer_dark(),
        "footer-light.svg": footer_light(),
    }
    for fname, content in files.items():
        (OUT_DIR / fname).write_text(content, encoding="utf-8")
    print(f"Generated {len(files)} production SVGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
