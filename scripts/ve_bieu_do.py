"""Vẽ biểu đồ Task 1 từ DU_LIEU ra docs/assets. Số liệu là giả định, chỉ để luyện tập."""

import math
from pathlib import Path

DICH = Path(__file__).parents[1] / "docs" / "assets"
MAU = ["#2a78d6", "#d95f1e", "#128a5e", "#a5429a", "#6f7782"]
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
    "am-nhac": {
        "kieu": "duong",
        "ten": "How adults listened to music, 2005 to 2025",
        "don_vi": "% of adults using each format at least once a week",
        "tran": 80,
        "buoc": 10,
        "ghi_so": True,
        "nhan": ["2005", "2010", "2015", "2020", "2025"],
        "day": {
            "Radio": [70, 66, 60, 50, 44],
            "CDs": [60, 48, 32, 14, 4],
            "Downloads": [12, 30, 44, 26, 14],
            "Streaming": [2, 6, 22, 60, 72],
        },
    },
    "viec-lam": {
        "kieu": "duong",
        "ten": "Workers in three sectors in one town, 1990 to 2020",
        "don_vi": "Thousands of workers",
        "tran": 50,
        "ghi_so": True,
        "nhan": ["1990", "2000", "2010", "2020"],
        "day": {
            "Farming": [30, 22, 14, 8],
            "Manufacturing": [18, 28, 24, 15],
            "Services": [10, 16, 30, 42],
        },
    },
    "do-dung": {
        "kieu": "cot",
        "ten": "Households owning five items in one country",
        "don_vi": "% of households",
        "tran": 100,
        "nhan": ["Washing machine", "Car", "Computer", "Bicycle", "Air conditioner"],
        "day": {
            "City households": [92, 48, 80, 35, 64],
            "Village households": [70, 76, 45, 62, 20],
        },
    },
    "nganh-hoc": {
        "kieu": "cot",
        "ten": "New students in five university subjects in one country",
        "don_vi": "Thousands of students",
        "tran": 100,
        "nhan": ["Business", "Engineering", "Arts", "Medicine", "Computing"],
        "day": {"2005": [60, 45, 50, 30, 15], "2025": [85, 60, 25, 35, 70]},
    },
    "rac": {
        "kieu": "tron",
        "ten": "How household waste was dealt with in one town",
        "hinh": {
            "2005": {"Landfill": 62, "Burned": 20, "Recycled": 13, "Compost": 5},
            "2025": {"Landfill": 25, "Burned": 22, "Recycled": 40, "Compost": 13},
        },
    },
    "di-lam": {
        "kieu": "tron",
        "ten": "How people in one town travelled to work",
        "hinh": {
            "2000": {"Car": 50, "Bus": 22, "Train": 9, "Bicycle": 6, "On foot": 13},
            "2020": {"Car": 38, "Bus": 15, "Train": 20, "Bicycle": 15, "On foot": 12},
        },
    },
    "nuoc-nganh": {
        "kieu": "tron",
        "ten": "Water used in one town by sector, 2025",
        "hinh": {"": {"Farming": 55, "Industry": 22, "Homes": 18, "Other": 5}},
    },
    "nuoc-nha": {
        "kieu": "cot",
        "ten": "Water used at home per person per day in the same town",
        "don_vi": "Litres",
        "tran": 60,
        "buoc": 10,
        "nhan": ["Showers", "Toilets", "Laundry", "Kitchen", "Garden"],
        "day": {"2005": [50, 40, 30, 10, 15], "2025": [45, 25, 20, 10, 20]},
    },
    "rap-phim": {
        "kieu": "duong",
        "ten": "Tickets sold by two cinemas in one town, 2005 to 2025",
        "don_vi": "Thousands of tickets",
        "tran": 350,
        "ghi_so": True,
        "nhan": ["2005", "2010", "2015", "2020", "2025"],
        "day": {
            "City centre": [300, 260, 190, 120, 80],
            "Retail park": [150, 220, 280, 310, 330],
        },
    },
    "nuoc-cam": {
        "kieu": "quy-trinh",
        "ten": "How orange juice is produced",
        "buoc": [
            ("1. Pick", "by hand, on farms"),
            ("2. Transport", "by lorry, to the factory"),
            ("3. Wash and sort", "damaged fruit removed"),
            ("4. Squeeze", "peel goes to animal feed"),
            ("5. Heat", "to 90°C, for 30 seconds"),
            ("6. Cool", "to 4°C"),
            ("7. Fill", "1-litre cartons, sealed"),
            ("8. Deliver", "cold lorries, to shops"),
        ],
    },
    "ao-thun": {
        "kieu": "quy-trinh",
        "ten": "How cotton T-shirts are made",
        "buoc": [
            ("1. Harvest", "cotton picked by machine"),
            ("2. Clean", "seeds removed"),
            ("3. Spin", "fibres twisted into thread"),
            ("4. Knit", "thread made into cloth"),
            ("5. Dye", "colour added, then dried"),
            ("6. Cut and sew", "by workers, on machines"),
            ("7. Pack", "folded, boxed, sent to shops"),
        ],
    },
    "truong-hoc": {
        "kieu": "ban-do",
        "ten": "A secondary school in 2005 and 2025",
        "dai": [("School Road", 252, 22, "#8a8a8a", 268, "#fff")],
        "ban_do": {
            "2005": [
                ("Playing field", 10, 20, 280, 110, "#dcefc2"),
                ("Garden", 10, 150, 60, 90, "#bfe0c3"),
                ("Main building", 80, 150, 110, 90, "#c9d9f2"),
                ("Car park", 200, 150, 90, 90, "#dddddd"),
            ],
            "2025": [
                ("Playing field", 10, 20, 110, 110, "#dcefc2"),
                ("Library", 126, 20, 58, 110, "#f2c4b0"),
                ("Sports hall", 190, 20, 100, 110, "#e3d3ee"),
                ("Car park", 10, 150, 60, 90, "#dddddd"),
                ("Main building", 80, 150, 110, 90, "#c9d9f2"),
                ("Science block", 200, 150, 90, 90, "#f3e6b3"),
            ],
        },
    },
    "bo-bien": {
        "kieu": "ban-do",
        "ten": "A seaside town in 1990 and 2025",
        "dai": [
            ("Coast road", 150, 20, "#8a8a8a", 165, "#fff"),
            ("Beach", 236, 22, "#f7ecc9", 252, "#333"),
            ("Sea", 258, 32, "#9cc8ee", 279, "#333"),
        ],
        "ban_do": {
            "1990": [
                ("Farmland", 10, 20, 130, 110, "#f3e6b3"),
                ("Houses", 150, 20, 140, 50, "#e3d3ee"),
                ("Fish market", 150, 80, 140, 50, "#f2c4b0"),
                ("Fishing port", 10, 176, 100, 54, "#c9d9f2"),
                ("Open land", 120, 176, 170, 54, "#dcefc2"),
            ],
            "2025": [
                ("Golf course", 10, 20, 130, 110, "#dcefc2"),
                ("Houses", 150, 20, 140, 50, "#e3d3ee"),
                ("Supermarket", 150, 80, 84, 50, "#f2c4b0"),
                ("Car park", 238, 80, 52, 50, "#dddddd"),
                ("Marina", 10, 176, 100, 54, "#c9d9f2"),
                ("Hotel", 120, 176, 70, 54, "#f3e6b3"),
                ("Restaurants", 196, 176, 94, 54, "#f2c4b0"),
            ],
        },
    },
}
RONG, CAO, TRAI, PHAI, TREN, DUOI = 640, 380, 62, 24, 78, 44


def chu(x, y, s, neo="middle", co=13, dam=False, mau="#333"):
    w = ' font-weight="700"' if dam else ""
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{neo}" font-size="{co}" fill="{mau}"{w}>{s}</text>'  # noqa: E501


def ve(d):
    if d["kieu"] in VE_KHAC:
        return VE_KHAC[d["kieu"]](d)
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
    buoc = d.get("buoc") or d["tran"] // (7 if d["tran"] % 7 == 0 else 5)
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
            for i, v in enumerate(so if d.get("ghi_so") else []):
                # Số nằm trên điểm; nếu có đường khác ở sát phía trên thì đặt xuống dưới.
                lech = [khac[i] - v for khac in d["day"].values() if khac is not so]
                sat_tren = any(0 < g < d["tran"] / 10 for g in lech)
                sat_duoi = any(-d["tran"] / 10 < g < 0 for g in lech)
                ra.append(chu(x(i), y(v) + (18 if sat_tren and not sat_duoi else -9), v, co=12))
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


def ve_quy_trinh(buoc=BUOC, ten_hinh="Making heating logs from used coffee grounds"):
    ra = khung(46 + 112 * -(-len(buoc) // 3), ten_hinh)
    w, h = 184, 74
    for i, (ten, ghi) in enumerate(buoc):
        hang, cot = divmod(i, 3)
        x, y = 14 + cot * (w + 30), 54 + hang * 112
        ra.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#eef4fc" '
            f'stroke="{MAU[0]}" stroke-width="1.5"/>'
        )
        ra += [chu(x + w / 2, y + 32, ten, co=15, dam=True), chu(x + w / 2, y + 54, ghi, co=12.5)]
        if i + 1 == len(buoc):
            continue
        if cot < 2:
            d = f"M{x + w + 3} {y + h / 2}H{x + w + 27}"
        else:
            d = f"M{x + w / 2} {y + h + 3}V{y + h + 19}H{14 + w / 2}V{y + 109}"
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


# Mỗi dải chạy ngang cả bản đồ: nhãn, y, cao, màu, y của chữ, màu chữ.
DAI = [("Main road", 128, 20, "#8a8a8a", 143, "#fff"), ("River", 256, 26, "#9cc8ee", 274, "#333")]


def ve_ban_do(ban_do=BAN_DO, ten_hinh="A village in 1990 and 2020", dai=DAI):
    ra = khung(370, ten_hinh)
    for k, (nam, khu) in enumerate(ban_do.items()):
        ox, oy = 12 + k * 316, 62
        ra.append(chu(ox + 150, oy - 8, nam, co=15, dam=True))
        ra.append(
            f'<rect x="{ox}" y="{oy}" width="300" height="290" fill="#fafafa" stroke="#999"/>'
        )
        for ten, y, h, mau, y_chu, mau_chu in dai:
            ra.append(f'<rect x="{ox}" y="{oy + y}" width="300" height="{h}" fill="{mau}"/>')
            ra.append(chu(ox + 150, oy + y_chu, ten, co=12, mau=mau_chu))
        for ten, x, y, w, h, mau in khu:
            ra.append(
                f'<rect x="{ox + x}" y="{oy + y}" width="{w}" height="{h}" fill="{mau}" '
                'stroke="#777"/>'
            )
            ra.append(chu(ox + x + w / 2, oy + y + h / 2 + 4, ten, co=12))
    ra.append(chu(RONG - 34, 32, "N", co=14, dam=True))
    ra.append('<path d="M624 38V14" stroke="#333" stroke-width="2" marker-end="url(#m)"/>')
    return "\n".join([*ra, "</svg>", ""])


def ve_tron(d):
    """Một hoặc hai biểu đồ tròn; mỗi phần ghi tên và tỷ lệ ngay bên ngoài."""
    hinh, r, cy = d["hinh"], 76, 212
    ra = khung(346, d["ten"])
    mau = {}
    for phan in hinh.values():
        for ten in phan:
            if ten not in mau:
                mau[ten] = MAU[len(mau)]
    for k, (nhan, phan) in enumerate(hinh.items()):
        cx = RONG * (2 * k + 1) / (2 * len(hinh))
        if nhan:
            ra.append(chu(cx, 64, nhan, co=15, dam=True))
        goc = 0.0
        for ten, v in phan.items():
            dau, goc = goc, goc + v / 100 * math.tau
            x0, y0 = cx + r * math.sin(dau), cy - r * math.cos(dau)
            x1, y1 = cx + r * math.sin(goc), cy - r * math.cos(goc)
            ra.append(
                f'<path d="M{cx:.1f} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 {int(v > 50)} 1 '
                f'{x1:.1f} {y1:.1f}Z" fill="{mau[ten]}" stroke="#fff" stroke-width="2"/>'
            )
            s, c = math.sin((dau + goc) / 2), math.cos((dau + goc) / 2)
            neo = "start" if s > 0.35 else "end" if s < -0.35 else "middle"
            lx, ly = cx + (r + 10) * s, cy - (r + 26) * c
            ra += [chu(lx, ly - 2, ten, neo, 15, True), chu(lx, ly + 15, f"{v}%", neo, 15)]
    return "\n".join([*ra, "</svg>", ""])


VE_KHAC = {
    "tron": ve_tron,
    "quy-trinh": lambda d: ve_quy_trinh(d["buoc"], d["ten"]),
    "ban-do": lambda d: ve_ban_do(d["ban_do"], d["ten"], d["dai"]),
}

if __name__ == "__main__":
    (DICH / "task1-quy-trinh.svg").write_text(ve_quy_trinh(), encoding="utf-8")
    (DICH / "task1-ban-do.svg").write_text(ve_ban_do(), encoding="utf-8")
    for ten, d in DU_LIEU.items():
        (DICH / f"task1-{ten}.svg").write_text(ve(d), encoding="utf-8")
