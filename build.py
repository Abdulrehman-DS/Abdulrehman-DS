"""Build the banner and project cards in assets/, in a light and a dark version.

Edit the text below, then run:  python build.py
"""
from html import escape
from pathlib import Path

ASSETS = Path(__file__).parent / "assets"
FONT = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"

THEMES = {
    "dark": dict(bg="#0f1b31", bg2="#13294b", border="#2b4570", title="#f8fafc",
                 text="#d5deea", muted="#9fb0c6", blue="#60a5fa", teal="#2dd4bf"),
    "light": dict(bg="#ffffff", bg2="#eef4fc", border="#c9d7e8", title="#0f172a",
                  text="#334155", muted="#56657a", blue="#2563eb", teal="#0f766e"),
}

NAME = "Abdulrahman Mughal"
TAGLINE = "Data science, AI and automation"

# file name: label, title, two description lines, key number, what it means, tools
CARDS = {
    "bone-fracture": ("DEEP LEARNING", "Bone Fracture Classification",
        "Detects fractures in cropped X-ray images", "and predicts which of five types it is.",
        "94.5%", "fracture accuracy, 65.2% on six classes", "PyTorch · timm · OpenCV"),
    "supplyguard": ("DATA ANALYTICS", "SupplyGuard Saudi",
        "Dashboard that scores the supply risk of Saudi", "food imports and simulates disruptions.",
        "5", "food commodities tracked by supplier", "Python · Streamlit · scikit-learn"),
    "email-assistant": ("AI AUTOMATION", "AI Email Assistant",
        "Sorts Gmail with an LLM, sends alerts and", "drafts replies for a person to approve.",
        "95.8%", "of fields correct on 20 synthetic emails", "n8n · Groq · Google Sheets"),
    "world-cup": ("MACHINE LEARNING", "World Cup 2026 Predictor",
        "Learns from about 50,000 past matches to", "estimate each team's chance of winning.",
        "10,000", "simulated tournaments", "Python · pandas · scikit-learn"),
    "bitcoin": ("TIME SERIES", "Bitcoin Price Prediction",
        "Tests whether three models can beat the guess", "that tomorrow's price equals today's.",
        "464", "test days, and no model clearly beat it", "TensorFlow · statsmodels"),
    "telegram": ("AI AUTOMATION", "Telegram Task Assistant",
        "Turns everyday messages into saved tasks", "and sends reminders when they are due.",
        "2", "workflows: one for tasks, one for reminders", "n8n · Docker · Groq"),
}

ICONS = {
    'bone-fracture': '<g transform="rotate(-35 60 50)"><g fill="{blue}" stroke="{blue}" stroke-width="7"><circle cx="12" cy="40" r="11"/><circle cx="12" cy="60" r="11"/><circle cx="108" cy="40" r="11"/><circle cx="108" cy="60" r="11"/><rect x="14" y="41" width="92" height="18"/></g><g fill="{bg}"><circle cx="12" cy="40" r="11"/><circle cx="12" cy="60" r="11"/><circle cx="108" cy="40" r="11"/><circle cx="108" cy="60" r="11"/><rect x="14" y="41" width="92" height="18"/></g><path d="M66 34 56 46 65 53 54 67" fill="none" stroke="{teal}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></g>',
    'supplyguard': '<path d="M60 50L8 14" stroke="{blue}" stroke-width="2.5" opacity=".7"/><circle cx="8" cy="14" r="7" fill="{blue}"/><path d="M60 50L4 50" stroke="{blue}" stroke-width="2.5" opacity=".7"/><circle cx="4" cy="50" r="7" fill="{blue}"/><path d="M60 50L12 88" stroke="{blue}" stroke-width="2.5" opacity=".7"/><circle cx="12" cy="88" r="7" fill="{blue}"/><path d="M60 50L112 18" stroke="{blue}" stroke-width="2.5" opacity=".7"/><circle cx="112" cy="18" r="7" fill="{blue}"/><path d="M60 50L114 80" stroke="{blue}" stroke-width="2.5" opacity=".7"/><circle cx="114" cy="80" r="7" fill="{blue}"/><circle cx="60" cy="50" r="26" fill="{teal}" opacity=".15"/><circle cx="60" cy="50" r="14" fill="{teal}"/>',
    'email-assistant': '<rect x="6" y="18" width="96" height="66" rx="8" fill="none" stroke="{blue}" stroke-width="4"/><path d="M9 24 54 56 99 24" fill="none" stroke="{blue}" stroke-width="4" stroke-linejoin="round"/><circle cx="102" cy="80" r="17" fill="{bg}" stroke="{teal}" stroke-width="4"/><path d="M94 80l6 6 11-12" fill="none" stroke="{teal}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    'world-cup': '<g fill="none" stroke-width="3.5"><path d="M4 8H34V32H4M4 60H34V84H4" stroke="{blue}"/><path d="M34 20H66V72H34" stroke="{blue}"/><path d="M66 46H92" stroke="{teal}"/></g><circle cx="104" cy="46" r="11" fill="{teal}"/>',
    'bitcoin': '<path d="M0.0,66.6 L1.6,61.5 L3.1,61.9 L4.7,57.4 L6.2,64.1 L7.8,72.9 L9.4,61.2 L10.9,60.3 L12.5,47.0 L14.0,43.8 L15.6,34.8 L17.1,34.5 L18.7,29.7 L20.3,26.1 L21.8,31.4 L23.4,31.6 L24.9,30.8 L26.5,32.8 L28.1,29.0 L29.6,31.4 L31.2,26.0 L32.7,14.8 L34.3,14.0 L35.8,15.3 L37.4,13.8 L39.0,20.1 L40.5,12.6 L42.1,17.1 L43.6,17.4 L45.2,28.2 L46.8,23.8 L48.3,17.5 L49.9,16.2 L51.4,22.5 L53.0,19.2 L54.5,8.0 L56.1,22.3 L57.7,26.7 L59.2,27.7 L60.8,22.0 L62.3,30.1 L63.9,30.5 L65.5,45.9 L67.0,61.0 L68.6,52.3 L70.1,48.7 L71.7,50.2 L73.2,59.2 L74.8,54.9 L76.4,56.6 L77.9,53.3 L79.5,51.9 L81.0,44.3 L82.6,54.9 L84.2,55.8 L85.7,71.0 L87.3,82.6 L88.8,83.2 L90.4,85.7 L91.9,84.1 L93.5,83.8 L95.1,83.3 L96.6,77.9 L98.2,84.8 L99.7,86.9 L101.3,86.1 L102.9,79.3 L104.4,75.0 L106.0,72.8 L107.5,71.4 L109.1,69.7 L110.6,66.7 L112.2,68.9 L113.8,71.0 L115.3,75.5 L116.9,86.4 L118.4,92.0 L120.0,87.8" fill="none" stroke="{teal}" stroke-width="3" stroke-linejoin="round"/><path d="M0 98H120" stroke="{blue}" stroke-width="2" stroke-dasharray="5 5"/>',
    'telegram': '<path d="M14 10H92a10 10 0 0 1 10 10V58a10 10 0 0 1-10 10H40L20 86V68H14A10 10 0 0 1 4 58V20A10 10 0 0 1 14 10Z" fill="none" stroke="{blue}" stroke-width="4" stroke-linejoin="round"/><g stroke-width="4" stroke-linecap="round" fill="none"><path d="M20 30l5 5 9-10M20 50l5 5 9-10" stroke="{teal}"/><path d="M46 31H86M46 51H74" stroke="{blue}"/></g>',
}

# Bitcoin closing prices, drawn as the banner's line
PRICE_LINE = "M610.0,250.0 L614.6,249.1 L619.1,247.8 L623.7,249.6 L628.3,249.9 L632.9,244.0 L637.4,238.7 L642.0,237.7 L646.6,240.7 L651.2,236.4 L655.7,239.7 L660.3,235.5 L664.9,230.6 L669.5,229.9 L674.0,225.3 L678.6,230.3 L683.2,227.7 L687.8,231.8 L692.3,231.0 L696.9,230.9 L701.5,233.3 L706.0,226.2 L710.6,224.9 L715.2,225.3 L719.8,226.4 L724.3,226.5 L728.9,227.0 L733.5,232.9 L738.1,233.3 L742.6,233.4 L747.2,231.2 L751.8,231.4 L756.4,230.7 L760.9,226.6 L765.5,218.0 L770.1,214.0 L774.7,212.8 L779.2,211.9 L783.8,201.4 L788.4,204.0 L792.9,204.4 L797.5,195.6 L802.1,205.7 L806.7,204.5 L811.2,200.3 L815.8,187.2 L820.4,177.6 L825.0,157.7 L829.5,158.7 L834.1,153.0 L838.7,155.5 L843.3,170.0 L847.8,166.1 L852.4,168.1 L857.0,159.7 L861.6,155.4 L866.1,152.9 L870.7,160.3 L875.3,170.7 L879.8,175.4 L884.4,163.2 L889.0,158.1 L893.6,183.0 L898.1,176.7 L902.7,164.7 L907.3,175.9 L911.9,172.3 L916.4,164.6 L921.0,168.5 L925.6,161.4 L930.2,157.6 L934.7,156.6 L939.3,117.9 L943.9,104.8 L948.4,108.1 L953.0,98.1 L957.6,109.8 L962.2,106.1 L966.7,110.4 L971.3,94.0 L975.9,99.5 L980.5,108.2 L985.0,107.5 L989.6,125.3 L994.2,134.5 L998.8,125.6 L1003.3,132.0 L1007.9,127.0 L1012.5,112.4 L1017.1,106.2 L1021.6,95.7 L1026.2,79.7 L1030.8,90.5 L1035.3,85.2 L1039.9,96.9 L1044.5,90.5 L1049.1,72.4 L1053.6,68.6 L1058.2,68.1 L1062.8,70.7 L1067.4,77.4 L1071.9,86.5 L1076.5,80.0 L1081.1,72.7 L1085.7,75.0 L1090.2,60.0 L1094.8,88.2 L1099.4,78.6 L1104.0,95.3 L1108.5,114.8 L1113.1,117.0 L1117.7,117.2 L1122.2,125.9 L1126.8,122.5 L1131.4,114.0 L1136.0,108.7 L1140.5,121.4 L1145.1,162.9 L1149.7,156.8 L1154.3,157.3 L1158.8,159.2 L1163.4,152.1 L1168.0,160.9 L1172.6,150.9 L1177.1,141.7 L1181.7,141.2 L1186.3,136.5 L1190.9,141.0 L1195.4,146.4 L1200.0,170.2"


def card(name, t):
    label, title, line1, line2, number, meaning, tools = map(escape, CARDS[name])
    icon = ICONS[name].format(**t)
    number_width = sum(6 if c in ".," else 18 if c == "%" else 12.6 for c in number)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 196" role="img" aria-label="{title}">
<rect x="1" y="1" width="418" height="194" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.5"/>
<g transform="translate(336 20) scale(.5)">{icon}</g>
<g font-family="{FONT}">
<text x="24" y="35" font-size="12" font-weight="700" letter-spacing="1.2" fill="{t['teal']}">{label}</text>
<text x="24" y="63" font-size="21" font-weight="700" fill="{t['title']}">{title}</text>
<text x="24" y="92" font-size="16" fill="{t['text']}">{line1}</text>
<text x="24" y="113" font-size="16" fill="{t['text']}">{line2}</text>
<text x="24" y="149" font-size="22" font-weight="700" fill="{t['blue']}">{number}</text>
<text x="{24 + number_width + 8:.0f}" y="149" font-size="14.5" fill="{t['text']}">{meaning}</text>
<text x="24" y="176" font-size="13.5" fill="{t['muted']}">{tools}</text>
</g></svg>
"""


def banner(t):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 170" role="img" aria-label="{NAME}, {TAGLINE}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="{t['blue']}" stop-opacity=".2"/><stop offset="1" stop-color="{t['teal']}"/></linearGradient></defs>
<rect x="1" y="1" width="838" height="168" rx="12" fill="url(#bg)" stroke="{t['border']}" stroke-width="1.5"/>
<path transform="translate(230 0) scale(.5 .55)" d="{PRICE_LINE}" fill="none" stroke="url(#line)" stroke-width="4" stroke-linejoin="round"/>
<g font-family="{FONT}">
<text x="36" y="82" font-size="44" font-weight="700" fill="{t['title']}">{NAME}</text>
<text x="37" y="120" font-size="23" font-weight="600" fill="{t['teal']}">{TAGLINE}</text>
</g></svg>
"""


for theme, colors in THEMES.items():
    (ASSETS / f"banner-{theme}.svg").write_text(banner(colors), encoding="utf-8", newline="\n")
    for name in CARDS:
        (ASSETS / f"{name}-{theme}.svg").write_text(card(name, colors), encoding="utf-8", newline="\n")
