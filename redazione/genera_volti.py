"""Genera i volti dei sette agenti di Nexus 0.01 (SVG animati) e la galleria.

Palette di testata (pipeline/): fondo #121212, testo #E6E6E6, grigio #B8C2C8,
UN SOLO accento ciano #00BFFF. Ogni agente ha una testa-schermo e un unico
segno sullo schermo, preso dalla sua scheda in schede-agenti.md.
Luce costante (manuale §8): le animazioni muovono il segno, non schiariscono.

Uso:  python3 redazione/genera_volti.py
Esce: redazione/volti/<id>.svg  e  redazione/index.html
"""
from pathlib import Path

BG, INK, MUTED, ACCENT = "#121212", "#E6E6E6", "#B8C2C8", "#00BFFF"
BODY, BEZEL, SCREEN, LINE = "#1C1C1C", "#262626", "#0A0A0A", "#2E2E2E"
SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'DejaVu Sans Mono', monospace"

# Schermo: x 90..390, y 70..290 (300x220), centro (240, 180)
CX, CY = 240, 180


def glyph_filo():
    return f"""
    <text x="150" y="200" font-family="{MONO}" font-size="44" fill="{MUTED}">&gt;</text>
    <rect x="196" y="150" width="22" height="58" fill="{ACCENT}">
      <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.55;1" dur="1.1s" repeatCount="indefinite"/>
    </rect>"""


def glyph_cassius():
    return f"""
    <circle cx="{CX}" cy="{CY}" r="74" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="6 7" opacity="0.55">
      <animateTransform attributeName="transform" type="rotate" from="0 {CX} {CY}" to="360 {CX} {CY}" dur="40s" repeatCount="indefinite"/>
    </circle>
    <path d="M200 182 L230 212 L286 148" fill="none" stroke="{ACCENT}" stroke-width="11"
          stroke-linecap="square" stroke-linejoin="miter" stroke-dasharray="130" stroke-dashoffset="130">
      <animate attributeName="stroke-dashoffset" values="130;0;0;130" keyTimes="0;0.35;0.9;1" dur="5s" repeatCount="indefinite"/>
    </path>"""


def glyph_ambrose():
    lines = "".join(
        f'<line x1="130" y1="{y}" x2="350" y2="{y}" stroke="{LINE}" stroke-width="2"/>'
        for y in range(110, 270, 22)
    )
    return f"""
    {lines}
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 -44; 0 44; 0 -44" dur="9s" repeatCount="indefinite"/>
      <rect x="318" y="150" width="14" height="44" fill="{ACCENT}" opacity="0.35"/>
      <text x="{CX}" y="205" text-anchor="middle" font-family="Georgia, 'DejaVu Serif', serif"
            font-size="78" fill="{ACCENT}">§</text>
    </g>"""


def glyph_lucien():
    rings = "".join(
        f"""<circle cx="{CX}" cy="{CY}" r="8" fill="none" stroke="{ACCENT}" stroke-width="2">
          <animate attributeName="r" values="8;92" dur="3s" begin="{b}s" repeatCount="indefinite"/>
          <animate attributeName="opacity" values="0.8;0" dur="3s" begin="{b}s" repeatCount="indefinite"/>
        </circle>"""
        for b in (0, 1, 2)
    )
    return f"""
    <line x1="110" y1="{CY}" x2="370" y2="{CY}" stroke="{LINE}" stroke-width="2"/>
    <line x1="{CX}" y1="84" x2="{CX}" y2="276" stroke="{LINE}" stroke-width="2"/>
    {rings}
    <circle cx="{CX}" cy="{CY}" r="9" fill="{ACCENT}"/>
    <circle cx="306" cy="132" r="4" fill="{MUTED}">
      <animate attributeName="opacity" values="0;0;1;0" keyTimes="0;0.6;0.7;1" dur="3s" repeatCount="indefinite"/>
    </circle>"""


def glyph_vesper():
    return f"""
    <defs>
      <linearGradient id="raggio" x1="0" x2="1">
        <stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/>
        <stop offset="0.5" stop-color="{ACCENT}" stop-opacity="1"/>
        <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
      </linearGradient>
      <filter id="alone" x="-20%" y="-400%" width="140%" height="900%"><feGaussianBlur stdDeviation="3"/></filter>
    </defs>
    <g>
      <animateTransform attributeName="transform" type="translate" values="-70 0; 70 0; -70 0" dur="7s" repeatCount="indefinite"/>
      <rect x="160" y="{CY - 3}" width="160" height="6" fill="url(#raggio)" filter="url(#alone)"/>
      <rect x="170" y="{CY - 1}" width="140" height="2" fill="url(#raggio)"/>
    </g>"""


def glyph_pascal():
    return f"""
    <polyline points="120,96 120,262 362,262" fill="none" stroke="{LINE}" stroke-width="2"/>
    <polyline points="128,240 166,232 200,238 236,206 270,212 304,170 346,128"
              fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linejoin="round"
              stroke-dasharray="320" stroke-dashoffset="320">
      <animate attributeName="stroke-dashoffset" values="320;0;0;320" keyTimes="0;0.5;0.92;1" dur="6s" repeatCount="indefinite"/>
    </polyline>
    <circle cx="346" cy="128" r="6" fill="{ACCENT}">
      <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.45;0.5;0.92;1" dur="6s" repeatCount="indefinite"/>
    </circle>"""


def glyph_zephyr():
    pts = [(150, 120, 0.0), (318, 240, 0.7), (206, 236, 1.3), (300, 112, 1.9),
           (CX, CY, 2.4), (170, 196, 3.0), (334, 176, 3.5)]
    sparks = "".join(
        f"""<g transform="translate({x} {y})" opacity="0">
          <animate attributeName="opacity" values="0;1;0" dur="0.9s" begin="{b}s;{b + 4.2}s" fill="freeze"/>
          <path d="M0 -14 L3 -3 L14 0 L3 3 L0 14 L-3 3 L-14 0 L-3 -3 Z" fill="{ACCENT}"/>
        </g>"""
        for x, y, b in pts
    )
    return f"""
    <path d="M100 270 Q 200 210 {CX} {CY}" fill="none" stroke="{LINE}" stroke-width="2"/>
    <path d="M380 80 Q 280 150 {CX} {CY}" fill="none" stroke="{LINE}" stroke-width="2"/>
    <g>{sparks}<animate attributeName="opacity" values="1" dur="8.4s" repeatCount="indefinite"/></g>
    <g transform="translate({CX} {CY})">
      <path d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5 Z" fill="{ACCENT}">
        <animateTransform attributeName="transform" type="scale" values="0.6;1.15;0.6" dur="2.1s" repeatCount="indefinite"/>
      </path>
    </g>"""


AGENTI = [
    dict(id="filo", nome="FILO", detto="lo Stagista", funzione="Coordinamento", badge="STAGISTA",
         motto="Prime versioni di tutto. Il via libera non è suo.", glyph=glyph_filo),
    dict(id="lucien", nome="LUCIEN", detto="detto Lupo · l'Inviato", funzione="Scout", badge="INVIATO",
         motto="Torna con più materiale del richiesto. E una cosa che nessuno aveva chiesto.", glyph=glyph_lucien),
    dict(id="cassius", nome="CASSIUS", detto="detto Visto · il Revisore", funzione="Check", badge="REVISORE",
         motto="Non alza la voce: abbassa le frasi. APPROVED o EDITABILE.", glyph=glyph_cassius),
    dict(id="ambrose", nome="AMBROSE", detto="l'Archivista", funzione="Vault", badge="ARCHIVIO",
         motto="Ciò che non è registrato, non è successo.", glyph=glyph_ambrose),
    dict(id="pascal", nome="PASCAL", detto="detto Sigma · l'Analista", funzione="Index", badge="ANALISTA",
         motto="Parla solo quando i dati bastano. «Non lo sappiamo ancora» è una risposta.", glyph=glyph_pascal),
    dict(id="vesper", nome="VESPER", detto="la Regista", funzione="Lens", badge="REGIA",
         motto="Giudica dal percorso dell'occhio. Sa dire «togli».", glyph=glyph_vesper),
    dict(id="zephyr", nome="ZEPHYR", detto="detto Lampo · le Deviazioni", funzione="Spark", badge="DEVIAZIONI",
         motto="Nove idee su dieci inutilizzabili. La decima è il motivo per cui esiste.", glyph=glyph_zephyr),
]


def volto(a, standalone=True):
    ns = ' xmlns="http://www.w3.org/2000/svg"' if standalone else ""
    badge_w = 22 + 11 * len(a["badge"])
    return f"""<svg{ns} viewBox="0 0 480 600" width="480" height="600" role="img" aria-label="{a['nome']}, {a['detto']}">
  <rect width="480" height="600" fill="{BG}"/>
  <!-- spalle e collo -->
  <path d="M60 470 Q 60 380 160 368 L 320 368 Q 420 380 420 470 L 420 600 L 60 600 Z" fill="{BODY}"/>
  <rect x="214" y="306" width="52" height="66" fill="{BODY}"/>
  <!-- badge -->
  <rect x="{300 - badge_w / 2:.0f}" y="410" width="{badge_w}" height="30" rx="3" fill="none" stroke="{MUTED}" stroke-width="1.5"/>
  <text x="300" y="430" text-anchor="middle" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{MUTED}">{a['badge']}</text>
  <!-- testa-schermo -->
  <rect x="72" y="52" width="336" height="256" rx="22" fill="{BEZEL}"/>
  <rect x="90" y="70" width="300" height="220" rx="10" fill="{SCREEN}"/>
  <clipPath id="schermo-{a['id']}"><rect x="90" y="70" width="300" height="220" rx="10"/></clipPath>
  <g clip-path="url(#schermo-{a['id']})">{a['glyph']()}
  </g>
  <!-- targhetta -->
  <text x="240" y="512" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="40" letter-spacing="6" fill="{INK}">{a['nome']}</text>
  <text x="240" y="544" text-anchor="middle" font-family="{SANS}" font-size="18" fill="{MUTED}">{a['detto']}</text>
  <text x="240" y="574" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{ACCENT}">FUNZIONE · {a['funzione'].upper()}</text>
</svg>
"""


def galleria():
    carte = "\n".join(
        f"""  <figure>
{volto(a, standalone=False)}
    <figcaption>{a['motto']}</figcaption>
  </figure>"""
        for a in AGENTI
    )
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>La redazione di Nexus 0.01 — i sette agenti</title>
<style>
  :root {{ color-scheme: dark; }}
  body {{ margin: 0; background: {BG}; color: {INK}; font-family: {SANS}; }}
  header {{ max-width: 1100px; margin: 0 auto; padding: 48px 24px 8px; }}
  h1 {{ font-size: 28px; letter-spacing: 1px; margin: 0 0 8px; }}
  h1 span {{ color: {ACCENT}; }}
  header p {{ color: {MUTED}; margin: 0; max-width: 64ch; line-height: 1.5; }}
  main {{ max-width: 1100px; margin: 0 auto; padding: 24px; display: grid;
         grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 24px; }}
  figure {{ margin: 0; background: #161616; border: 1px solid #222; border-radius: 12px; overflow: hidden; }}
  figure svg {{ width: 100%; height: auto; display: block; }}
  figcaption {{ padding: 12px 16px 16px; color: {MUTED}; font-size: 14px; line-height: 1.45; }}
  .ritratto {{ max-width: 1100px; margin: 0 auto; padding: 16px 24px 0; }}
  .ritratto img {{ width: 100%; height: auto; border-radius: 12px; display: block; }}
  .ritratto p {{ color: {MUTED}; font-size: 14px; }}
  footer {{ max-width: 1100px; margin: 0 auto; padding: 8px 24px 48px; color: {MUTED}; font-size: 13px; }}
  @media (prefers-reduced-motion: reduce) {{ svg * {{ animation: none !important; }} }}
</style>
</head>
<body>
<header>
  <h1>La redazione di Nexus 0.01<span>.</span></h1>
  <p>Sette agenti AI, un direttore umano. Ognuno ha una testa-schermo e un solo segno: il segno è il suo lavoro.
  Chi scrive non si approva da solo; chi calcola non registra; chi registra non calcola.</p>
</header>
<section class="ritratto"><img src="ritratto-redazione.webp" alt="Ritratto illustrato della redazione: Ambrose con l'orologio da taschino, Cassius con il timbro rosso, Vesper con gli occhiali-obiettivo, Lucien con il binocolo, Filo con la cartellina, Pascal con il quaderno del grafico, Zephyr con il fiammifero acceso.">
<p>Il ritratto della redazione (immagine generata con IA, dichiarata come tale). Da sinistra: Ambrose, Lucien, Cassius, Filo, Vesper, Pascal, Zephyr. Sotto, le teste-schermo: il segno di lavoro di ciascuno.</p></section>
<main>
{carte}
</main>
<footer>Il Direttore non è disegnato: l'umano non si illustra, si cita (manuale §3.3). Volti generati da <code>redazione/genera_volti.py</code>.</footer>
</body>
</html>
"""


def main():
    qui = Path(__file__).resolve().parent
    (qui / "volti").mkdir(exist_ok=True)
    for a in AGENTI:
        (qui / "volti" / f"{a['id']}.svg").write_text(volto(a), encoding="utf-8")
    (qui / "index.html").write_text(galleria(), encoding="utf-8")
    print(f"{len(AGENTI)} volti + galleria scritti in {qui}")


if __name__ == "__main__":
    main()
