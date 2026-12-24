"""Hook của MkDocs: dựng bảng từ và phần luyện nhớ từ du-lieu/tu-vung/*.txt.

Mỗi dòng dữ liệu: `cụm tiếng Anh | nghĩa | câu ví dụ có [phần cần nhớ] | cách nói tương đương; ...`,
trường cuối không bắt buộc. Dấu * đầu dòng là cụm cốt lõi, dòng bắt đầu bằng # mở nhóm mới.
Trong trang Markdown:
  <!-- bang-tu: giao-duc -->            chèn bảng từ
  <!-- luyen-tu: giao-duc cong-nghe --> chèn phần luyện nhớ, `tat-ca` là mọi bộ
  <!-- sua-loi -->                      chèn phần sửa lỗi ngữ pháp từ du-lieu/sua-loi.txt
"""

import html
import json
import re
from pathlib import Path

from markdown.extensions.toc import slugify

GOC = Path(__file__).parents[1]
THU_MUC = GOC / "du-lieu" / "tu-vung"
# Ngày học -> các mẫu ngữ pháp của ngày đó.
NGAY = {
    1: range(1, 6),
    2: range(6, 11),
    3: range(11, 15),
    4: range(15, 20),
    5: range(22, 26),
    6: range(20, 22),
}


def doc_bo(ma):
    nhom, ra = "", []
    for dong in (THU_MUC / f"{ma}.txt").read_text(encoding="utf-8").splitlines():
        if dong.startswith("#"):
            nhom = dong[1:].strip()
        elif dong.strip():
            en, vi, vd, *them = (s.strip() for s in dong.split(" | "))
            truoc, dap_an, sau = re.fullmatch(r"(.*)\[(.+)\](.*)", vd).groups()
            ra.append(
                {
                    "id": f"{ma}/{en.removeprefix('* ')}",
                    "en": en.removeprefix("* "),
                    "vi": vi,
                    "nhom": nhom,
                    "loi": en.startswith("* "),
                    "vd": [truoc, dap_an, sau],
                    "khac": [s.strip() for s in them[0].split(";")] if them else [],
                }
            )
    return ra


def moi_bo():
    return sorted(p.stem for p in THU_MUC.glob("*.txt"))


def bang_tu(ma):
    ra, nhom = [], None
    for t in doc_bo(ma):
        if t["nhom"] != nhom or nhom is None:
            nhom = t["nhom"]
            if nhom:
                ra.append(f"\n**{nhom}**\n")
            ra.append("| Cụm từ | Nghĩa | Ví dụ |\n|---|---|---|")
        sao = " ★" if t["loi"] else ""
        truoc, dap_an, sau = t["vd"]
        ra.append(f"| **{t['en']}**{sao} | {t['vi']} | {truoc}**{dap_an}**{sau} |")
    return "\n".join(ra) + "\n"


def luyen_tu(cac_ma):
    bo = [t for ma in (moi_bo() if cac_ma == ["tat-ca"] else cac_ma) for t in doc_bo(ma)]
    du_lieu = html.escape(json.dumps(bo, ensure_ascii=False), quote=True)
    return f'<div class="luyen-tu" data-tu="{du_lieu}">Phần luyện từ cần bật JavaScript.</div>\n'


def link_mau():
    """Số thứ tự của mẫu -> đường dẫn từ trang luyện tập tới mục dạy mẫu đó."""
    return {
        int(so): f"../{trang.stem}/#{slugify(f'{so}. {ten}', '-')}"
        for trang in sorted((GOC / "docs" / "ngu-phap").glob("[a-d]-*.md"))
        for so, ten in re.findall(r"^## (\d+)\. (.+)$", trang.read_text(encoding="utf-8"), re.M)
    }


def doc_sua_loi():
    ngay = {mau: n for n, cac_mau in NGAY.items() for mau in cac_mau}
    link, ra = link_mau(), []
    for dong in (GOC / "du-lieu" / "sua-loi.txt").read_text(encoding="utf-8").splitlines():
        if not dong.strip() or dong.startswith("#"):
            continue
        mau, goc, sua, giai = (s.strip() for s in dong.split(" | "))
        cac_cach = [s.strip() for s in sua.split(" // ")]
        ra.append(
            {
                "id": cac_cach[0],
                "mau": int(mau),
                "ngay": ngay[int(mau)],
                "goc": cac_cach[0] if goc == "=" else goc,
                "dungSan": goc == "=",
                "sua": cac_cach,
                "giai": giai,
                "link": link[int(mau)],
            }
        )
    return ra


def sua_loi():
    du_lieu = html.escape(json.dumps(doc_sua_loi(), ensure_ascii=False), quote=True)
    return f'<div class="sua-loi" data-cau="{du_lieu}">Phần sửa lỗi cần bật JavaScript.</div>\n'


def on_page_markdown(markdown, **_):
    markdown = re.sub(r"<!-- bang-tu: ([\w-]+) -->", lambda m: bang_tu(m[1]), markdown)
    markdown = re.sub(r"<!-- sua-loi -->", lambda _: sua_loi(), markdown)
    return re.sub(r"<!-- luyen-tu: ([\w -]+?) -->", lambda m: luyen_tu(m[1].split()), markdown)
