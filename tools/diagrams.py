"""Generate consistent architecture SVGs for the portfolio case studies."""
import os, sys
from xml.sax.saxutils import escape as esc


FONT = "Inter, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
INK = "#0f172a"
MUTED = "#64748b"
LINE = "#94a3b8"
KIND = {  # stroke, fill
    "src":   ("#64748b", "#f1f5f9"),
    "saas":  ("#0891b2", "#ecfeff"),
    "ing":   ("#2563eb", "#eff6ff"),
    "dq":    ("#2563eb", "#eff6ff"),
    "dwh":   ("#0b1f4b", "#e8edf7"),
    "mart":  ("#0d9488", "#f0fdfa"),
    "bi":    ("#7c3aed", "#f5f3ff"),
    "ai":    ("#e0115f", "#fff0f5"),
    "user":  ("#475569", "#ffffff"),
    "legacy": ("#9ca3af", "#f9fafb"),
}
TAG = {"saas": "SaaS", "ai": "AI / ML", "legacy": "retired"}

W = 1344
COLW = 200
GAP = 70
X0 = 34
TOP = 78
NODE_H = 58
NODE_GAP = 14

ICONS = {
 "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "cloud": '<path d="M7 19h10a4.5 4.5 0 0 0 .6-9 6 6 0 0 0-11.6 1.6A3.7 3.7 0 0 0 7 19z"/>',
 "pipe": '<path d="M3 8h14l-3-3"/><path d="M21 16H7l3 3"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "table": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M3 15h18M9 4v16"/>',
 "chart": '<path d="M5 20V11M10 20V5M15 20v-7M20 20V8"/>',
 "robot": '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4.5"/><circle cx="12" cy="3.5" r="1"/><circle cx="9" cy="14" r="1.2"/><circle cx="15" cy="14" r="1.2"/>',
 "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
 "archive": '<rect x="3" y="4" width="18" height="5" rx="1"/><path d="M5 9v11h14V9M10 13h4"/>',
 "camera": '<rect x="3" y="7" width="18" height="13" rx="2"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l2-3h4l2 3"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.5 3.5 3.5 14.5 0 18M12 3c-3.5 3.5-3.5 14.5 0 18"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h7"/>',
 "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>',
 "flask": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6"/>',
 "cart": '<circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M2 4h3l2.5 11h11L21 8H6.3"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "pulse": '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
 "building": '<path d="M4 21V5l8-3v19M12 9h8v12M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2M2 21h20"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
 "truck": '<rect x="1" y="6" width="13" height="10" rx="1"/><path d="M14 9h4l3 3v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 "cluster": '<circle cx="7" cy="7" r="3"/><circle cx="17" cy="8" r="3"/><circle cx="11" cy="17" r="3"/>',
 "crm": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c0-3.5 3-5.5 7-5.5s7 2 7 5.5"/><path d="M16 4a3.5 3.5 0 0 1 0 7M22 20c0-3-2-5-5-5.3"/>',
 "store": '<path d="M3 9l2-5h14l2 5M4 9v11h16V9M3 9h18M10 20v-6h4v6"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
 "funnel": '<path d="M3 4h18l-7 8v7l-4 2v-9z"/>',
 "erp": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
}
DEFAULT_ICON = {"src": "db", "saas": "cloud", "ing": "pipe", "dq": "shield", "dwh": "layers", "mart": "table",
                "bi": "chart", "ai": "robot", "user": "person", "legacy": "archive"}
LANE_ICON = {"SOURCES": "db", "INGESTION": "pipe", "INTEGRATION": "pipe", "STORAGE": "cloud", "WAREHOUSE": "layers",
             "DATA MARTS": "table", "MARTS AND ML": "table", "ANALYTICS AND ML": "robot", "ANALYTICS AND AI": "robot",
             "DASHBOARDS": "chart", "BI AND MODELS": "chart", "BI PRODUCTS": "chart"}


def colx(i):
    return X0 + i * (COLW + GAP)


def icon(name, x, y, size, color="#ffffff", sw=2):
    sc = size / 24
    return (f'<g transform="translate({x},{y}) scale({sc:.3f})" fill="none" stroke="{color}" stroke-width="{sw/sc*0.85:.2f}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def render(name, cols, edges, practice, height=None):
    pos = {}
    max_n = max(len(c["nodes"]) + (0.8 if c.get("box") else 0) for c in cols)
    area_h = max_n * NODE_H + (max_n - 1) * NODE_GAP + 40
    H = height or TOP + area_h + 40 + 76
    parts = []
    lane_bottom = TOP + area_h + 14
    for i, c in enumerate(cols):
        x = colx(i)
        parts.append(f'<rect x="{x-14}" y="14" width="{COLW+28}" height="{lane_bottom-14}" rx="20" fill="url(#lane)"/>')
        ic = LANE_ICON.get(c["title"], "db")
        tw = len(c["title"]) * 7.2 + 22
        lx = x + COLW / 2 - tw / 2
        parts.append(icon(ic, lx - 4, 27, 16, MUTED, 2))
        parts.append(f'<text x="{lx+18}" y="40" font-size="12" font-weight="700" fill="{MUTED}" letter-spacing="0.6">{esc(c["title"])}</text>')
    node_parts = []
    for i, c in enumerate(cols):
        x = colx(i)
        n = len(c["nodes"])
        extra = 22 if c.get("box") else 0
        h = n * NODE_H + (n - 1) * NODE_GAP + extra * 2
        y = TOP + (area_h - h) / 2
        if c.get("box"):
            bs = KIND["dwh"][0]
            node_parts.append(f'<rect x="{x-8}" y="{y-8}" width="{COLW+16}" height="{h+14}" rx="16" fill="#e8edf7" fill-opacity="0.55" stroke="{bs}" stroke-width="1.4" stroke-dasharray="6 5"/>')
            node_parts.append(f'<text x="{x+COLW/2}" y="{y+11}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{bs}">{esc(c["box"])}</text>')
            y += extra + 6
        for nd in c["nodes"]:
            nid, title, sub, kind = nd[:4]
            ic = nd[4] if len(nd) > 4 else DEFAULT_ICON[kind]
            s, f = KIND[kind]
            leg = kind == "legacy"
            dash = ' stroke-dasharray="4 3"' if leg else ""
            node_parts.append(f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{COLW}" height="{NODE_H}" rx="12" fill="#ffffff" stroke="{s}" stroke-opacity="0.55" stroke-width="1.3"{dash}/></g>')
            node_parts.append(f'<rect x="{x+9}" y="{y+11}" width="36" height="36" rx="10" fill="url(#g-{kind})"/>')
            node_parts.append(icon(ic, x + 15, y + 17, 24))
            tcol = MUTED if leg else INK
            deco = ' text-decoration="line-through"' if leg else ""
            node_parts.append(f'<text x="{x+54}" y="{y+26}" font-size="13" font-weight="700" fill="{tcol}"{deco}>{esc(title)}</text>')
            if sub:
                node_parts.append(f'<text x="{x+54}" y="{y+43}" font-size="10.5" fill="{MUTED}">{esc(sub)}</text>')
            if kind in TAG:
                tw = len(TAG[kind]) * 6 + 12
                node_parts.append(f'<rect x="{x+COLW-tw-8}" y="{y-8}" width="{tw}" height="16" rx="8" fill="{s}"/>')
                node_parts.append(f'<text x="{x+COLW-tw/2-8}" y="{y+3.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">{TAG[kind]}</text>')
            pos[nid] = (x, y)
            y += NODE_H + NODE_GAP
    edge_parts, label_parts, packets = [], [], []
    for k, e in enumerate(edges):
        a, b = e[0], e[1]
        label = e[2] if len(e) > 2 else None
        style = e[3] if len(e) > 3 else ""
        ax, ay = pos[a]; bx, by = pos[b]
        if bx > ax:
            x1, y1 = ax + COLW, ay + NODE_H / 2
            x2, y2 = bx - 4, by + NODE_H / 2
            dx = (x2 - x1) * 0.5
            d = f"M{x1},{y1} C{x1+dx},{y1} {x2-dx},{y2} {x2},{y2}"
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        else:
            x1 = ax + COLW / 2
            y1, y2 = (ay + NODE_H, by - 4) if by > ay else (ay, by + NODE_H + 4)
            d = f"M{x1},{y1} L{x1},{y2}"
            mx, my = x1, (y1 + y2) / 2
            label = None
        col = "#2563eb"
        if style == "dash": col = "#94a3b8"
        if style == "ai": col = KIND["ai"][0]
        mk = {"ai": "arrAi", "dash": "arrGrey"}.get(style, "arr")
        pid = f"p{k}"
        edge_parts.append(f'<path id="{pid}" d="{d}" fill="none" stroke="{col}" stroke-opacity="0.13" stroke-width="5" stroke-linecap="round"/>')
        speed = "slow" if style == "dash" else "flow"
        edge_parts.append(f'<path class="{speed}" d="{d}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 8" marker-end="url(#{mk})"/>')
        if style != "dash":
            dur = 2.6 + (k % 4) * 0.35
            packets.append(f'<circle class="pk" r="4" fill="{col}" filter="url(#glow)"><animateMotion dur="{dur:.2f}s" begin="0s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion></circle>')
        if label:
            tw = len(label) * 5.6 + 14
            label_parts.append(f'<rect x="{mx-tw/2}" y="{my-9}" width="{tw}" height="18" rx="9" fill="#ffffff" stroke="#dbe3ef"/>')
            label_parts.append(f'<text x="{mx}" y="{my+3.5}" text-anchor="middle" font-size="10" font-weight="600" fill="{MUTED}">{esc(label)}</text>')
    by = H - 60
    band = [f'<rect x="{X0-14}" y="{by}" width="{W-2*X0+28}" height="42" rx="12" fill="#f8fafc" stroke="#e2e8f0"/>',
            icon("code", X0 + 2, by + 13, 16, MUTED),
            f'<text x="{X0+24}" y="{by+26}" font-size="11.5" font-weight="700" fill="{MUTED}">Engineering practice</text>']
    cx = X0 + 160
    for p in practice:
        tw = len(p) * 6.3 + 22
        band.append(f'<rect x="{cx}" y="{by+10}" width="{tw}" height="22" rx="11" fill="#ffffff" stroke="#cbd5e1"/>')
        band.append(f'<text x="{cx+tw/2}" y="{by+25}" text-anchor="middle" font-size="11" fill="{INK}">{esc(p)}</text>')
        cx += tw + 10
    lx = W - X0 - 300
    for j, (lab, c, cls) in enumerate([("Data flow", "#2563eb", "flow"), ("AI / ML", KIND["ai"][0], "flow"), ("Migration / logs", "#94a3b8", "slow")]):
        xx = lx + j * 92
        band.append(f'<path class="{cls}" d="M{xx},{by+21} h26" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 8" fill="none"/>')
        band.append(f'<text x="{xx+32}" y="{by+25}" font-size="10.5" fill="{MUTED}">{lab}</text>')
    grads = "".join(
        f'<linearGradient id="g-{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{v[0]}" stop-opacity="0.78"/><stop offset="1" stop-color="{v[0]}"/></linearGradient>'
        for k, v in KIND.items())
    defs = f"""<defs>
<style>
.flow{{animation:dash .9s linear infinite}}
.slow{{animation:dash 2.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-16.2}}}}
@media (prefers-reduced-motion:reduce){{.flow,.slow{{animation:none}}.pk{{display:none}}}}
</style>
<linearGradient id="lane" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset="1" stop-color="#f8fafc" stop-opacity="0.4"/></linearGradient>
{grads}
<filter id="sh" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.10"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker>
<marker id="arrAi" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{KIND['ai'][0]}"/></marker>
<marker id="arrGrey" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#94a3b8"/></marker>
</defs>"""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="{FONT}" role="img" aria-label="{esc(name)} data architecture">\n'
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n{defs}\n' + "\n".join(parts + edge_parts + node_parts + packets + label_parts + band) + "\n</svg>\n")
    return svg


PROJECTS = {}

PROJECTS["pg-image-recognition"] = dict(
    cols=[
        dict(title="SOURCES", nodes=[
            ("ir", "Image recognition", "Shelf photos to SKU data", "saas", "camera"),
            ("nielsen", "ACNielsen", "Retail audit panel", "saas", "store"),
            ("gfk", "GfK", "Market panel", "saas", "trend"),
            ("ga", "Google Analytics", "Web and e-commerce", "saas", "globe"),
            ("erp", "ERP", "Orders and shipments", "src", "erp"),
            ("fin", "Sales and fund reports", "Internal systems", "src", "doc"),
        ]),
        dict(title="INGESTION", nodes=[
            ("pq", "Power Query", "Merge IR feed with internal", "ing", "funnel"),
            ("dq", "Quality checks", "Std-dev outlier filter", "dq"),
            ("adf", "Azure Data Factory", "Orchestrated ETL layers", "ing", "clock"),
        ]),
        dict(title="STORAGE", box="Azure", nodes=[
            ("lake", "Data Lake (Fabric)", "Eastern Europe, 4 countries", "dwh", "cloud"),
            ("edh", "European Data Hub", "MS SQL on Azure", "dwh", "db"),
        ]),
        dict(title="DATA MARTS", nodes=[
            ("stores", "Store mart", "30,000 stores", "mart", "store"),
            ("shelf", "Share of shelf", "DAX measures", "mart"),
            ("price", "Price indexes", "DAX measures", "mart", "tag"),
            ("mkt", "Marketing and e-com", "Panel and web metrics", "mart", "trend"),
        ]),
        dict(title="DASHBOARDS", nodes=[
            ("pbi1", "Shelf dashboard", "Power BI", "bi"),
            ("pbi2", "Marketing dashboard", "Power BI", "bi"),
            ("pbi3", "E-com dashboard", "Power BI", "bi", "cart"),
        ]),
    ],
    edges=[
        ("ir", "pq", "API feed"), ("pq", "dq"),
        ("nielsen", "adf"), ("gfk", "adf"), ("ga", "adf"), ("erp", "adf"), ("fin", "adf"),
        ("dq", "lake", "clean"), ("adf", "lake", "load"), ("lake", "edh"),
        ("edh", "stores"), ("edh", "shelf"), ("edh", "price"), ("edh", "mkt"),
        ("stores", "pbi1"), ("shelf", "pbi1"), ("price", "pbi2"), ("mkt", "pbi2"), ("mkt", "pbi3"),
    ],
    practice=["Layered ETL", "Outlier validation", "Multi-country data lake", "Cloud DWH on Azure"],
)

PROJECTS["ventra-etl"] = dict(
    cols=[
        dict(title="SOURCES", nodes=[
            ("prim", "Primary sales", "Sell-in transactions", "src", "truck"),
            ("sec", "Secondary sales", "Sell-out transactions", "src", "store"),
            ("ecom", "E-commerce", "Online orders", "src", "cart"),
            ("disc", "Discounts", "Promo terms", "src", "tag"),
            ("pay", "Payments", "Incoming payments", "src", "card"),
        ]),
        dict(title="INGESTION", nodes=[
            ("sand", "Sandbox", "Hypothesis tests", "ing", "flask"),
            ("af", "Airflow DAGs", "Scheduled refresh", "ing", "clock"),
        ]),
        dict(title="WAREHOUSE", box="SQL DWH, dev and prod", nodes=[
            ("fact", "Facts and dimensions", "Sales, discounts, payments", "dwh"),
            ("views", "Business views", "One per business unit", "dwh", "table"),
            ("log", "ETL run log", "Load status, timings", "dwh", "pulse"),
        ]),
        dict(title="DATA MARTS", nodes=[
            ("m_sales", "Sales and discounts", "Primary and secondary", "mart"),
            ("m_ecom", "E-commerce mart", "Online channel", "mart", "cart"),
            ("m_pay", "Payments mart", "Reconciliation", "mart", "card"),
            ("m_etl", "ETL health mart", "Runs and failures", "mart", "pulse"),
        ]),
        dict(title="BI AND MODELS", nodes=[
            ("d1", "Sales and discounts", "Power BI", "bi"),
            ("promo", "Promo model", "Sales vs discount depth", "ai", "trend"),
            ("d3", "Payment tracking", "Power BI", "bi", "card"),
            ("d2", "ETL monitoring", "Power BI", "bi", "pulse"),
        ]),
    ],
    edges=[
        ("prim", "sand"), ("sec", "sand"), ("ecom", "af"), ("disc", "af"), ("pay", "af"),
        ("sand", "af"), ("af", "fact", "load"), ("af", "log", "logs", "dash"), ("fact", "views"),
        ("views", "m_sales"), ("views", "m_ecom"), ("views", "m_pay"), ("log", "m_etl"),
        ("m_sales", "d1"), ("m_ecom", "d1"), ("m_sales", "promo", None, "ai"), ("m_pay", "d3"), ("m_etl", "d2"),
    ],
    practice=["Stakeholder interviews", "Requirements and specs", "Dev / prod separation"],
)

PROJECTS["rostelecom-bi"] = dict(
    cols=[
        dict(title="SOURCES", nodes=[
            ("subs", "Subscriber systems", "Base, sales, churn events", "src", "crm"),
            ("tariff", "Tariff catalogue", "500+ plans", "src", "doc"),
            ("bld", "Building data", "Address attributes", "src", "building"),
            ("rev", "Customer reviews", "Free-text feedback", "src", "chat"),
        ]),
        dict(title="INGESTION", nodes=[
            ("py", "Python pipelines", "10M+ row transfers", "ing", "code"),
            ("mig", "Source migration", "Into target schemas", "ing"),
        ]),
        dict(title="WAREHOUSE", box="Greenplum MPP, ~50 bn rows", nodes=[
            ("stg", "Target schemas", "Landed source data", "dwh", "db"),
            ("core", "Facts and dimensions", "Subscribers, sales, churn", "dwh"),
            ("rep", "Reporting layer", "Measures computed in SQL", "dwh", "table"),
        ]),
        dict(title="MARTS AND ML", nodes=[
            ("churn", "Churn forecast", "Driver-based model", "ai", "trend"),
            ("price", "Tariff optimisation", "Prescriptive analysis", "ai", "tag"),
            ("clus", "Clustering", "Subscribers and reviews", "ai", "cluster"),
            ("bcls", "Building classifier", "Type from attributes", "ai"),
            ("marts", "Reporting marts", "Sales, churn, city base", "mart"),
        ]),
        dict(title="BI PRODUCTS", nodes=[
            ("ss", "Superset BI product", "10+ custom widgets", "bi"),
            ("b2c", "B2C leadership", "Decisions on churn, tariffs", "user", "person"),
            ("pbi", "Power BI", "Top-20 exec dashboards", "bi"),
        ]),
    ],
    edges=[
        ("subs", "py"), ("tariff", "py"), ("bld", "py"), ("rev", "py"), ("subs", "mig"),
        ("py", "stg", "load"), ("mig", "stg"), ("stg", "core"), ("core", "rep"),
        ("core", "churn", None, "ai"), ("core", "price", None, "ai"), ("core", "clus", None, "ai"), ("core", "bcls", None, "ai"),
        ("rep", "marts", "SQL measures"), ("marts", "ss"), ("marts", "pbi"), ("churn", "pbi"), ("price", "ss"),
        ("ss", "b2c"), ("pbi", "b2c"),
    ],
    practice=["Git flow, PRs, code review", "CI/CD dev to prod", "Query-plan tuning", "Roles and access"],
)

PROJECTS["healthcare-dwh"] = dict(
    cols=[
        dict(title="SOURCES", nodes=[
            ("dba", "SQL database A", "Operational data", "src"),
            ("dbb", "SQL database B", "Operational data", "src"),
            ("crm", "CRM", "Accounts, pipeline", "src", "crm"),
            ("erp", "ERP", "Orders, invoicing", "src", "erp"),
            ("leg", "Legacy structures", "Old schema", "legacy"),
        ]),
        dict(title="INTEGRATION", nodes=[
            ("int", "Integration flows", "One model for 4 sources", "ing"),
            ("mask", "PII masking", "Personal data hidden", "dq", "lock"),
            ("migr", "Legacy migration", "To simplified schema", "ing"),
        ]),
        dict(title="WAREHOUSE", box="New database, simplified schema", nodes=[
            ("model", "Unified data model", "Shared keys and entities", "dwh"),
            ("dm", "Sales DataMart", "Direct and indirect sales", "dwh", "table"),
        ]),
        dict(title="ANALYTICS AND AI", nodes=[
            ("aimode", "AI mode", "Questions over the mart", "ai", "chat"),
            ("views", "Reporting views", "Feed the dashboards", "mart"),
            ("route", "Prescriptive model", "Best sales routes", "ai", "route"),
        ]),
        dict(title="DASHBOARDS", nodes=[
            ("t1", "Top-5 dashboards", "Tableau, D / W / M refresh", "bi"),
            ("mgmt", "Top management", "Sales decisions", "user"),
        ]),
    ],
    edges=[
        ("dba", "int"), ("dbb", "int"), ("crm", "int"), ("erp", "int"), ("leg", "migr", "retired", "dash"),
        ("int", "mask"), ("mask", "model", "masked"), ("migr", "model", None, "dash"), ("model", "dm"),
        ("dm", "aimode", None, "ai"), ("dm", "views"), ("dm", "route", None, "ai"),
        ("views", "t1"), ("aimode", "t1", "in-dashboard", "ai"), ("route", "mgmt", None, "ai"), ("t1", "mgmt"),
    ],
    practice=["PRs and code review", "Dev to prod releases", "BI tool migration", "Quarterly architecture reviews"],
)

if __name__ == "__main__":
  OUT = sys.argv[1]
  for name, p in PROJECTS.items():
    with open(os.path.join(OUT, f"{name}.svg"), "w") as fh:
        fh.write(render(name, p["cols"], p["edges"], p["practice"]))
    print("wrote", name)
