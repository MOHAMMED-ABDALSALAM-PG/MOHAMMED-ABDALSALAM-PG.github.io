"""Figures and content for the Data page (Sudanese dialect datasets and data collection).

Every number here comes from the author's papers and dataset cards:
- dialect corpus: hate-speech paper (IAENG IJCS revision), corpus section and table;
- hate-speech dataset: same paper (class counts, labelling functions, LLMs, human review);
- sentiment dataset: DATASET_CARD.md of the Sudanese sentiment framework.
Platform marks identify data sources only; names and logos belong to their owners.
"""
from html import escape as e

A = '<defs><marker id="{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs>'

# generic 24x24 glyphs, drawn with strokes in currentColor
GLYPH = {
    "x": '<path d="M4 9h16M4 15h16M10 4 8 20M16 4l-2 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "telegram": '<path d="M21 4 3 11l6 2.5L19 7l-8 8 .5 5 3-3.5L19 20z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "facebook": '<rect x="3.5" y="4" width="17" height="16" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M7 8.5h10M7 12h10M7 15.5h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "play": '<rect x="6" y="2.5" width="12" height="19" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m12 7.5 1.3 2.7 2.9.4-2.1 2 .5 2.9-2.6-1.4-2.6 1.4.5-2.9-2.1-2 2.9-.4z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.9 7.5-9.5V6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="m8.5 12 2.4 2.4 4.6-4.8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "gear": '<circle cx="12" cy="12" r="3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M5.5 18.5l2.1-2.1M16.4 7.6l2.1-2.1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "db": '<ellipse cx="12" cy="5.5" rx="7.5" ry="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4.5 5.5v13c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3v-13M4.5 12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "clock": '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7v5l3.5 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "mask": '<circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4.5 20.5c1.2-3.8 4-5.5 7.5-5.5s6.3 1.7 7.5 5.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M3 3l18 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "ids": '<path d="M5 4h14v16H5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 8.5h2M8 12h2M8 15.5h2M12.5 8.5H16M12.5 12H16M12.5 15.5H16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "people": '<circle cx="8.5" cy="8.5" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="16.5" cy="9.5" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 19.5c.8-3.2 3-4.8 5.5-4.8s4.7 1.6 5.5 4.8M14.5 15c2.6-.4 5 .9 6 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "scale": '<path d="M12 4v16M7 20h10M5 7h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="m5 7-2.5 6h5zM19 7l-2.5 6h5z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
}

SOURCES = [("x", "X (Twitter)", "s1"), ("telegram", "Telegram", "s3"), ("facebook", "Facebook pages", "s2"), ("play", "Google Play", "s4")]


def glyph(name, x, y, size=24, cls=""):
    k = size / 24
    return f'<g class="gl {cls}" transform="translate({x} {y}) scale({k:.3f})">{GLYPH[name]}</g>'


def html_icon(name, size=22):
    return f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{GLYPH[name]}</svg>'


# Platform marks (simplified, in the platforms' own colours) used only to say where data came from.
BRAND = {
    "facebook": '<circle cx="12" cy="12" r="12" fill="#1877F2"/><path d="M13.4 24v-8.6h2.8l.4-3.3h-3.2V10c0-.95.27-1.6 1.63-1.6h1.72V5.46A23 23 0 0 0 14.24 5.3c-2.5 0-4.2 1.52-4.2 4.32v2.48H7.24v3.3h2.8V24z" fill="#fff"/>',
    "x": '<rect width="24" height="24" rx="5.5" fill="#000"/><rect x=".5" y=".5" width="23" height="23" rx="5" fill="none" stroke="#3a3f45"/><path d="M5.6 5.2h3.9l9 13.6h-3.9z" fill="#fff"/><path d="M17.6 5.2 6.4 18.8" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>',
    "telegram": '<circle cx="12" cy="12" r="12" fill="#229ED9"/><path d="M5.4 11.7 17.1 7.2c.55-.2 1.03.13.85.95l-2 9.42c-.15.67-.55.83-1.1.52l-3.05-2.25-1.47 1.42c-.16.16-.3.3-.62.3l.22-3.1 5.64-5.1c.25-.22-.05-.34-.38-.12l-6.97 4.39-3-.94c-.66-.2-.67-.65.14-.97z" fill="#fff"/>',
    "play": '<path d="M4.6 2.6 13 12 4.6 21.4c-.4-.2-.6-.6-.6-1.1V3.7c0-.5.2-.9.6-1.1z" fill="#2196F3"/><path d="M4.6 2.6c.3-.15.7-.12 1.1.1L16.3 8.8 13 12z" fill="#34A853"/><path d="M4.6 21.4 13 12l3.3 3.2-10.6 6.1c-.4.22-.8.25-1.1.1z" fill="#EA4335"/><path d="m16.3 8.8 3.6 2.07c.9.52.9 1.74 0 2.26l-3.6 2.07L13 12z" fill="#FBBC04"/>',
}
BRAND_NAME = {"x": "X (Twitter)", "telegram": "Telegram", "facebook": "Facebook", "play": "Google Play"}


def brand(name, size=22):
    return f'<svg class="brand" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="{BRAND_NAME[name]}" focusable="false">{BRAND[name]}</svg>'


def brand_g(name, x, y, size=24):
    return f'<g transform="translate({x} {y}) scale({size / 24:.3f})">{BRAND[name]}</g>'


# Illustrated dataset icons (32x32)
_BUBBLE = "M4 6a3 3 0 0 1 3-3h18a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3H13l-6 5v-5H7a3 3 0 0 1-3-3z"
DSICON = {
    "corpus": '<rect x="10" y="2.5" width="18" height="22" rx="3" fill="#9cc3f5"/><rect x="7" y="5" width="18" height="22" rx="3" fill="#5b9ce8"/><rect x="4" y="7.5" width="18" height="22" rx="3" fill="#2a78d6"/><path d="M8 14h10M8 18h10M8 22h6" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
    "hate": f'<path d="{_BUBBLE}" fill="#eb6834"/><path d="M16 7v6.5" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/><circle cx="16" cy="17.4" r="1.6" fill="#fff"/><path d="M25 17.5l-5.2 2.1v3.3c0 2.9 2.1 4.8 5.2 6 3.1-1.2 5.2-3.1 5.2-6v-3.3z" fill="#1baf7a" stroke="#fff" stroke-width="1.2"/><path d="m22.6 23.3 1.7 1.7 3.1-3.3" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    "sentiment": f'<path d="{_BUBBLE}" fill="#1baf7a"/><circle cx="12" cy="9.5" r="1.7" fill="#fff"/><circle cx="20" cy="9.5" r="1.7" fill="#fff"/><path d="M10.8 13.6c2.8 3 7.6 3 10.4 0" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/><polygon points="25.00,18.50 26.53,22.40 30.71,22.65 27.47,25.30 28.53,29.35 25.00,27.10 21.47,29.35 22.53,25.30 19.29,22.65 23.47,22.40" fill="#f5b400" stroke="#fff" stroke-width="1.1" stroke-linejoin="round"/>',
}


def ds_icon(name, size=32):
    return f'<svg class="dsi" width="{size}" height="{size}" viewBox="0 0 32 32" aria-hidden="true" focusable="false">{DSICON[name]}</svg>'


def ds_icon_g(name, x, y, size=28):
    return f'<g transform="translate({x} {y}) scale({size / 32:.3f})">{DSICON[name]}</g>'


# ------------------------------------------------------------------ overview figure
def _step(x, y, w, h, num, title, lines, cls="box", lh=19):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
    out += f'<circle class="badge" cx="{x + 22}" cy="{y + 24}" r="11"/><text class="badge-t" x="{x + 22}" y="{y + 28.5}" text-anchor="middle">{num}</text>'
    out += f'<text class="lbl" x="{x + 40}" y="{y + 29}">{title}</text>'
    for k, ln in enumerate(lines):
        out += f'<text class="note" x="{x + 14}" y="{y + 58 + k * lh}">{ln}</text>'
    return out


DS_FIG = [("Dialect corpus", "6.76 M", "sentences", "s1"), ("Hate speech", "40,000", "sentences", "s2"), ("Sentiment", "13,293", "reviews", "s3")]


def flow_wide():
    s = [A.format(id="arD")]
    ys = [29 + i * 64 for i in range(4)]               # source tiles, 50 high -> centres 54, 118, 182, 246
    for (g, name, c), y in zip(SOURCES, ys):
        s.append(f'<rect class="box" x="8" y="{y}" width="138" height="50" rx="10"/>')
        s.append(brand_g(g, 20, y + 12, 26))
        s.append(f'<text class="lbl" x="56" y="{y + 30}">{name.replace(" pages", "")}</text>')
        s.append(f'<path class="bus" d="M146 {y + 25} H162"/>')
    s.append('<path class="bus" d="M162 54 V246"/>')
    s.append('<path class="flow" d="M162 150 H180" marker-end="url(#arD)"/>')
    s.append(_step(184, 60, 148, 180, 1, "Collect", ["Python collectors", "public posts and", "reviews only", "throttled requests", "platform terms", "respected"]))
    s.append('<path class="flow" d="M332 150 H354" marker-end="url(#arD)"/>')
    s.append(_step(358, 60, 148, 180, 2, "Protect", ["emails, phones,", "links and user", "mentions removed", "deduplicated", "texts shared as", "IDs + labels"], "box accent"))
    s.append('<path class="bus" d="M506 150 H522"/><path class="bus" d="M522 75 V225"/>')
    s.append('<circle class="badge" cx="551" cy="20" r="11"/><text class="badge-t" x="551" y="24.5" text-anchor="middle">3</text><text class="lbl" x="568" y="25">Datasets</text>')
    for k, (t, big, unit, c) in enumerate(DS_FIG):
        y = 43 + k * 75                                 # 64 high -> centres 75, 150, 225
        s.append(f'<path class="flow" d="M522 {y + 32} H536" marker-end="url(#arD)"/>')
        s.append(f'<rect class="box" x="540" y="{y}" width="126" height="64" rx="10"/>')
        s.append(f'<rect class="{c}" x="540" y="{y + 10}" width="5" height="44" rx="2.5"/>')
        s.append(f'<text class="mono" x="554" y="{y + 20}">{t}</text>')
        s.append(f'<text class="lbl" x="554" y="{y + 41}">{big}</text>')
        s.append(f'<text class="mono dim" x="554" y="{y + 56}">{unit}</text>')
    return ('<svg class="wide-fig" viewBox="0 0 672 290" role="img" aria-labelledby="f-data-t"><title id="f-data-t">'
            'From public social-media posts and app reviews to three Sudanese dialect datasets: collect, protect, release</title>'
            f'<g class="dg">{"".join(s)}</g></svg>')


def flow_narrow():
    s = [A.format(id="arDn")]
    for i, (g, name, c) in enumerate(SOURCES):
        x, y = 6 + (i % 2) * 168, 6 + (i // 2) * 60
        s.append(f'<rect class="box" x="{x}" y="{y}" width="160" height="50" rx="10"/>')
        s.append(brand_g(g, x + 12, y + 12, 26))
        s.append(f'<text class="lbl" x="{x + 48}" y="{y + 30}">{name.replace(" pages", "")}</text>')
    s.append('<path class="flow" d="M170 118 V138" marker-end="url(#arDn)"/>')
    s.append(_step(6, 142, 328, 114, 1, "Collect", ["Python collectors · public posts and", "reviews only · throttled requests ·", "platform terms respected"]))
    s.append('<path class="flow" d="M170 256 V276" marker-end="url(#arDn)"/>')
    s.append(_step(6, 280, 328, 114, 2, "Protect", ["emails, phones, links and user", "mentions removed · deduplicated ·", "texts shared as IDs + labels"], "box accent"))
    s.append('<path class="flow" d="M170 394 V414" marker-end="url(#arDn)"/>')
    s.append('<circle class="badge" cx="28" cy="432" r="11"/><text class="badge-t" x="28" y="436.5" text-anchor="middle">3</text>')
    s.append('<text class="lbl" x="46" y="437">Datasets</text>')
    for k, (t, big, unit, c) in enumerate(DS_FIG):
        y = 454 + k * 56
        s.append(f'<rect class="box" x="6" y="{y}" width="328" height="46" rx="10"/>')
        s.append(f'<rect class="{c}" x="6" y="{y + 8}" width="5" height="30" rx="2.5"/>')
        s.append(f'<text class="lbl" x="22" y="{y + 28}">{t}</text>')
        s.append(f'<text class="note" x="322" y="{y + 28}" text-anchor="end">{big} {unit}</text>')
    return ('<svg class="narrow-fig" viewBox="0 0 340 628" role="img" aria-labelledby="f-datan-t"><title id="f-datan-t">'
            'From public posts and reviews to three Sudanese dialect datasets</title>'
            f'<g class="dg">{"".join(s)}</g></svg>')


def overview_figure():
    cap = ("How the data are built. Public posts and app reviews are collected with Python tools, personal details are removed, "
           "and the labelled data are shared as record identifiers and labels rather than raw texts. Platform names and logos belong to their owners.")
    return f'<figure class="diagram narrow data-flow">{flow_wide()}{flow_narrow()}<figcaption>{cap}</figcaption></figure>'


# ------------------------------------------------------------------ small charts for the dataset cards
def _rr(x, y, w, h, r=4):
    r = min(r, w / 2, h / 2)
    return (f"M{x + r:.1f},{y:.1f} H{x + w - r:.1f} Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} V{y + h - r:.1f} "
            f"Q{x + w:.1f},{y + h:.1f} {x + w - r:.1f},{y + h:.1f} H{x + r:.1f} Q{x:.1f},{y + h:.1f} {x:.1f},{y + h - r:.1f} "
            f"V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} Z")


def _stack(y, parts, total, x0=12, W=296, h=26, label=None):
    """One horizontal 100% bar; parts = [(name, count, slot)]; 2px gaps; tooltips; labels under each segment."""
    out, x = [], x0
    if label:
        out.append(f'<text class="cat" x="{x0}" y="{y - 8}">{label}</text>')
    gap = 2
    usable = W - gap * (len(parts) - 1)
    for i, (name, n, slot) in enumerate(parts):
        w = usable * n / total
        tip = f"{name}: {n:,} ({100 * n / total:.1f}%)"
        out.append(f'<path class="mark {slot}" d="{_rr(x, y, w, h)}" tabindex="0" data-tip="{e(tip)}"><title>{e(tip)}</title></path>')
        anchor, tx = ("start", x) if i == 0 else (("end", x + w) if i == len(parts) - 1 else ("middle", x + w / 2))
        out.append(f'<text class="val" x="{tx:.1f}" y="{y + h + 16}" text-anchor="{anchor}">{name}</text>')
        out.append(f'<text class="tick" x="{tx:.1f}" y="{y + h + 31}" text-anchor="{anchor}">{n:,}</text>')
        x += w + gap
    return "".join(out)


def chart_corpus():
    steps = [("Collected", 6755955, "6.76 M"), ("After cleaning", 4052505, "4.05 M"), ("Unique", 3409732, "3.41 M")]
    out = []
    for i, (name, n, short) in enumerate(steps):
        y = 14 + i * 40
        w = 200 * n / steps[0][1]
        tip = f"{name}: {n:,} sentences"
        out.append(f'<text class="cat" x="12" y="{y + 17}">{name}</text>')
        out.append(f'<path class="mark s1" d="{_rr(112, y, w, 24)}" tabindex="0" data-tip="{e(tip)}"><title>{e(tip)}</title></path>')
        out.append(f'<text class="val" x="{112 + w + 6:.1f}" y="{y + 17}">{short}</text>' if w < 160 else
                   f'<text class="val inv" x="{112 + w - 8:.1f}" y="{y + 17}" text-anchor="end">{short}</text>')
    return f'<svg viewBox="0 0 320 132" role="img" aria-label="Dialect corpus: 6,755,955 sentences collected, 4,052,505 after cleaning, 3,409,732 unique">{"".join(out)}</svg>'


def chart_hate():
    parts = [("Hate", 7425, "s2"), ("Offensive", 8780, "s4"), ("Neutral", 23795, "s1")]
    return f'<svg viewBox="0 0 320 96" role="img" aria-label="Hate-speech dataset: 7,425 hate, 8,780 offensive, 23,795 neutral sentences">{_stack(24, parts, 40000, label="Three classes · 40,000 sentences")}</svg>'


def chart_sentiment():
    cls = [("Positive", 5954, "s3"), ("Negative", 4265, "s2"), ("Neutral", 3074, "s1")]
    sec = [("Banking", 7347, "s1"), ("Telecom", 3446, "s4"), ("Transport", 2500, "s2")]
    return (f'<svg viewBox="0 0 320 190" role="img" aria-label="Sentiment dataset: 5,954 positive, 4,265 negative, 3,074 neutral; banking 7,347, telecom 3,446, transport 2,500">'
            f'{_stack(24, cls, 13293, label="Sentiment")}{_stack(118, sec, 13293, label="Sector")}</svg>')


DATASETS = [
    {
        "id": "corpus", "icon": "corpus", "slot": "s1", "sources": ["x", "telegram"], "kind": "Corpus", "name": "Sudanese dialect corpus",
        "big": "6.76 M", "unit": "sentences",
        "text": ("6,755,955 Sudanese dialect sentences from X (Twitter) and Telegram, covering 2015–2020 and 2023–2025. "
                 "It builds on the Sudanese text collected for SudaBERT (Elgezouli, Elmadani and Saeed, 2021), extended with "
                 "additional text we collected from different platforms, including new Telegram posts from 2023–2025. "
                 "Cleaning keeps Sudanese-dialect text of 5–50 words and removes non-Sudanese content and Modern Standard Arabic "
                 "news headlines, leaving 4,052,505 sentences, of which 3,409,732 are unique. The hate-speech dataset is sampled from "
                 "these unique sentences."),
        "facts": ["2015–2020 · 2023–2025", "dialect filtering · deduplication"],
        "chart": chart_corpus, "avail": "Not publicly released — available on request for research collaboration", "public": False,
        "url": None,
    },
    {
        "id": "hate", "icon": "hate", "slot": "s2", "sources": ["x", "telegram"], "kind": "Labelled dataset", "name": "Sudanese dialect hate-speech dataset",
        "big": "40,000", "unit": "sentences",
        "text": ("40,000 sentences sampled from the corpus (27,300 keyword-targeted, 12,700 random), labelled hate, offensive or neutral (and harmful vs neutral for the "
                 "binary task). Labels combine 40 Sudanese-specific weak-supervision rules with two large language models "
                 "(GPT-4o-mini and Llama-3.1-70B) by majority vote; three native speakers then reviewed a stratified sample of 10,000 sentences."),
        "facts": ["3 classes + binary", "40 rules + 2 LLMs", "10,000 human-reviewed"],
        "chart": chart_hate, "avail": "Public: record identifiers, splits and labels (texts are not redistributed)", "public": True,
        "url": "https://github.com/scander91/sudanese-hate-speech-detection/tree/main/data/ids",
    },
    {
        "id": "sentiment", "icon": "sentiment", "slot": "s3", "sources": ["play"], "kind": "Labelled dataset", "name": "Sudanese dialect sentiment dataset",
        "big": "13,293", "unit": "reviews",
        "text": ("13,293 Sudanese dialect Google Play reviews of eight banking, telecom and transport apps, labelled positive, negative "
                 "or neutral, with leakage-safe splits that keep near-duplicate reviews together. It reflects how customers talk about "
                 "real services, so it suits both research and customer-feedback analysis for companies."),
        "facts": ["8 apps · 3 sectors", "positive · negative · neutral", "leakage-safe splits"],
        "chart": chart_sentiment, "avail": "Available on request for research and for commercial or industry collaboration; terms agreed case by case", "public": False,
        "url": None,
    },
]


def dataset_card(d, email):
    facts = "".join(f"<li>{e(f)}</li>" for f in d["facts"])
    if d["url"]:
        btn = f'<a class="btn-link strong" href="{e(d["url"])}" rel="noopener">{html_icon("ids", 16)}<span>Get IDs and labels</span></a>'
    else:
        btn = f'<a class="btn-link strong" href="mailto:{email}?subject={e(d["name"])}">{html_icon("db", 16)}<span>Request by email</span></a>'
    srcs = "".join(f'<li>{brand(k, 18)}<span>{BRAND_NAME[k]}</span></li>' for k in d["sources"])
    return f"""<article class="ds-card {d['slot']}" id="{d['id']}">
  <div class="ds-top"><span class="ds-ic">{ds_icon(d['icon'], 34)}</span><div><p class="kind">{e(d['kind'])}</p><h3>{e(d['name'])}</h3></div>
  <p class="ds-big"><b>{d['big']}</b><span>{d['unit']}</span></p></div>
  <div class="ds-body"><div class="ds-main"><p>{e(d['text'])}</p>
  <ul class="ds-src" aria-label="Sources">{srcs}</ul>
  <ul class="ds-facts">{facts}</ul>
  <p class="avail {'public' if d['public'] else 'private'}"><span class="dot" aria-hidden="true"></span>{e(d['avail'])}</p>
  {team_line()}
  <div class="proj-foot">{btn}</div></div>
  <figure class="chart ds-chart">{d['chart']()}</figure></div>
</article>"""


COLLECT = [
    ("x", "s1", "X (Twitter)", "Public posts in the Sudanese dialect, used in the dialect corpus and the hate-speech dataset."),
    ("telegram", "s3", "Telegram", "Sudanese dialect messages from 2015–2020 and 2023–2025; the recent posts capture conflict-era vocabulary."),
    ("facebook", "s2", "Facebook pages", "Posts from public news, media and telecom pages, collected with a browser-based Python scraper."),
    ("play", "s4", "Google Play", "Public app reviews collected with the open-source google-play-scraper library."),
]

ETHICS = [
    ("scale", "Public content and platform rules", "Only publicly visible posts and reviews are collected, following each platform's terms of use."),
    ("clock", "Polite, throttled collection", "Collectors wait between requests and page loads instead of flooding a website."),
    ("mask", "Personal data removed", "Emails, phone numbers, links and user mentions are replaced with placeholder tokens; annotation looks at the text, not at who wrote it."),
    ("ids", "No raw texts redistributed", "Released data are record identifiers, splits and labels, subject to the platforms' terms of service."),
    ("people", "Care for annotators", "Reviewers were told the material could contain offensive and conflict-related language and could stop at any time."),
    ("gear", "Reproducible pipeline", "Deduplication by text hash, documented cleaning steps, and fixed, leakage-safe train / validation / test splits."),
]


def collect_html():
    src = "".join(f'<li class="{c}"><span class="src-ic">{brand(g, 30)}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for g, c, t, d in COLLECT)
    eth = "".join(f'<li><span class="eth-ic">{html_icon(g, 20)}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for g, t, d in ETHICS)
    return src, eth


# ------------------------------------------------------------------ dataset team
TEAM = [
    ("Mohammed Abdalsalam", "PhD Candidate · AI Researcher"),
    ("Dr. Howida Ali Abdalgader", "Associate Professor, College of Computer Science and Information Technology, Sudan University of Science and Technology"),
]


def team_line():
    names = " and ".join(f"<b>{e(n)}</b>" for n, _ in TEAM)
    return (f'<p class="ds-team">{html_icon("people", 16)}<span>Curated by {names} '
            f'({e(TEAM[1][1])})</span></p>')


# ------------------------------------------------------------------ SudaBERT-v2 language model
# Source: hate-speech paper (IAENG IJCS, accepted subject to revision): model section, Table of encoders,
# binary and three-class result tables (mean macro-F1 over five seeds, 95% bootstrap CI), sentiment results.
MODEL_SPECS = [
    ("Architecture", "BERT-base", "12 layers · 768 hidden · 12 heads"),
    ("Vocabulary", "64,000", "WordPiece tokens"),
    ("Continued pre-training", "452,410", "Telegram sentences, 2023–2025"),
    ("Training", "3 epochs", "masked LM 15% · lr 1e-5 · ≈1.8 h on one RTX 8000"),
    ("Perplexity", "9.19", "after adaptation, 1,000 pre-training sentences"),
]

ENC_BIN = [("MARBERTv2", 85.75, 84.79, 86.73), ("SudaBERT-v2", 85.08, 84.13, 86.07), ("AraBERTv2", 84.83, 83.87, 85.81),
           ("QARiB", 84.70, 83.71, 85.70), ("CAMeLBERT-DA", 84.13, 83.12, 85.13), ("MARBERT", 84.00, 83.01, 84.97),
           ("ARBERT", 83.61, 82.62, 84.60), ("XLM-RoBERTa", 82.28, 81.24, 83.40), ("mBERT", 80.49, 79.38, 81.60)]
ENC_3C = [("AraBERTv2", 77.24, 75.93, 78.56), ("MARBERTv2", 77.14, 75.82, 78.43), ("QARiB", 76.92, 75.66, 78.13),
          ("SudaBERT-v2", 76.54, 75.16, 77.84), ("MARBERT", 76.19, 74.88, 77.43), ("CAMeLBERT-DA", 76.06, 74.78, 77.35),
          ("ARBERT", 75.24, 73.96, 76.49), ("XLM-RoBERTa", 73.81, 72.53, 75.16), ("mBERT", 72.22, 70.91, 73.52)]


def chart_encoders(rows, lo, hi, title):
    """Dot plot of mean macro-F1 with 95% CI whiskers; SudaBERT-v2 highlighted. Axis does not start at 0 (dots, not bars)."""
    L, R, top, rh = 112, 348, 22, 27
    sx = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    H = top + rh * len(rows) + 34
    out = []
    for t in range(int(lo), int(hi) + 1, 2):
        x = sx(t)
        out.append(f'<line class="grid" x1="{x:.1f}" y1="{top - 8}" x2="{x:.1f}" y2="{top + rh * len(rows) - 6}"/>')
        out.append(f'<text class="tick" x="{x:.1f}" y="{top + rh * len(rows) + 10}" text-anchor="middle">{t}</text>')
    out.append(f'<text class="tick" x="{(L + R) / 2:.1f}" y="{H - 4}" text-anchor="middle">macro-F1 (%) · bars = 95% CI</text>')
    for i, (name, m, a, b) in enumerate(rows):
        y = top + i * rh + 6
        me = name == "SudaBERT-v2"
        c = "s2" if me else "s1"
        tip = f"{name}: {m:.2f} macro-F1 (95% CI {a:.2f}–{b:.2f})"
        out.append(f'<text class="cat{" me" if me else ""}" x="{L - 10}" y="{y + 4.5}" text-anchor="end">{name}</text>')
        out.append(f'<line class="ci {c}" x1="{sx(a):.1f}" y1="{y}" x2="{sx(b):.1f}" y2="{y}"/>')
        out.append(f'<circle class="mark dot {c}" cx="{sx(m):.1f}" cy="{y}" r="{6.5 if me else 5}" tabindex="0" data-tip="{e(tip)}"><title>{e(tip)}</title></circle>')
        out.append(f'<text class="val" x="{R + 8}" y="{y + 4.5}">{m:.2f}</text>')
    return (f'<svg viewBox="0 0 392 {H}" role="img" aria-label="{e(title)}: '
            + e("; ".join(f"{n} {m:.2f}" for n, m, _, _ in rows)) + f'">{"".join(out)}</svg>')


def lineage_wide():
    s = [A.format(id="arM")]
    nodes = [(8, "Arabic-BERT", ["base model, Modern", "Standard Arabic", "(Safaya et al.)"], "box"),
             (196, "SudaBERT", ["Sudanese dialect", "continued pre-training", "(Elgezouli et al., 2021)"], "box"),
             (384, "SudaBERT-v2", ["+452,410 Telegram", "sentences, 2023–2025", "masked LM, 3 epochs"], "box accent")]
    for k, (x, t, lines, cls) in enumerate(nodes):
        s.append(_step(x, 30, 168, 132, k + 1, t, lines, cls))
        if k < 2:
            s.append(f'<path class="flow" d="M{x + 168} 96 H{x + 184}" marker-end="url(#arM)"/>')
    s.append('<path class="bus" d="M552 96 H568"/><path class="bus" d="M568 58 V134"/>')
    for k, (t, sub, ic, c) in enumerate([("Hate speech", "binary · 3 classes", "hate", "s2"), ("Sentiment", "reviews · tweets", "sentiment", "s3")]):
        y = 30 + k * 76
        s.append(f'<path class="flow" d="M568 {y + 28} H580" marker-end="url(#arM)"/>')
        s.append(f'<rect class="box" x="584" y="{y}" width="160" height="56" rx="10"/>')
        s.append(ds_icon_g(ic, 592, y + 15, 26))
        s.append(f'<text class="lbl" x="624" y="{y + 25}">{t}</text><text class="mono dim" x="624" y="{y + 42}">{sub}</text>')
    s.append('<text class="mono dim" x="584" y="18">fine-tuned for</text>')
    return ('<svg class="wide-fig" viewBox="0 0 752 176" role="img" aria-labelledby="f-model-t"><title id="f-model-t">'
            'SudaBERT-v2 lineage: Arabic-BERT, then SudaBERT, then SudaBERT-v2 with 452,410 additional 2023 to 2025 Telegram sentences; '
            'fine-tuned for hate-speech detection and sentiment analysis</title>'
            f'<g class="dg">{"".join(s)}</g></svg>')


def lineage_narrow():
    s = [A.format(id="arMn")]
    nodes = [("Arabic-BERT", ["Modern Standard Arabic base model"], "box"),
             ("SudaBERT", ["Sudanese dialect (Elgezouli et al., 2021)"], "box"),
             ("SudaBERT-v2", ["+452,410 Telegram sentences, 2023–2025"], "box accent")]
    for k, (t, lines, cls) in enumerate(nodes):
        y = 6 + k * 100
        s.append(_step(6, y, 328, 80, k + 1, t, lines, cls, 18))
        if k < 2:
            s.append(f'<path class="flow" d="M170 {y + 80} V{y + 96}" marker-end="url(#arMn)"/>')
    s.append('<path class="flow" d="M170 286 V302" marker-end="url(#arMn)"/>')
    for k, (t, ic) in enumerate([("Hate speech", "hate"), ("Sentiment", "sentiment")]):
        x = 6 + k * 168
        s.append(f'<rect class="box" x="{x}" y="306" width="160" height="50" rx="10"/>')
        s.append(ds_icon_g(ic, x + 12, 317, 28))
        s.append(f'<text class="lbl" x="{x + 48}" y="336">{t}</text>')
    return ('<svg class="narrow-fig" viewBox="0 0 340 362" role="img" aria-labelledby="f-modeln-t"><title id="f-modeln-t">'
            'SudaBERT-v2 lineage and the tasks it is fine-tuned for</title>'
            f'<g class="dg">{"".join(s)}</g></svg>')


HF_SVG = '/assets/img/hf-logo.svg'
MASADER_PNG = '/assets/img/masader-logo.png'
MASADER_SEARCH = "https://arbml.github.io/masader/search?name=sudan"


def model_section():
    specs = "".join(f'<li><span class="k">{e(a)}</span><b>{e(b)}</b><span class="d">{e(c)}</span></li>' for a, b, c in MODEL_SPECS)
    cap = ("SudaBERT-v2 continues the pre-training of SudaBERT, itself adapted from Arabic-BERT, on recent Sudanese dialect text, "
           "and is then fine-tuned for each task.")
    b = chart_encoders(ENC_BIN, 78, 88, "Binary hate-speech detection, macro-F1 of single encoders")
    t = chart_encoders(ENC_3C, 70, 80, "Three-class hate-speech detection, macro-F1 of single encoders")
    return f"""<section class="wrap" id="sudabert" aria-labelledby="model-h">
<h2 id="model-h" class="block-h">Language model: SudaBERT-v2</h2>
<p class="section-note">A Sudanese dialect BERT encoder that brings conflict-era vocabulary from 2023–2025 into the original SudaBERT.</p>
<figure class="diagram narrow model-flow">{lineage_wide()}{lineage_narrow()}<figcaption>{cap}</figcaption></figure>
<ul class="spec-grid">{specs}</ul>
<div class="enc-charts">
<figure class="chart"><figcaption><span class="chart-title">Binary: harmful vs neutral</span><span class="chart-sub">Single encoders, mean of five seeds</span></figcaption>{b}</figure>
<figure class="chart"><figcaption><span class="chart-title">Three classes: hate, offensive, neutral</span><span class="chart-sub">Single encoders, mean of five seeds</span></figcaption>{t}</figure>
</div>
<p class="chart-source">Test set of 3,914 sentences from the Sudanese dialect hate-speech dataset. SudaBERT-v2 ranks second of nine single encoders on the binary task and fourth on the three-class task, within the confidence intervals of the leading models. Part of the labelled sentences also occurs in the unlabelled pre-training text; the paper reports this overlap and its effect. Source: hate-speech paper, IAENG International Journal of Computer Science (accepted subject to revision).</p>
<div class="release-grid">
  <article class="release hf"><img src="{HF_SVG}" alt="Hugging Face logo" width="56" height="56">
  <div><p class="kind">Planned release</p><h3>SudaBERT-v2 on Hugging Face</h3>
  <p>The model will be published as a public Hugging Face model with a model card describing its training data, evaluation and limitations, crediting the original SudaBERT authors.</p>
  <p class="avail private"><span class="dot" aria-hidden="true"></span>Coming soon</p></div></article>
  <article class="release ms"><span class="logo-pill"><img src="{MASADER_PNG}" alt="Masader logo" width="132" height="36"></span>
  <div><p class="kind">Planned listing</p><h3>Sudanese dialect corpus in Masader</h3>
  <p>The corpus will be listed in Masader, the open catalogue of Arabic NLP datasets maintained by ARBML, alongside the other Sudanese resources already catalogued there.</p>
  <p class="avail private"><span class="dot" aria-hidden="true"></span>Coming soon</p>
  <div class="proj-foot"><a class="btn-link strong" href="{MASADER_SEARCH}" rel="noopener">{html_icon("db", 16)}<span>Sudanese datasets in Masader</span></a></div></div></article>
</div>
<p class="muted small-note">Hugging Face and Masader names and logos belong to their owners.</p>
</section>"""


SENTI_STATS = [
    ("13,293", "Google Play reviews", "Sudanese dialect app-review dataset: banking, telecom and transport"),
    ("72.51", "macro-F1 on SudSenti2", "SudaBERT-v2, best of nine encoders on this public Sudanese benchmark"),
    ("64.38", "macro-F1 on Telecom", "validation-selected ensemble of MARBERTv2, QARiB and SudaBERT-v2"),
]


def sentiment_section():
    tiles = "".join(f'<li><b>{e(a)}</b><span class="u">{e(b)}</span><span class="d">{e(c)}</span></li>' for a, b, c in SENTI_STATS)
    return f"""<section class="wrap" id="sentiment-work" aria-labelledby="senti-h">
<h2 id="senti-h" class="block-h">Sentiment analysis</h2>
<p class="section-note">How customers and social-media users feel about real services, written in the Sudanese dialect.</p>
<ul class="senti-stats">{tiles}</ul>
<div class="senti-text">
<p>The app-review dataset captures customer opinion about eight Sudanese banking, telecom and transport apps, with leakage-safe splits that keep near-duplicate reviews in the same partition. A benchmark of Arabic encoders, sector-aware models and ensembles on this dataset is in preparation.</p>
<p>SudaBERT-v2 has also been evaluated on public Sudanese sentiment benchmarks after de-duplication and new data splits: it obtains the highest mean macro-F1 on SudSenti2 (72.51 ± 2.24, five seeds), and an ensemble that includes it reaches 64.38 ± 0.92 macro-F1 on Telecom tweets. These scores use de-duplicated data and are not directly comparable with earlier published results.</p>
</div>
</section>"""
