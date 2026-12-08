"""Engineering-style architecture diagrams: control bars on top, platform boundary,
warehouse zone with layer columns, numbered steps, icons and animated flows."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xml.sax.saxutils import escape as esc
from diagrams import ICONS, KIND, TAG, DEFAULT_ICON, FONT, INK, MUTED, icon
from visuals import draw as vdraw

COLW = 190
GAP = 50
X0 = 30
NODE_H = 104
NODE_GAP = 12
BAR_Y = 16
BAR_H = 34
HEAD_Y = 2 * (BAR_H + 10) + BAR_Y + 34      # column header baseline
NODE_TOP = HEAD_Y + 34
SPACER = 50
BIG_H = 170
NAVY = "#0b1f4b"


ICON2VIS = {"camera": "shelf", "store": "store", "trend": "forecast", "globe": "web", "erp": "erp", "doc": "sheet",
            "funnel": "funnel", "shield": "quality", "clock": "dag", "tag": "tags", "cart": "phone", "chart": "dashboard",
            "person": "users", "truck": "truck", "card": "card", "flask": "flask", "pulse": "pulse", "crm": "crm",
            "building": "buildings", "chat": "reviews", "code": "code", "pipe": "merge", "lock": "mask", "archive": "migration",
            "route": "route", "cluster": "scatter", "robot": "robot", "db": "db", "table": "star"}
VIS_OVERRIDE = {"nielsen": "store", "gfk": "panel", "tariff": "tariffs", "aimode": "chatai", "promo": "corr",
                "leg": "archive", "views": "sheet", "bcls": "buildings", "rev": "reviews", "price": "tags"}
_bi_count = [0]


def vis_for(n):
    nid, kind = n[0], n[3]
    ic = n[4] if len(n) > 4 else DEFAULT_ICON[kind]
    if nid in VIS_OVERRIDE:
        return VIS_OVERRIDE[nid]
    if kind == "bi":
        return "dashboard"
    if kind == "mart":
        return ICON2VIS[n[4]] if len(n) > 4 and n[4] != "table" else "star"
    if kind == "user":
        return "users"
    return ICON2VIS.get(ic, "robot" if kind == "ai" else "db")


def colx(i):
    return X0 + i * (COLW + GAP)


def nh(n):
    return BIG_H if n[3] == "dwh" else NODE_H


def col_height(nodes):
    h = 0
    for n in nodes:
        h += SPACER if n is None else nh(n) + NODE_GAP
    return h - NODE_GAP


def render(spec):
    cols = spec["cols"]
    ncol = len(cols)
    W = X0 * 2 + ncol * COLW + (ncol - 1) * GAP
    area_h = max(col_height(c["nodes"]) for c in cols) + 30
    content_bottom = NODE_TOP + area_h
    H = content_bottom + 30
    pos, out = {}, []
    bg, zones, nodes_svg, edges_svg, packets, labels, badges = [], [], [], [], [], [], []

    # ---- node positions
    for i, c in enumerate(cols):
        x = colx(i)
        y = NODE_TOP + (area_h - 30 - col_height(c["nodes"])) / 2 + 12
        for n in c["nodes"]:
            if n is None:
                y += SPACER; continue
            pos[n[0]] = (x, y, n, nh(n))
            y += nh(n) + NODE_GAP

    # ---- platform zone behind everything right of the boundary
    px = colx(1) - 22
    bg.append(f'<rect x="{px}" y="{BAR_Y-6}" width="{W-px-X0+16}" height="{H-BAR_Y-10}" rx="22" fill="url(#plat)"/>')
    # boundary
    bx = colx(1) - GAP / 2 - 2
    bg.append(f'<line x1="{bx}" y1="{HEAD_Y-20}" x2="{bx}" y2="{H-16}" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="3 5"/>')
    bg.append(f'<text x="{bx-8}" y="{H-22}" text-anchor="end" font-size="10.5" font-weight="700" fill="{MUTED}">EXTERNAL</text>')
    bg.append(f'<text x="{bx+8}" y="{H-22}" font-size="10.5" font-weight="700" fill="{MUTED}">DATA PLATFORM</text>')

    # ---- control bars (orchestration / observability) across the platform
    for k, (title, ic, chips) in enumerate(spec["bars"]):
        y = BAR_Y + k * (BAR_H + 10)
        x1, x2 = colx(1) - 8, W - X0 + 4
        zones.append(f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="{BAR_H}" rx="10" fill="#ffffff" stroke="{NAVY}" stroke-opacity="0.35" stroke-width="1.2" filter="url(#sh)"/>')
        zones.append(f'<rect x="{x1+7}" y="{y+5}" width="24" height="24" rx="7" fill="{NAVY}"/>')
        zones.append(icon(ic, x1 + 11, y + 9, 16))
        zones.append(f'<text x="{x1+40}" y="{y+22}" font-size="12.5" font-weight="700" fill="{INK}">{esc(title)}</text>')
        cx = x1 + 48 + len(title) * 7.2
        for ch in chips:
            tw = len(ch) * 6 + 20
            zones.append(f'<rect x="{cx}" y="{y+7}" width="{tw}" height="20" rx="10" fill="#eef2f8"/>')
            zones.append(f'<text x="{cx+tw/2}" y="{y+21}" text-anchor="middle" font-size="10.5" fill="{INK}">{esc(ch)}</text>')
            cx += tw + 8
        # control ticks down into the platform
        for i in range(1, ncol):
            tx = colx(i) + COLW / 2
            if k == len(spec["bars"]) - 1:
                zones.append(f'<line x1="{tx}" y1="{y+BAR_H}" x2="{tx}" y2="{HEAD_Y-16}" stroke="{NAVY}" stroke-opacity="0.25" stroke-width="1.2" stroke-dasharray="2 3"/>')

    # ---- zones (containers) around column ranges or node sets
    zone_cols = set()
    for z in spec.get("zones", []):
        if "cols" in z:
            a, b = z["cols"]
            x1, x2 = colx(a) - 14, colx(b) + COLW + 14
            ys = [pos[n[0]][1] + pos[n[0]][3] for i in range(a, b + 1) for n in cols[i]["nodes"] if n]
            tops = [pos[n[0]][1] for i in range(a, b + 1) for n in cols[i]["nodes"] if n]
            y1 = min(tops) - 64
            y2 = max(ys) + 18
            for i in range(a, b + 1):
                zone_cols.add(i)
                zones.append(f'<text x="{colx(i)+COLW/2}" y="{min(tops)-20}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{NAVY}" fill-opacity="0.7" letter-spacing="0.6">{esc(cols[i]["title"])}</text>')
        else:
            xs = [pos[n][0] for n in z["nodes"]]; ys = [pos[n][1] for n in z["nodes"]]
            x1, x2 = min(xs) - 10, max(xs) + COLW + 10
            y1, y2 = min(ys) - 32, max(ys) + NODE_H + 10
        colr = z.get("color", NAVY)
        fill = z.get("fill", "#e8edf7")
        zones.append(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" rx="16" fill="{fill}" fill-opacity="0.6" stroke="{colr}" stroke-width="1.4" stroke-dasharray="6 5"/>')
        ic = z.get("icon")
        tx = x1 + 12
        if ic:
            zones.append(icon(ic, x1 + 10, y1 + 6, 15, colr, 2))
            tx = x1 + 30
        zones.append(f'<text x="{tx}" y="{y1+18}" font-size="11.5" font-weight="700" fill="{colr}">{esc(z["label"])}</text>')

    # ---- column headers
    for i, c in enumerate(cols):
        x = colx(i)
        if i in zone_cols:
            continue
        out.append(f'<text x="{x+COLW/2}" y="{HEAD_Y}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{MUTED}" letter-spacing="0.6">{esc(c["title"])}</text>')

    # ---- nodes
    for nid, (x, y, n, h) in pos.items():
        _, title, sub, kind = n[:4]
        if kind == "dwh":
            ic = n[4] if len(n) > 4 else "layers"
            ry = 13
            cx = x + COLW / 2
            nodes_svg.append(f'<g filter="url(#sh)"><path d="M{x},{y+ry} L{x},{y+h-ry} A{COLW/2},{ry} 0 0 0 {x+COLW},{y+h-ry} L{x+COLW},{y+ry} Z" fill="url(#cyl)"/>'
                             f'<ellipse cx="{cx}" cy="{y+ry}" rx="{COLW/2}" ry="{ry}" fill="#3651a8"/></g>')
            nodes_svg.append(f'<ellipse cx="{cx}" cy="{y+ry}" rx="{COLW/2-1}" ry="{ry-1}" fill="none" stroke="#7f95d6" stroke-opacity="0.7"/>')
            nodes_svg.append(f'<path d="M{x},{y+h-ry-26} A{COLW/2},{ry} 0 0 0 {x+COLW},{y+h-ry-26}" fill="none" stroke="#7f95d6" stroke-opacity="0.35"/>')
            nodes_svg.append(icon(ic, cx - 14, y + h/2 - 42, 28))
            nodes_svg.append(f'<text x="{cx}" y="{y+h/2+8}" text-anchor="middle" font-size="14" font-weight="700" fill="#ffffff">{esc(title)}</text>')
            if sub:
                nodes_svg.append(f'<text x="{cx}" y="{y+h/2+26}" text-anchor="middle" font-size="11" fill="#c7d2fe">{esc(sub)}</text>')
            continue
        ic = n[4] if len(n) > 4 else DEFAULT_ICON[kind]
        s, f = KIND[kind]
        leg = kind == "legacy"
        dash = ' stroke-dasharray="4 3"' if leg else ""
        nodes_svg.append(f'<rect x="{x}" y="{y}" width="{COLW}" height="{NODE_H}" rx="12" fill="#ffffff" stroke="{s}" stroke-opacity="0.55" stroke-width="1.3" filter="url(#sh)"{dash}/>')
        nodes_svg.append(f'<rect x="{x+5}" y="{y+5}" width="{COLW-10}" height="64" rx="9" fill="{f}"/>')
        vname = vis_for(n)
        var = 0
        if vname == "dashboard":
            var = _bi_count[0]; _bi_count[0] += 1
        op = ' opacity="0.55"' if leg else ""
        nodes_svg.append(f'<g{op}>' + vdraw(vname, x + 9, y + 8, var) + '</g>')
        # small kind badge with icon
        nodes_svg.append(f'<rect x="{x+8}" y="{y+76}" width="20" height="20" rx="6" fill="url(#g-{kind})"/>')
        nodes_svg.append(icon(ic, x + 11.5, y + 79.5, 13))
        tcol = MUTED if leg else INK
        deco = ' text-decoration="line-through"' if leg else ""
        nodes_svg.append(f'<text x="{x+34}" y="{y+85}" font-size="12.5" font-weight="700" fill="{tcol}"{deco}>{esc(title)}</text>')
        if sub:
            nodes_svg.append(f'<text x="{x+34}" y="{y+98}" font-size="10.5" fill="{MUTED}">{esc(sub)}</text>')
        if kind in TAG:
            tw = len(TAG[kind]) * 6 + 12
            nodes_svg.append(f'<rect x="{x+COLW-tw-8}" y="{y-8}" width="{tw}" height="16" rx="8" fill="{s}"/>')
            nodes_svg.append(f'<text x="{x+COLW-tw/2-8}" y="{y+3.5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">{TAG[kind]}</text>')

    # ---- edges
    for k, e in enumerate(spec["edges"]):
        a, b = e[0], e[1]
        label = e[2] if len(e) > 2 else None
        style = e[3] if len(e) > 3 else ""
        num = e[4] if len(e) > 4 else None
        ax, ay, _, ah = pos[a]; bx2, by, _, bh = pos[b]
        if bx2 > ax:
            x1, y1 = ax + COLW, ay + ah / 2
            x2, y2 = bx2 - 4, by + bh / 2
            if abs(y1 - y2) < 1:
                d = f"M{x1},{y1} L{x2},{y2}"
            else:  # orthogonal elbow, like engineering drawings
                mx = x1 + (x2 - x1) / 2
                r = min(8, abs(y2 - y1) / 2)
                sg = 1 if y2 > y1 else -1
                d = (f"M{x1},{y1} L{mx-r},{y1} Q{mx},{y1} {mx},{y1+sg*r} L{mx},{y2-sg*r} Q{mx},{y2} {mx+r},{y2} L{x2},{y2}")
            lx, ly = x1 + (x2 - x1) / 2, (y1 + y2) / 2
        else:
            x1 = ax + COLW / 2
            y1, y2 = (ay + ah, by - 4) if by > ay else (ay, by + bh + 4)
            d = f"M{x1},{y1} L{x1},{y2}"
            lx, ly = x1, (y1 + y2) / 2
            label = None
        col = {"ai": KIND["ai"][0], "dash": "#94a3b8"}.get(style, "#2563eb")
        mk = {"ai": "arrAi", "dash": "arrGrey"}.get(style, "arr")
        pid = f"p{k}"
        edges_svg.append(f'<path id="{pid}" d="{d}" fill="none" stroke="{col}" stroke-opacity="0.12" stroke-width="5" stroke-linejoin="round"/>')
        cls = "slow" if style == "dash" else "flow"
        edges_svg.append(f'<path class="{cls}" d="{d}" fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0.1 7" marker-end="url(#{mk})"/>')
        if style != "dash":
            dur = 2.4 + (k % 5) * 0.3
            packets.append(f'<circle class="pk" r="3.6" fill="{col}" filter="url(#glow)"><animateMotion dur="{dur:.2f}s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion></circle>')
        if num:
            badges.append(f'<circle cx="{lx}" cy="{ly}" r="11" fill="#ffe600" stroke="{NAVY}" stroke-width="1.6"/>')
            badges.append(f'<text x="{lx}" y="{ly+4.2}" text-anchor="middle" font-size="12" font-weight="800" fill="{NAVY}">{num}</text>')
        elif label:
            tw = len(label) * 5.6 + 14
            labels.append(f'<rect x="{lx-tw/2}" y="{ly-9}" width="{tw}" height="18" rx="9" fill="#ffffff" stroke="#dbe3ef"/>')
            labels.append(f'<text x="{lx}" y="{ly+3.5}" text-anchor="middle" font-size="10" font-weight="600" fill="{MUTED}">{esc(label)}</text>')

    # ---- legend (bottom right)
    lg = []
    lx0 = W - X0 - 470
    for j, (lab, c, cls) in enumerate([("Data flow", "#2563eb", "flow"), ("AI / ML", KIND["ai"][0], "flow"), ("Migration / logs", "#94a3b8", "slow")]):
        xx = lx0 + j * 120
        lg.append(f'<path class="{cls}" d="M{xx},{H-26} h24" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0.1 7" fill="none"/>')
        lg.append(f'<text x="{xx+30}" y="{H-22}" font-size="10.5" fill="{MUTED}">{lab}</text>')
    xx = lx0 + 3 * 120 + 10
    lg.append(f'<circle cx="{xx+8}" cy="{H-26}" r="8" fill="#ffe600" stroke="{NAVY}" stroke-width="1.4"/><text x="{xx+8}" y="{H-22.5}" text-anchor="middle" font-size="10" font-weight="800" fill="{NAVY}">1</text>')
    lg.append(f'<text x="{xx+22}" y="{H-22}" font-size="10.5" fill="{MUTED}">Step</text>')

    grads = "".join(
        f'<linearGradient id="g-{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{v[0]}" stop-opacity="0.75"/><stop offset="1" stop-color="{v[0]}"/></linearGradient>'
        for k, v in KIND.items())
    defs = f"""<defs>
<style>
.flow{{animation:dash .9s linear infinite}}
.slow{{animation:dash 2.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-14.2}}}}
@media (prefers-reduced-motion:reduce){{.flow,.slow{{animation:none}}.pk{{display:none}}}}
</style>
<linearGradient id="cyl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#16307a"/><stop offset=".45" stop-color="#1f3f99"/><stop offset="1" stop-color="#0b1f4b"/></linearGradient>
<linearGradient id="plat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f7fc"/><stop offset="1" stop-color="#f8fafc"/></linearGradient>
{grads}
<filter id="sh" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.10"/></filter>
<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker>
<marker id="arrAi" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{KIND['ai'][0]}"/></marker>
<marker id="arrGrey" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#94a3b8"/></marker>
</defs>"""
    body = bg + zones + out + edges_svg + nodes_svg + packets + labels + badges + lg
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'font-family="{FONT}" role="img" aria-label="{esc(spec["aria"])}">\n'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n{defs}\n' + "\n".join(body) + "\n</svg>\n")


S = {}
S["pg-image-recognition"] = dict(
    aria="P&G data architecture: image recognition and market panels through Azure Data Factory into an Azure data lake and European Data Hub, then marts and Power BI",
    bars=[("Orchestration: Azure Data Factory", "clock", ["Layered ETL", "Internal and external sources"]),
          ("Data quality and availability", "shield", ["Std-dev outlier checks", "99.95% availability"])],
    cols=[
        dict(title="SOURCES", nodes=[
            ("ir", "Image recognition", "Shelf photos to SKUs", "saas", "camera"),
            ("nielsen", "ACNielsen", "Retail audit panel", "saas", "store"),
            ("gfk", "GfK", "Market panel", "saas", "trend"),
            ("ga", "Google Analytics", "Web and e-commerce", "saas", "globe"),
            None,
            ("erp", "ERP", "Orders, shipments", "src", "erp"),
            ("fin", "Sales and fund reports", "Internal systems", "src", "doc"),
        ]),
        dict(title="INGESTION", nodes=[
            ("pq", "Power Query", "Merge IR with internal", "ing", "funnel"),
            ("dq", "Quality checks", "Drop outliers", "dq"),
            ("adf", "Data Factory", "Pipelines", "ing", "clock"),
        ]),
        dict(title="RAW", nodes=[("lake", "Data Lake", "Fabric, 4 countries", "dwh", "cloud")]),
        dict(title="CORE", nodes=[("edh", "European Data Hub", "MS SQL on Azure", "dwh", "db")]),
        dict(title="MARTS", nodes=[
            ("stores", "Store mart", "30,000 stores", "mart", "store"),
            ("shelf", "Share of shelf", "DAX measures", "mart"),
            ("price", "Price indexes", "DAX measures", "mart", "tag"),
            ("mkt", "Marketing, e-com", "Panel and web metrics", "mart", "trend"),
        ]),
        dict(title="CONSUMPTION", nodes=[
            ("pbi1", "Shelf dashboard", "Power BI", "bi"),
            ("pbi2", "Marketing", "Power BI", "bi"),
            ("pbi3", "E-commerce", "Power BI", "bi", "cart"),
            ("teams", "Country teams", "4 countries", "user"),
        ]),
    ],
    zones=[dict(label="External SaaS and panels", nodes=["ir", "nielsen", "gfk", "ga"], color="#0891b2", fill="#ecfeff", icon="cloud"),
           dict(label="Internal systems", nodes=["erp", "fin"], color="#64748b", fill="#f1f5f9", icon="erp"),
           dict(label="Azure cloud", cols=(2, 4), icon="cloud")],
    edges=[("ir", "pq", None, "", 1), ("pq", "dq"),
           ("nielsen", "adf"), ("gfk", "adf"), ("ga", "adf"), ("erp", "adf"), ("fin", "adf"),
           ("dq", "lake", None, "", 2), ("adf", "lake"), ("lake", "edh", None, "", 3),
           ("edh", "stores"), ("edh", "shelf", None, "", 4), ("edh", "price"), ("edh", "mkt"),
           ("stores", "pbi1"), ("shelf", "pbi1", None, "", 5), ("price", "pbi2"), ("mkt", "pbi2"), ("mkt", "pbi3"),
           ("pbi3", "teams")],
)

S["ventra-etl"] = dict(
    aria="Ventra IT data architecture: sales, e-commerce, discount and payment data through a sandbox and Airflow into a SQL warehouse, marts and Power BI",
    bars=[("Orchestration: Apache Airflow", "clock", ["Scheduled refresh", "Sandbox to prod promotion"]),
          ("Observability and control", "pulse", ["ETL run log", "Payment control", "Dev / prod separation"])],
    cols=[
        dict(title="SOURCES", nodes=[
            ("prim", "Primary sales", "Sell-in", "src", "truck"),
            ("sec", "Secondary sales", "Sell-out", "src", "store"),
            ("ecom", "E-commerce", "Online orders", "src", "cart"),
            ("disc", "Discounts", "Promo terms", "src", "tag"),
            None,
            ("pay", "Payments", "Incoming payments", "src", "card"),
        ]),
        dict(title="INGESTION", nodes=[
            ("sand", "Sandbox", "Hypothesis tests", "ing", "flask"),
            ("af", "Airflow DAGs", "Scheduled loads", "ing", "clock"),
        ]),
        dict(title="MODEL", nodes=[
            ("fact", "Facts and dims", "Sales, discounts, pay", "dwh"),
            ("log", "ETL run log", "Status, timings", "dwh", "pulse"),
        ]),
        dict(title="VIEWS", nodes=[("views", "Business views", "Per business unit", "dwh", "table")]),
        dict(title="MARTS", nodes=[
            ("m_sales", "Sales, discounts", "Primary, secondary", "mart"),
            ("m_ecom", "E-commerce", "Online channel", "mart", "cart"),
            ("m_pay", "Payments", "Control", "mart", "card"),
            ("m_etl", "ETL health", "Runs, failures", "mart", "pulse"),
        ]),
        dict(title="CONSUMPTION", nodes=[
            ("d1", "Sales, discounts", "Power BI", "bi"),
            ("promo", "Promo model", "Sales vs discount", "ai", "trend"),
            ("d3", "Payment tracking", "Power BI", "bi", "card"),
            ("d2", "ETL monitoring", "Power BI", "bi", "pulse"),
        ]),
    ],
    zones=[dict(label="Sales systems", nodes=["prim", "sec", "ecom", "disc"], color="#64748b", fill="#f1f5f9", icon="truck"),
           dict(label="Finance", nodes=["pay"], color="#64748b", fill="#f1f5f9", icon="card"),
           dict(label="SQL warehouse, dev and prod", cols=(2, 4), icon="layers")],
    edges=[("prim", "sand", None, "", 1), ("sec", "sand"), ("ecom", "af"), ("disc", "af"), ("pay", "af"),
           ("sand", "af"), ("af", "fact", None, "", 2), ("af", "log", None, "dash"),
           ("fact", "views", None, "", 3),
           ("views", "m_sales"), ("views", "m_ecom", None, "", 4), ("views", "m_pay"), ("log", "m_etl", None, "dash"),
           ("m_sales", "d1", None, "", 5), ("m_ecom", "d1"), ("m_sales", "promo", None, "ai"), ("m_pay", "d3"), ("m_etl", "d2")],
)

S["rostelecom-bi"] = dict(
    aria="Rostelecom data architecture: operational sources through Python pipelines into a 50-billion-row Greenplum warehouse, then reporting marts, ML models, Superset and Power BI",
    bars=[("Orchestration: Python pipelines", "code", ["Automated fact refresh", "10M+ row transfers"]),
          ("Governance and delivery", "shield", ["Git flow, code review", "CI/CD dev to prod", "Roles and access"])],
    cols=[
        dict(title="SOURCES", nodes=[
            ("subs", "Subscriber systems", "Base, sales, churn", "src", "crm"),
            ("tariff", "Tariff catalogue", "500+ plans", "src", "doc"),
            ("bld", "Building data", "Address attributes", "src", "building"),
            None,
            ("rev", "Customer reviews", "Free text", "src", "chat"),
        ]),
        dict(title="INGESTION", nodes=[
            ("py", "Python pipelines", "Load and transfer", "ing", "code"),
            ("mig", "Source migration", "To target schemas", "ing"),
        ]),
        dict(title="STAGING", nodes=[("stg", "Target schemas", "Landed source data", "dwh", "db")]),
        dict(title="CORE", nodes=[
            ("core", "Facts and dims", "Subs, sales, churn", "dwh"),
            ("rep", "Reporting layer", "Measures in SQL", "dwh", "table"),
        ]),
        dict(title="MARTS AND ML", nodes=[
            ("marts", "Reporting marts", "Sales, churn, cities", "mart"),
            None,
            ("churn", "Churn forecast", "Driver-based", "ai", "trend"),
            ("price", "Tariff analysis", "Prescriptive", "ai", "tag"),
            ("clus", "Clustering", "Subs and reviews", "ai", "cluster"),
            ("bcls", "Building classifier", "Type from attributes", "ai", "building"),
        ]),
        dict(title="CONSUMPTION", nodes=[
            ("ss", "Superset product", "10+ custom widgets", "bi"),
            ("pbi", "Power BI", "Top-20 exec dashboards", "bi"),
            ("b2c", "B2C leadership", "Churn, tariffs", "user"),
        ]),
    ],
    zones=[dict(label="Operational systems", nodes=["subs", "tariff", "bld"], color="#64748b", fill="#f1f5f9", icon="erp"),
           dict(label="Customer feedback", nodes=["rev"], color="#64748b", fill="#f1f5f9", icon="chat"),
           dict(label="Greenplum MPP, ~50 bn rows", cols=(2, 3), icon="db"),
           dict(label="ML models", nodes=["churn", "price", "clus", "bcls"], color="#e0115f", fill="#fff0f5", icon="robot")],
    edges=[("subs", "py", None, "", 1), ("tariff", "py"), ("bld", "py"), ("rev", "py"), ("subs", "mig"),
           ("py", "stg", None, "", 2), ("mig", "stg"), ("stg", "core", None, "", 3), ("core", "rep"),
           ("rep", "marts", None, "", 4), ("core", "churn", None, "ai"), ("core", "price", None, "ai"),
           ("core", "clus", None, "ai"), ("core", "bcls", None, "ai"),
           ("marts", "ss", None, "", 5), ("marts", "pbi"), ("churn", "pbi", None, "ai"), ("price", "ss", None, "ai"),
           ("pbi", "b2c")],
)

S["healthcare-dwh"] = dict(
    aria="Healthcare data architecture: two SQL databases, CRM and ERP integrated and masked into a new simplified database and sales DataMart, with AI mode, prescriptive models and Tableau dashboards",
    bars=[("Delivery: Git and CI/CD", "code", ["Pull requests, code review", "Dev to prod releases"]),
          ("Governance", "shield", ["PII masking", "Quarterly architecture reviews", "Zero dashboard incidents"])],
    cols=[
        dict(title="SOURCES", nodes=[
            ("dba", "SQL database A", "Operational data", "src", "db"),
            ("dbb", "SQL database B", "Operational data", "src", "db"),
            None,
            ("crm", "CRM", "Accounts, pipeline", "src", "crm"),
            ("erp", "ERP", "Orders, invoicing", "src", "erp"),
            None,
            ("leg", "Legacy structures", "Old schema", "legacy"),
        ]),
        dict(title="INTEGRATION", nodes=[
            ("int", "Integration flows", "4 sources, 1 model", "ing"),
            ("mask", "PII masking", "Personal data hidden", "dq", "lock"),
            ("migr", "Legacy migration", "To new schema", "ing", "archive"),
        ]),
        dict(title="CORE", nodes=[("model", "Unified model", "Shared keys", "dwh")]),
        dict(title="MART", nodes=[
            ("dm", "Sales DataMart", "Direct + indirect", "dwh", "table"),
        ]),
        dict(title="SERVING AND AI", nodes=[
            ("aimode", "AI mode", "Ask the mart", "ai", "chat"),
            ("views", "Reporting views", "Feed dashboards", "mart"),
            ("route", "Prescriptive model", "Best sales routes", "ai", "route"),
        ]),
        dict(title="CONSUMPTION", nodes=[
            ("t1", "Top-5 dashboards", "Tableau, D / W / M", "bi"),
            ("mgmt", "Top management", "Sales decisions", "user"),
        ]),
    ],
    zones=[dict(label="Databases", nodes=["dba", "dbb"], color="#64748b", fill="#f1f5f9", icon="db"),
           dict(label="Business apps", nodes=["crm", "erp"], color="#64748b", fill="#f1f5f9", icon="erp"),
           dict(label="New database, simplified schema", cols=(2, 3), icon="layers")],
    edges=[("dba", "int", None, "", 1), ("dbb", "int"), ("crm", "int"), ("erp", "int"),
           ("leg", "migr", None, "dash"),
           ("int", "mask"), ("mask", "model", None, "", 2), ("migr", "model", None, "dash"),
           ("model", "dm", None, "", 3),
           ("dm", "aimode", None, "ai", 4), ("dm", "route", None, "ai"),
           ("dm", "views"), ("views", "t1", None, "", 5), ("aimode", "t1", None, "ai"), ("route", "mgmt", None, "ai"), ("t1", "mgmt")],
)

if __name__ == "__main__":
    out = sys.argv[1]
    for name, spec in S.items():
        open(os.path.join(out, f"{name}.svg"), "w").write(render(spec))
        print("wrote", name)
