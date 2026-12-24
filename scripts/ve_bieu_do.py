"""Vẽ biểu đồ Task 1 từ DU_LIEU ra docs/assets. Số liệu là giả định, chỉ để luyện tập."""

from pathlib import Path

DICH = Path(__file__).parents[1] / "docs" / "assets"
MAU = ["#2a78d6", "#d95f1e", "#128a5e"]
DU_LIEU = {
    "dien": {
        "kieu": "duong",
        "ten": "Share of electricity by source, 2000 to 2020",
        "don_vi": "% of electricity",
        "tran": 70,
        "nhan": ["2000", "2005", "2010", "2015", "2020"],
        "day": {
            "Coal": [60, 55, 45, 30, 15],
            "Gas": [25, 28, 30, 32, 30],
            "Wind and solar": [2, 4, 10, 22, 40],
        },
    },
    "giai-tri": {
        "kieu": "cot",
        "ten": "Hours per week spent on leisure activities",
        "don_vi": "Hours per week",
        "tran": 25,
        "nhan": ["Television", "Social media", "Reading", "Sport"],
        "day": {"Aged 16 to 24": [8, 20, 3, 5], "Aged 55 to 64": [22, 6, 7, 3]},
    },
    "chi-tieu": {
        "kieu": "cot",
        "ten": "Average monthly household spending in one city",
        "don_vi": "US dollars",
        "tran": 700,
        "nhan": ["Housing", "Food", "Transport", "Entertainment"],
        "day": {"2005": [300, 350, 120, 80], "2025": [620, 410, 160, 150]},
    },
}
RONG, CAO, TRAI, PHAI, TREN, DUOI = 640, 380, 62, 24, 78, 44


def chu(x, y, s, neo="middle", co=13, dam=False, mau="#333"):
    w = ' font-weight="700"' if dam else ""
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{neo}" font-size="{co}" fill="{mau}"{w}>{s}</text>'  # noqa: E501


def ve(d):
    duong = d["kieu"] == "duong"
    phai = 120 if duong else PHAI
    rong, cao = RONG - TRAI - phai, CAO - TREN - DUOI

    def y(v):
        return TREN + cao * (1 - v / d["tran"])

    ra = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {RONG} {CAO}" '
        'font-family="Arial, Helvetica, sans-serif">',
        f'<rect width="{RONG}" height="{CAO}" fill="#fff"/>',
        chu(RONG / 2, 24, d["ten"], co=16, dam=True),
        chu(14, 60, d["don_vi"], "start", 12, mau="#555"),
    ]
    buoc = d["tran"] // (7 if d["tran"] % 7 == 0 else 5)
    for v in range(0, d["tran"] + 1, buoc):
        nen = "#888" if v == 0 else "#e2e2e2"
        ra.append(
            f'<line x1="{TRAI}" x2="{TRAI + rong}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="{nen}"/>'
        )
        ra.append(chu(TRAI - 8, y(v) + 4, v, "end", 12, mau="#555"))
    n = len(d["nhan"])
    if duong:

        def x(i):
            return TRAI + 16 + (rong - 32) * i / (n - 1)
    else:

        def x(i):
            return TRAI + rong * (i + 0.5) / n

    ra += [chu(x(i), CAO - 20, s) for i, s in enumerate(d["nhan"])]
    for k, (ten, so) in enumerate(d["day"].items()):
        mau = MAU[k]
        if duong:
            diem = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(so))
            ra.append(f'<polyline points="{diem}" fill="none" stroke="{mau}" stroke-width="2.5"/>')
            ra += [
                f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="4.5" fill="{mau}" '
                'stroke="#fff" stroke-width="1.5"/>'
                for i, v in enumerate(so)
            ]
            ra.append(chu(x(n - 1) + 14, y(so[-1]) + 5, ten, "start", 13, True))
        else:
            w = 34
            for i, v in enumerate(so):
                trai = x(i) - w - 1 + k * (w + 2)
                ra.append(
                    f'<rect x="{trai:.1f}" y="{y(v):.1f}" width="{w}" '
                    f'height="{y(0) - y(v):.1f}" fill="{mau}"/>'
                )
                ra.append(chu(trai + w / 2, y(v) - 6, v, co=12))
            lx = RONG - PHAI - 280 + k * 145
            ra.append(f'<rect x="{lx}" y="49" width="13" height="13" fill="{mau}"/>')
            ra.append(chu(lx + 19, 60, ten, "start"))
    return "\n".join([*ra, "</svg>", ""])


BUOC = [
    ("1. Collect", "from cafés, by lorry"),
    ("2. Dry", "oven, 90°C, 3 hours"),
    ("3. Mix with wax", "4 parts coffee : 1 part wax"),
    ("4. Press", "machine makes logs"),
    ("5. Cool", "2 hours"),
    ("6. Pack", "into boxes, for shops"),
]


def khung(cao, ten):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {RONG} {cao}" '
        'font-family="Arial, Helvetica, sans-serif">',
        '<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#555"/></marker></defs>',
        f'<rect width="{RONG}" height="{cao}" fill="#fff"/>',
        chu(RONG / 2, 26, ten, co=16, dam=True),
    ]


def ve_quy_trinh():
    ra = khung(270, "Making heating logs from used coffee grounds")
    w, h = 184, 74
    for i, (ten, ghi) in enumerate(BUOC):
        hang, cot = divmod(i, 3)
        x, y = 14 + cot * (w + 30), 54 + hang * 112
        ra.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#eef4fc" '
            f'stroke="{MAU[0]}" stroke-width="1.5"/>'
        )
        ra += [chu(x + w / 2, y + 32, ten, co=15, dam=True), chu(x + w / 2, y + 54, ghi, co=12.5)]
        if cot < 2:
            d = f"M{x + w + 3} {y + h / 2}H{x + w + 27}"
        elif hang == 0:
            d = f"M{x + w / 2} {y + h + 3}V{y + h + 19}H{14 + w / 2}V{y + 109}"
        else:
            continue
        ra.append(
            f'<path d="{d}" fill="none" stroke="#555" stroke-width="1.8" marker-end="url(#m)"/>'
        )
    return "\n".join([*ra, "</svg>", ""])


# Mỗi khu: nhãn, x, y, rộng, cao, màu. Toạ độ tính trong một bản đồ rộng 300.
BAN_DO = {
    "1990": [
        ("Farmland", 10, 20, 222, 100, "#f3e6b3"),
        ("Shop", 240, 80, 50, 40, "#f2c4b0"),
        ("School", 10, 156, 60, 54, "#c9d9f2"),
        ("Wood", 150, 156, 140, 90, "#bfe0c3"),
    ],
    "2020": [
        ("Housing estate", 10, 20, 122, 100, "#e3d3ee"),
        ("Supermarket", 140, 20, 92, 56, "#f2c4b0"),
        ("Car park", 140, 82, 92, 38, "#dddddd"),
        ("Café", 240, 80, 50, 40, "#f2c4b0"),
        ("School", 10, 156, 120, 54, "#c9d9f2"),
        ("Sports ground", 134, 156, 82, 90, "#dcefc2"),
        ("Wood", 220, 156, 70, 90, "#bfe0c3"),
    ],
}


def ve_ban_do():
    ra = khung(370, "A village in 1990 and 2020")
    for k, (nam, khu) in enumerate(BAN_DO.items()):
        ox, oy = 12 + k * 316, 62
        ra.append(chu(ox + 150, oy - 8, nam, co=15, dam=True))
        ra.append(
            f'<rect x="{ox}" y="{oy}" width="300" height="290" fill="#fafafa" stroke="#999"/>'
        )
        ra.append(f'<rect x="{ox}" y="{oy + 128}" width="300" height="20" fill="#8a8a8a"/>')
        ra.append(chu(ox + 150, oy + 143, "Main road", co=12, mau="#fff"))
        ra.append(f'<rect x="{ox}" y="{oy + 256}" width="300" height="26" fill="#9cc8ee"/>')
        ra.append(chu(ox + 150, oy + 274, "River", co=12))
        for ten, x, y, w, h, mau in khu:
            ra.append(
                f'<rect x="{ox + x}" y="{oy + y}" width="{w}" height="{h}" fill="{mau}" '
                'stroke="#777"/>'
            )
            ra.append(chu(ox + x + w / 2, oy + y + h / 2 + 4, ten, co=12))
    ra.append(chu(RONG - 34, 32, "N", co=14, dam=True))
    ra.append('<path d="M624 38V14" stroke="#333" stroke-width="2" marker-end="url(#m)"/>')
    return "\n".join([*ra, "</svg>", ""])


if __name__ == "__main__":
    (DICH / "task1-quy-trinh.svg").write_text(ve_quy_trinh(), encoding="utf-8")
    (DICH / "task1-ban-do.svg").write_text(ve_ban_do(), encoding="utf-8")
    for ten, d in DU_LIEU.items():
        (DICH / f"task1-{ten}.svg").write_text(ve(d), encoding="utf-8")
