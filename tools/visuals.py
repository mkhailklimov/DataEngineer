"""Mini illustrations, each drawn in a 172 x 58 box at the origin."""
VW, VH = 172, 58
SL = "#94a3b8"; SL2 = "#cbd5e1"; SL3 = "#e2e8f0"; INK = "#334155"
BLUE = "#2563eb"; TEAL = "#0d9488"; PUR = "#7c3aed"; MAG = "#e0115f"; CY = "#0891b2"; GRN = "#16a34a"; AMB = "#f59e0b"


def R(x, y, w, h, fill, rx=2, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'


def L(x1, y1, x2, y2, c=SL2, w=1, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>'


def C(cx, cy, r, fill, extra=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" {extra}/>'


def window(x, y, w, h, bar="#e2e8f0", dark=False):
    body = "#0f172a" if dark else "#ffffff"
    s = R(x, y, w, h, body, 4, f'stroke="{SL2}"')
    s += f'<path d="M{x},{y+4} a4,4 0 0 1 4,-4 h{w-8} a4,4 0 0 1 4,4 v5 h-{w} z" fill="{bar}"/>'
    for i, c in enumerate(["#f87171", "#fbbf24", "#34d399"]):
        s += C(x + 5 + i * 5, y + 4.5, 1.6, c)
    return s


def star(cx, cy, r, fill=AMB):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def cyl(x, y, w, h, c1, c2):
    ry = w * 0.18
    return (f'<path d="M{x},{y+ry} v{h-2*ry} a{w/2},{ry} 0 0 0 {w},0 v-{h-2*ry} z" fill="{c1}"/>'
            f'<ellipse cx="{x+w/2}" cy="{y+ry}" rx="{w/2}" ry="{ry}" fill="{c2}"/>'
            f'<path d="M{x},{y+h*0.5} a{w/2},{ry} 0 0 0 {w},0" fill="none" stroke="{c2}" stroke-width="1"/>')


# ---------------------------------------------------------------- visuals
def v_dashboard(var=0):
    s = window(14, 2, 144, 54)
    pal = [PUR, "#a78bfa", "#c4b5fd"]
    # KPI tiles
    for i in range(2):
        s += R(20, 14 + i * 20, 30, 16, "#f5f3ff", 3)
        s += R(23, 17 + i * 20, 12, 2.5, "#c4b5fd", 1)
        s += R(23, 22 + i * 20, 20, 4.5, PUR, 1)
    if var % 3 == 0:
        hs = [14, 24, 18, 30, 22, 34]
        for i, hh in enumerate(hs):
            s += R(57 + i * 8, 51 - hh, 5, hh, pal[i % 2], 1)
        s += '<path d="M108,46 L118,36 L128,40 L138,26 L150,30" fill="none" stroke="#e0115f" stroke-width="1.8" stroke-linecap="round"/>'
        s += '<path d="M108,46 L118,36 L128,40 L138,26 L150,30 L150,51 L108,51z" fill="#e0115f" fill-opacity="0.08"/>'
    elif var % 3 == 1:
        s += f'<circle cx="74" cy="32" r="12" fill="none" stroke="{SL3}" stroke-width="6"/>'
        s += f'<circle cx="74" cy="32" r="12" fill="none" stroke="{PUR}" stroke-width="6" stroke-dasharray="48 100" transform="rotate(-90 74 32)"/>'
        s += f'<circle cx="74" cy="32" r="12" fill="none" stroke="#a78bfa" stroke-width="6" stroke-dasharray="18 100" stroke-dashoffset="-48" transform="rotate(-90 74 32)"/>'
        for i, ww in enumerate([50, 38, 44, 28]):
            s += R(96, 15 + i * 9, ww, 5, pal[i % 3], 1.5)
    else:
        s += '<path d="M58,46 C70,40 78,22 92,28 S112,18 124,24 S142,14 152,16" fill="none" stroke="#7c3aed" stroke-width="1.8"/>'
        s += '<path d="M58,50 C72,46 80,36 94,40 S114,30 126,34 S144,28 152,30" fill="none" stroke="#c4b5fd" stroke-width="1.8" stroke-dasharray="3 2"/>'
        for i in range(5):
            s += L(58, 18 + i * 8, 152, 18 + i * 8, "#f1f5f9")
    return s


def v_sheet(var=0):
    s = R(22, 2, 128, 54, "#ffffff", 3, f'stroke="{SL2}"')
    s += f'<path d="M22,5 a3,3 0 0 1 3,-3 h122 a3,3 0 0 1 3,3 v6 h-128z" fill="{GRN}"/>'
    s += R(26, 4.5, 10, 4, "#ffffff", 1, 'fill-opacity="0.8"')
    s += R(22, 11, 128, 6, "#dcfce7")
    for i in range(1, 7):
        s += L(22 + i * 18.3, 11, 22 + i * 18.3, 56, SL3)
    for j in range(1, 7):
        s += L(22, 11 + j * 7.5, 150, 11 + j * 7.5, SL3)
    for (cx, cy) in [(1, 2), (2, 2), (3, 4), (5, 3), (4, 5), (1, 5)]:
        s += R(22 + cx * 18.3 + 3, 11 + cy * 7.5 + 2, 12, 3.5, "#86efac", 1)
    s += R(22 + 2 * 18.3, 11 + 3 * 7.5, 18.3, 7.5, "none", 0, f'stroke="{GRN}" stroke-width="1.4"')
    return s


def v_erp():
    s = window(14, 2, 144, 54)
    s += R(14, 11, 26, 45, "#334155", 0)
    for i, c in enumerate([BLUE, AMB, GRN, MAG]):
        s += R(20, 15 + i * 10, 6, 6, c, 1.5) + R(28, 17 + i * 10, 8, 2, "#94a3b8", 1)
    s += R(46, 14, 50, 4, INK, 1) + R(100, 13, 22, 6, BLUE, 3)
    for i in range(4):
        y = 23 + i * 8
        s += R(46, y, 106, 6, "#f8fafc" if i % 2 else "#f1f5f9", 1)
        s += R(49, y + 2, 24, 2, SL, 1) + R(80, y + 2, 16, 2, SL, 1) + R(104, y + 2, 20, 2, SL, 1)
        s += R(134, y + 1.5, 14, 3, [GRN, AMB, GRN, BLUE][i], 1.5)
    return s


def v_crm():
    s = window(14, 2, 144, 54)
    for k, c in enumerate([BLUE, AMB, GRN]):
        x = 20 + k * 46
        s += R(x, 13, 40, 4, c, 2, 'fill-opacity="0.85"')
        for j in range(3 - k // 2):
            y = 20 + j * 12
            s += R(x, y, 40, 10, "#ffffff", 2, f'stroke="{SL3}"') + C(x + 6, y + 5, 3, ["#fca5a5", "#93c5fd", "#fcd34d"][(j + k) % 3])
            s += R(x + 12, y + 3, 22, 1.8, SL, 1) + R(x + 12, y + 6.4, 14, 1.8, SL2, 1)
    return s


def v_db():
    return cyl(52, 6, 32, 46, "#64748b", "#94a3b8") + cyl(90, 6, 32, 46, "#475569", "#94a3b8") + \
        "".join(R(57 + k * 38, 32, 22, 2, "#cbd5e1", 1) + R(57 + k * 38, 38, 16, 2, "#cbd5e1", 1) for k in range(2))


def v_shelf():
    s = R(18, 2, 136, 54, "#fefce8", 4, f'stroke="{SL2}"')
    for y in (27, 52):
        s += R(18, y, 136, 3, "#a16207", 1)
    cols = ["#f87171", "#60a5fa", "#fbbf24", "#34d399", "#a78bfa", "#fb923c", "#60a5fa", "#f87171"]
    for i in range(8):
        h1 = 14 + (i * 7) % 8
        s += R(24 + i * 16, 27 - h1, 11, h1, cols[i], 1.5)
        h2 = 12 + (i * 5) % 9
        s += R(24 + i * 16, 52 - h2, 11, h2, cols[(i + 3) % 8], 1.5)
    for (x, y, w, h) in [(22, 8, 15, 21), (70, 36, 31, 18), (118, 9, 15, 20)]:
        s += R(x, y, w, h, "none", 1, f'stroke="{CY}" stroke-width="1.4" stroke-dasharray="3 2"')
        s += R(x, y - 5, 12, 5, CY, 1)
    # viewfinder corners
    for (x, y, dx, dy) in [(14, 0, 1, 1), (158, 0, -1, 1), (14, 58, 1, -1), (158, 58, -1, -1)]:
        s += f'<path d="M{x},{y+dy*8} v{-dy*8} h{dx*8}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    return s


def v_panel():
    s = R(30, 2, 112, 54, "#ffffff", 3, f'stroke="{SL2}"')
    s += R(36, 7, 40, 3.5, INK, 1)
    for i in range(5):
        for k, c in enumerate([CY, "#67e8f9"]):
            hh = [18, 26, 14, 30, 22][i] - k * 6
            s += R(38 + i * 13 + k * 5, 50 - hh, 4.5, hh, c, 1)
    s += f'<circle cx="118" cy="30" r="13" fill="#cffafe"/>'
    s += f'<path d="M118,30 L118,17 A13,13 0 0 1 130.4,34 Z" fill="{CY}"/>'
    s += f'<path d="M118,30 L130.4,34 A13,13 0 0 1 112,41.6 Z" fill="#67e8f9"/>'
    return s


def v_web():
    s = window(14, 2, 144, 54)
    s += R(40, 3, 80, 4, "#ffffff", 2)
    s += '<path d="M22,48 L40,38 L56,42 L74,26 L92,32 L110,18 L128,24 L150,14" fill="none" stroke="#f97316" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    s += '<path d="M22,48 L40,38 L56,42 L74,26 L92,32 L110,18 L128,24 L150,14 L150,52 L22,52z" fill="#f97316" fill-opacity="0.12"/>'
    for x, y in [(40, 38), (74, 26), (110, 18), (150, 14)]:
        s += C(x, y, 2.2, "#ffffff", 'stroke="#f97316" stroke-width="1.4"')
    return s


def v_phone():
    s = R(40, 1, 32, 56, "#0f172a", 6) + R(43, 6, 26, 44, "#ffffff", 2)
    for i in range(2):
        for k in range(2):
            s += R(45 + k * 12, 8 + i * 15, 10, 10, ["#fde68a", "#bfdbfe", "#fecaca", "#bbf7d0"][i * 2 + k], 1.5)
            s += R(45 + k * 12, 19.5 + i * 15, 8, 1.6, SL, 1)
    s += R(45, 41, 22, 6, BLUE, 3)
    s += f'<g transform="translate(92,10)" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M0,4 h6 l5,22 h22 l5,-15 H9"/><circle cx="14" cy="33" r="3"/><circle cx="30" cy="33" r="3"/></g>'
    s += R(106, 14, 12, 9, "#fbbf24", 1.5) + R(121, 16, 9, 7, "#60a5fa", 1.5)
    return s


def v_truck():
    s = L(10, 54, 162, 54, SL2, 1.5, 'stroke-dasharray="6 4"')
    s += R(30, 10, 72, 36, BLUE, 3) + R(36, 16, 18, 12, "#bfdbfe", 1.5) + R(58, 16, 18, 12, "#bfdbfe", 1.5) + R(80, 16, 16, 12, "#bfdbfe", 1.5)
    s += f'<path d="M102,22 h22 l14,14 v10 h-36z" fill="#1d4ed8"/>' + R(108, 25, 12, 9, "#dbeafe", 1)
    s += C(48, 48, 6, INK) + C(48, 48, 2.5, "#e2e8f0") + C(124, 48, 6, INK) + C(124, 48, 2.5, "#e2e8f0")
    return s


def v_store():
    s = R(34, 16, 104, 40, "#ffffff", 2, f'stroke="{SL2}"')
    for i in range(8):
        s += f'<path d="M{34+i*13},6 h13 v12 a6.5,5 0 0 1 -13,0z" fill="{["#ef4444", "#ffffff"][i % 2]}" stroke="#ef4444" stroke-width="0.8"/>'
    s += R(34, 3, 104, 4, "#b91c1c", 1)
    s += R(46, 30, 30, 18, "#bfdbfe", 1.5) + R(96, 30, 18, 26, "#64748b", 1.5) + C(110, 44, 1.3, "#e2e8f0")
    return s


def v_tags():
    s = ""
    for k, (x, y, c, rot) in enumerate([(38, 10, "#f59e0b", -12), (88, 14, "#ef4444", 10)]):
        s += f'<g transform="rotate({rot} {x+22} {y+18})"><path d="M{x},{y+8} l8,-8 h34 v36 h-34 l-8,-8z" fill="{c}"/>'
        s += C(x + 8, y + 18, 3, "#ffffff")
        s += f'<text x="{x+27}" y="{y+23}" text-anchor="middle" font-size="11" font-weight="800" fill="#ffffff">{["-15%", "-30%"][k]}</text></g>'
    return s


def v_card():
    s = R(30, 8, 76, 46, "#1e293b", 6) + R(30, 18, 76, 7, "#0f172a", 0)
    s += R(38, 31, 13, 10, "#fbbf24", 2) + R(38, 45, 40, 3, "#94a3b8", 1.5)
    s += C(94, 46, 5, "#ef4444", 'fill-opacity=".9"') + C(100, 46, 5, "#f59e0b", 'fill-opacity=".9"')
    for i in range(3):
        s += f'<ellipse cx="132" cy="{46-i*6}" rx="14" ry="4.5" fill="#fbbf24" stroke="#d97706"/>'
    s += f'<text x="132" y="{36-6}" text-anchor="middle" font-size="9" font-weight="800" fill="#b45309">€</text>'
    return s


def v_reviews():
    s = ""
    for k, (x, y, w) in enumerate([(22, 4, 78), (72, 30, 80)]):
        s += f'<path d="M{x},{y} h{w} a4,4 0 0 1 4,4 v14 a4,4 0 0 1 -4,4 h-{w-14} l-8,6 v-6 h-6 a4,4 0 0 1 -4,-4 v-14 a4,4 0 0 1 4,-4z" fill="#ffffff" stroke="{SL2}"/>'
        for i in range(5):
            s += star(x + 8 + i * 9, y + 8, 3.6, AMB if i < (4 if k == 0 else 3) else SL3)
        s += R(x + 4, y + 15, w - 20, 2.2, SL2, 1)
    return s


def v_buildings():
    s = L(10, 56, 162, 56, SL, 1.5)
    for (x, w, h, c) in [(24, 22, 36, "#64748b"), (50, 28, 50, "#475569"), (82, 18, 28, "#94a3b8"), (104, 30, 44, "#334155"), (138, 18, 22, "#64748b")]:
        s += R(x, 56 - h, w, h, c, 1.5)
        for yy in range(int(56 - h) + 5, 52, 7):
            for xx in range(x + 4, x + w - 4, 7):
                s += R(xx, yy, 3.5, 3.5, "#fde68a" if (xx + yy) % 3 else "#cbd5e1", 0.5)
    return s


def v_tariffs():
    s = ""
    for k, (c, p) in enumerate([("#60a5fa", "9"), (BLUE, "19"), ("#1e40af", "29")]):
        x = 30 + k * 38
        s += R(x, 4 + (4 if k != 1 else 0), 34, 50 - (4 if k != 1 else 0), "#ffffff", 3, f'stroke="{SL2}"')
        s += R(x, 4 + (4 if k != 1 else 0), 34, 12, c, 3)
        s += f'<text x="{x+17}" y="{14+(4 if k != 1 else 0)}" text-anchor="middle" font-size="8.5" font-weight="800" fill="#fff">€{p}</text>'
        for i in range(3):
            s += C(x + 6, 26 + i * 8, 1.5, GRN) + R(x + 10, 25 + i * 8, 18, 2, SL2, 1)
    s += f'<text x="146" y="34" font-size="10" font-weight="700" fill="{SL}">…</text>'
    return s


def v_funnel():
    s = ""
    for i, c in enumerate(["#93c5fd", "#fcd34d", "#86efac"]):
        s += R(8, 10 + i * 14, 34, 8, c, 2)
        s += L(44, 14 + i * 14, 60, 28, SL, 1.2)
    s += f'<path d="M62,10 h36 l-12,18 v16 l-12,6 v-22z" fill="{BLUE}"/>'
    s += L(98, 30, 112, 30, BLUE, 1.6)
    s += R(114, 10, 50, 40, "#ffffff", 3, f'stroke="{BLUE}"') + R(114, 10, 50, 8, BLUE, 3)
    for j in range(3):
        s += R(118, 22 + j * 8, 42, 4, ["#93c5fd", "#fcd34d", "#86efac"][j], 1)
    return s


def v_quality():
    s = L(14, 52, 158, 52, SL, 1.2)
    s += '<path d="M20,52 C50,52 60,8 86,8 S122,52 152,52" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>'
    s += L(66, 8, 66, 52, SL, 1, 'stroke-dasharray="2 2"') + L(106, 8, 106, 52, SL, 1, 'stroke-dasharray="2 2"')
    for x, y in [(74, 20), (82, 14), (92, 16), (98, 26), (88, 30), (78, 34)]:
        s += C(x, y, 2, BLUE)
    s += C(144, 18, 3.5, "#ef4444") + L(140, 14, 148, 22, "#ffffff", 1.4) + L(148, 14, 140, 22, "#ffffff", 1.4)
    s += C(26, 26, 3.5, "#ef4444") + L(22, 22, 30, 30, "#ffffff", 1.4) + L(30, 22, 22, 30, "#ffffff", 1.4)
    return s


def v_dag():
    nodes = [(24, 29), (64, 14), (64, 44), (106, 29), (146, 29)]
    s = ""
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        s += L(x1 + 9, y1, x2 - 10, y2, SL, 1.5)
    for i, (x, y) in enumerate(nodes):
        c = GRN if i < 4 else AMB
        s += R(x - 10, y - 8, 22, 16, "#ffffff", 4, f'stroke="{c}" stroke-width="1.8"') + C(x - 3, y, 2.5, c) + R(x + 1, y - 1, 7, 2, SL, 1)
    return s


def v_code():
    s = window(18, 2, 136, 54, "#1e293b", dark=True)
    rows = [[("#c084fc", 14), ("#e2e8f0", 30)], [("#60a5fa", 22), ("#fbbf24", 18), ("#e2e8f0", 14)],
            [("#34d399", 10), ("#e2e8f0", 40)], [("#c084fc", 14), ("#60a5fa", 26)], [("#94a3b8", 46)]]
    for j, row in enumerate(rows):
        x = 26 + (8 if j in (2, 3) else 0)
        for c, w in row:
            s += R(x, 15 + j * 8, w, 3.5, c, 1.5)
            x += w + 4
    return s


def v_flask():
    s = f'<path d="M48,4 h16 M51,4 v16 l-14,28 a5,5 0 0 0 4,8 h30 a5,5 0 0 0 4,-8 l-14,-28 v-16" fill="#ffffff" stroke="{BLUE}" stroke-width="1.8"/>'
    s += f'<path d="M42,40 h36 l4,8 a5,5 0 0 1 -4,8 h-36 a5,5 0 0 1 -4,-8z" fill="#93c5fd"/>'
    s += C(54, 46, 2, "#ffffff") + C(64, 42, 1.6, "#ffffff") + C(60, 32, 1.5, BLUE) + C(66, 24, 1.2, BLUE)
    s += R(98, 12, 56, 38, "#ffffff", 3, f'stroke="{SL2}" stroke-dasharray="3 2"')
    for j in range(3):
        s += R(104, 20 + j * 9, 30 - j * 6, 4, "#bfdbfe", 1)
        yy = 22 + j * 9
        if j == 1:
            s += L(143, yy - 2, 148, yy + 3, "#ef4444", 1.6) + L(148, yy - 2, 143, yy + 3, "#ef4444", 1.6)
        else:
            s += f'<path d="M142,{yy} l2.5,2.5 l5,-5" fill="none" stroke="#16a34a" stroke-width="1.6"/>'
    return s


def v_migration():
    s = R(14, 12, 48, 36, "#f8fafc", 3, f'stroke="{SL}" stroke-dasharray="3 2"')
    for j in range(3):
        s += R(20, 18 + j * 9, 36, 5, SL3, 1)
    s += f'<path d="M68,30 h30" stroke="{BLUE}" stroke-width="2" marker-end="url(#arr)"/>'
    s += R(106, 12, 52, 36, "#eff6ff", 3, f'stroke="{BLUE}"')
    for j in range(2):
        s += R(112, 20 + j * 12, 40, 7, "#93c5fd", 1.5)
    return s


def v_mask():
    s = R(30, 6, 112, 46, "#ffffff", 5, f'stroke="{SL2}"') + R(30, 6, 112, 9, BLUE, 5) + R(30, 11, 112, 4, BLUE, 0)
    s += C(50, 32, 9, "#cbd5e1") + f'<path d="M38,50 a12,10 0 0 1 24,0z" fill="#cbd5e1"/>'
    s += f'<text x="68" y="31" font-size="11" font-weight="800" fill="{INK}" letter-spacing="1">•••• ••••</text>'
    s += f'<text x="68" y="44" font-size="11" font-weight="800" fill="{SL}" letter-spacing="1">••/••/••••</text>'
    s += C(140, 46, 9, BLUE) + f'<g transform="translate(134,40)" fill="none" stroke="#fff" stroke-width="1.6"><rect x="1" y="5" width="10" height="7" rx="1.5"/><path d="M3,5 v-2 a3,3 0 0 1 6,0 v2"/></g>'
    return s


def v_merge():
    s = ""
    for i, c in enumerate(["#94a3b8", "#64748b", "#60a5fa", "#fbbf24"]):
        y = 8 + i * 14
        s += R(10, y - 4, 22, 8, c, 2)
        s += f'<path d="M34,{y} C70,{y} 70,30 104,30" fill="none" stroke="{c}" stroke-width="2"/>'
    s += R(106, 16, 56, 28, BLUE, 5) + R(112, 23, 44, 4, "#bfdbfe", 1) + R(112, 32, 30, 4, "#bfdbfe", 1)
    return s


def v_star():
    s = ""
    pts = [(40, 12), (132, 12), (40, 46), (132, 46)]
    for (x, y) in pts:
        s += L(86, 29, x, y, "#5eead4", 1.5)
    for (x, y) in pts:
        s += R(x - 20, y - 8, 40, 16, "#ffffff", 3, f'stroke="{TEAL}"') + R(x - 15, y - 2, 24, 3, "#99f6e4", 1)
    s += R(64, 18, 44, 22, TEAL, 4) + R(70, 24, 32, 3, "#ccfbf1", 1) + R(70, 31, 22, 3, "#ccfbf1", 1)
    return s


def v_robot():
    s = R(60, 14, 52, 38, MAG, 10) + R(66, 22, 40, 18, "#fff0f5", 6)
    s += C(77, 31, 4, MAG) + C(95, 31, 4, MAG) + L(86, 14, 86, 6, MAG, 2) + C(86, 5, 3, MAG)
    s += R(54, 26, 6, 12, "#be185d", 2) + R(112, 26, 6, 12, "#be185d", 2) + R(78, 44, 16, 3, "#fff0f5", 1.5)
    s += star(132, 14, 6, AMB) + star(40, 40, 4.5, AMB)
    return s


def v_forecast():
    s = L(16, 52, 158, 52, SL, 1.2) + L(16, 4, 16, 52, SL, 1.2)
    s += '<path d="M98,30 L118,22 L138,26 L156,14 L156,40 L138,42 L118,36 L98,34z" fill="#e0115f" fill-opacity="0.12"/>'
    s += '<path d="M20,44 L36,38 L50,42 L66,30 L82,34 L98,30" fill="none" stroke="#334155" stroke-width="2" stroke-linejoin="round"/>'
    s += '<path d="M98,30 L118,28 L138,33 L156,26" fill="none" stroke="#e0115f" stroke-width="2" stroke-dasharray="4 3"/>'
    s += L(98, 6, 98, 52, SL, 1, 'stroke-dasharray="2 2"')
    return s


def v_corr():
    s = L(16, 52, 158, 52, SL, 1.2) + L(16, 4, 16, 52, SL, 1.2)
    import random
    rnd = random.Random(3)
    for i in range(22):
        x = 24 + i * 6
        y = 46 - (x - 24) * 0.28 + rnd.uniform(-7, 7)
        s += C(x, y, 2.3, "#f9a8d4" if i % 3 else MAG)
    s += L(22, 48, 156, 10, MAG, 2)
    return s


def v_scatter():
    s = ""
    import random
    rnd = random.Random(7)
    for (cx, cy, c) in [(46, 22, "#e0115f"), (92, 40, "#7c3aed"), (130, 18, "#0891b2")]:
        s += C(cx, cy, 17, c, 'fill-opacity="0.08" stroke-dasharray="3 2" stroke="' + c + '"')
        for i in range(8):
            s += C(cx + rnd.uniform(-11, 11), cy + rnd.uniform(-10, 10), 2.4, c)
    return s


def v_route():
    s = R(16, 2, 140, 54, "#ecfdf5", 4)
    for i in range(1, 5):
        s += L(16 + i * 28, 2, 16 + i * 28, 56, "#d1fae5") + L(16, 2 + i * 11, 156, 2 + i * 11, "#d1fae5")
    s += '<path d="M32,46 C56,46 54,18 84,22 S110,46 138,14" fill="none" stroke="#e0115f" stroke-width="2.2" stroke-dasharray="5 3"/>'
    for (x, y) in [(32, 46), (84, 22), (138, 14)]:
        s += f'<path d="M{x},{y} c-6,-7 -6,-14 0,-14 s6,7 0,14z" fill="#e0115f"/>' + C(x, y - 9, 2, "#ffffff")
    return s


def v_chatai():
    s = f'<path d="M20,6 h70 a4,4 0 0 1 4,4 v12 a4,4 0 0 1 -4,4 h-60 l-8,6 v-6 h-2 a4,4 0 0 1 -4,-4 v-12 a4,4 0 0 1 4,-4z" fill="#f1f5f9"/>'
    s += R(26, 12, 50, 3, SL, 1.5) + R(26, 18, 34, 3, SL, 1.5)
    s += f'<path d="M66,28 h86 a4,4 0 0 1 4,4 v16 a4,4 0 0 1 -4,4 h-2 v6 l-8,-6 h-76 a4,4 0 0 1 -4,-4 v-16 a4,4 0 0 1 4,-4z" fill="{MAG}"/>'
    s += R(74, 34, 40, 3, "#fce7f3", 1.5)
    for i, hh in enumerate([6, 10, 8, 13]):
        s += R(120 + i * 7, 47 - hh, 4.5, hh, "#fce7f3", 1)
    s += star(160, 14, 6, AMB)
    return s


def v_users():
    s = ""
    for k, (x, c) in enumerate([(56, "#94a3b8"), (110, "#64748b"), (83, "#334155")]):
        y = 10 if k == 2 else 16
        s += C(x, y + 9, 9, c) + f'<path d="M{x-17},{y+42} a17,15 0 0 1 34,0z" fill="{c}"/>'
    return s


def v_pulse():
    s = R(14, 2, 144, 54, "#0f172a", 4)
    for i in range(1, 5):
        s += L(14, 2 + i * 11, 158, 2 + i * 11, "#1e293b")
    s += '<path d="M20,32 h26 l6,-16 l8,30 l7,-22 l5,8 h22 l6,-12 l7,20 l5,-8 h30" fill="none" stroke="#34d399" stroke-width="2" stroke-linejoin="round"/>'
    for i, c in enumerate(["#34d399", "#34d399", "#fbbf24", "#34d399"]):
        s += C(126 + i * 8, 10, 2.6, c)
    return s


def v_archive():
    s = R(52, 10, 68, 12, "#cbd5e1", 2) + R(56, 22, 60, 32, "#e2e8f0", 2) + R(76, 28, 20, 4, SL, 2)
    s += L(46, 6, 126, 56, "#ef4444", 2.4) + L(126, 6, 46, 56, "#ef4444", 2.4)
    return s


VISUALS = {
    "dashboard": v_dashboard, "sheet": v_sheet, "erp": v_erp, "crm": v_crm, "db": v_db, "shelf": v_shelf,
    "panel": v_panel, "web": v_web, "phone": v_phone, "truck": v_truck, "store": v_store, "tags": v_tags,
    "card": v_card, "reviews": v_reviews, "buildings": v_buildings, "tariffs": v_tariffs, "funnel": v_funnel,
    "quality": v_quality, "dag": v_dag, "code": v_code, "flask": v_flask, "migration": v_migration,
    "mask": v_mask, "merge": v_merge, "star": v_star, "robot": v_robot, "forecast": v_forecast, "corr": v_corr,
    "scatter": v_scatter, "route": v_route, "chatai": v_chatai, "users": v_users, "pulse": v_pulse, "archive": v_archive,
}


def draw(name, x, y, var=0):
    fn = VISUALS[name]
    inner = fn(var) if fn.__code__.co_argcount else fn()
    return f'<g transform="translate({x},{y})">{inner}</g>'
