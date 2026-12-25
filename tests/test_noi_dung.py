"""Kiểm tra bộ từ, bài mẫu, lịch học, số liệu Task 1 và cách trình bày của các trang."""

import re
from collections import Counter
from pathlib import Path

import pytest

from scripts import hooks, ve_bieu_do

GOC = Path(__file__).parents[1]
DOCS = GOC / "docs"
TRANG = sorted(DOCS.rglob("*.md"))
NOI_DUNG = {p.relative_to(DOCS).as_posix(): p.read_text(encoding="utf-8") for p in TRANG}
BO_TU = {ma: hooks.doc_bo(ma) for ma in hooks.moi_bo()}
CHU_DE = {p.stem for p in (DOCS / "chu-de").glob("*.md")} - {"index"}


BAT_QUY_TAC = {
    *(("be", dang) for dang in ("is", "are", "was", "were")),
    ("rise", "rose"),
    ("fall", "fell"),
    ("overtake", "overtook"),
}


def dem_tu(text):
    return len(re.findall(r"\S*\w\S*", text))


def test_so_cum_khop_so_ghi_trong_bai():
    tong = sum(map(len, BO_TU.values()))
    assert f"{tong} cụm" in NOI_DUNG["tu-vung/index.md"]
    assert f"{tong} cụm" in (GOC / "README.X.md").read_text(encoding="utf-8")
    for ma, so in {
        "chuc-nang": len(BO_TU["chuc-nang"]),
        "tu-chinh-xac": len(BO_TU["tu-chinh-xac"]),
        "task-1": len(BO_TU["task-1"]),
    }.items():
        assert re.search(rf"\({ma}\.md\) \| {so} \|", NOI_DUNG["tu-vung/index.md"])
    tong_chu_de = sum(len(BO_TU[ma]) for ma in CHU_DE)
    assert re.search(rf"chu-de/index\.md\) \| {tong_chu_de} \|", NOI_DUNG["tu-vung/index.md"])


def test_moi_trang_deu_co_trong_muc_luc():
    nav = (GOC / "mkdocs.yml").read_text(encoding="utf-8").split("\nnav:\n")[1]
    trong_nav = re.findall(r": ([\w/-]+\.md)$", nav, re.M)
    assert sorted(trong_nav) == sorted(NOI_DUNG)


def test_khong_co_cum_trung():
    dem = Counter(t["en"].lower() for bo in BO_TU.values() for t in bo)
    assert [k for k, v in dem.items() if v > 1] == []


@pytest.mark.parametrize("ma", BO_TU)
def test_cau_vi_du_chua_cum_can_nho(ma):
    """Phần trong ngoặc phải là chính cụm đó, cho phép chia động từ."""
    bo = BO_TU[ma]
    assert sum(t["loi"] for t in bo) >= 6
    for t in bo:
        truoc, dap_an, sau = t["vd"]
        cum, da = t["en"].lower().split(), dap_an.lower().split()
        assert len(cum) == len(da), t["en"]
        khac = [
            (a, b)
            for a, b in zip(cum, da, strict=True)
            if a[:2] != b[:2] and (a, b) not in BAT_QUY_TAC
        ]
        assert khac == [], t["en"]
        assert (truoc + dap_an)[0].isupper() and (dap_an + sau).endswith("."), t["en"]


def test_moi_bo_tu_deu_co_trang():
    tat_ca = "\n".join(NOI_DUNG.values())
    assert set(re.findall(r"<!-- bang-tu: ([\w-]+) -->", tat_ca)) == set(BO_TU)
    assert set(re.findall(r"<!-- luyen-tu: ([\w-]+) -->", tat_ca)) == {*BO_TU, "tat-ca"}


def bai_mau():
    mau = re.compile(r"^( *)<!-- mau (\d+)-(\d+) -->\n((?:\1>.*\n)+)", re.M)
    for ten, text in NOI_DUNG.items():
        for m in mau.finditer(text):
            bai = re.sub(r"^ *> ?", "", m[4], flags=re.M)
            yield pytest.param(bai, int(m[2]), int(m[3]), id=f"{ten}-{dem_tu(bai)}")


@pytest.mark.parametrize("bai,it,nhieu", list(bai_mau()))
def test_bai_mau_dung_so_tu(bai, it, nhieu):
    assert it <= dem_tu(bai) <= nhieu


def test_du_bai_mau():
    so = Counter(p.id.split("/")[0] for p in bai_mau())
    # 24 đề, đề 19 có bài ở kho; mỗi dạng đề một bài; mỗi loại hình Task 1 hai bài.
    assert (so["bai-mau-de"], so["dang-de"], so["task-1"]) == (23, 5, 14)


@pytest.mark.parametrize("ngay", range(1, 8))
def test_lich_moi_ngay_cong_dung(ngay):
    text = NOI_DUNG[f"ngay/{ngay}.md"]
    dong = re.findall(r"^\| (?:\*\*Tổng\*\*|\d+\. [^|]+) \| (\d+) \| (\d+) \|$", text, re.M)
    *viec, tong = [(int(a), int(b)) for a, b in dong]
    assert (sum(a for a, _ in viec), sum(b for _, b in viec)) == tong
    assert 150 <= tong[0] <= 240 and 105 <= tong[1] <= 120


def test_du_25_mau_va_moi_mau_co_loi_va_bai_tap():
    so = []
    for ten in ("a-cau-dung", "b-noi-y", "c-cau-giau-thong-tin", "d-task-1"):
        for khoi in re.split(r"^## (?=\d+\. )", NOI_DUNG[f"ngu-phap/{ten}.md"], flags=re.M)[1:]:
            so.append(int(khoi.split(".")[0]))
            assert "Lỗi hay gặp" in khoi and "**Bài tập.**" in khoi and "Đáp án" in khoi
    assert so == list(range(1, 26))
    danh_sach = re.findall(r"^\| (\d) \| \[(\d+)\.", NOI_DUNG["ngu-phap/index.md"], re.M)
    assert [int(m) for _, m in danh_sach] == list(range(1, 26))


def test_so_de():
    text = NOI_DUNG["kho/de-luyen.md"]
    assert [int(n) for n in re.findall(r"^(\d+)\. \*\*", text, re.M)] == list(range(1, 25))


def test_moi_de_task_2_co_dan_y_va_bai_mau():
    khoi = re.split(r"^\d+\. (?=\*\*)", NOI_DUNG["kho/de-luyen.md"], flags=re.M)[1:]
    assert len(khoi) == 24
    for so, k in enumerate(khoi, 1):
        if so == 19:
            assert "bai-mau.md#dang" in k
            continue
        assert f"Dàn ý đề {so}" in k, so
        trang = re.search(rf"\[đề {so}\]\(\.\./(bai-mau-de/[\w-]+\.md)#e-{so}-", k)[1]
        # Bài mẫu phải chép đúng nguyên văn đề.
        de = re.match(r"\*\*\w+\*\* (\*[^\n]+\*)\n", k)[1]
        phan = NOI_DUNG[trang].split(f"## Đề {so}:")[1].split("\n## ")[0]
        assert f"> {de}" in phan, so


def test_bang_y_tuong_du_y():
    for ma in CHU_DE:
        bang = NOI_DUNG[f"chu-de/{ma}.md"].split("tưởng\n", 1)[1].split("\n## ")[0]
        assert len(re.findall(r"^\|", bang, re.M)) - 2 >= 8, ma


def test_chu_de_du_bai_tap():
    for ma in CHU_DE:
        dich, dap = NOI_DUNG[f"chu-de/{ma}.md"].split("**B. Dịch câu")[1].split("??? success")
        dap = dap.split("**C. Viết đoạn.**")[0]
        assert re.findall(r"^(\d)\. ", dich, re.M) == list("12345678"), ma
        assert re.findall(r"^    (\d)\. \*", dap, re.M) == list("12345678"), ma


def test_cum_trong_bai_viet_doan_co_trong_bo_tu():
    tat_ca = {t["en"] for bo in BO_TU.values() for t in bo}
    for ma in CHU_DE:
        dong = re.search(r"ít nhất \*\*ba\*\* cụm: (.+)", NOI_DUNG[f"chu-de/{ma}.md"])[1]
        assert set(re.findall(r"\*([^*]+)\*", dong)) <= tat_ca, ma


def test_bo_sua_loi():
    cau = hooks.doc_sua_loi()
    sai = [c for c in cau if not c["dungSan"]]
    for ten in ("ngu-phap/luyen-tap.md", "ngu-phap/index.md"):
        assert f"{len(cau)} câu" in NOI_DUNG[ten]
    assert f"{len(cau) - len(sai)} câu vốn đã đúng" in NOI_DUNG["ngu-phap/luyen-tap.md"]
    assert set(Counter(c["mau"] for c in sai).values()) == {3} and len(sai) == 75
    assert len({c["id"] for c in cau}) == len(cau)
    lich = re.findall(r"^\| (\d) \| \[(\d+)\.", NOI_DUNG["ngu-phap/index.md"], re.M)
    assert {int(m): int(n) for n, m in lich} == {c["mau"]: c["ngay"] for c in cau}
    for c in cau:
        assert all(s[0].isupper() and s.endswith(".") for s in (c["goc"], *c["sua"])), c["id"]
        assert c["dungSan"] or c["goc"] not in c["sua"]


def test_o_viet_co_ma_rieng():
    ma = re.findall(r'class="o-viet" data-id="([\w-]+)"', "\n".join(NOI_DUNG.values()))
    assert len(ma) == len(set(ma)) >= 30
    assert sum(t.count('class="o-viet"') for t in NOI_DUNG.values()) == len(ma)


def test_so_lieu_task_1_khop_bai_mau():
    dien = ve_bieu_do.DU_LIEU["dien"]["day"]
    bang = NOI_DUNG["ngay/5.md"]
    for ten, so in dien.items():
        assert f"| {ten} | {' | '.join(map(str, so))} |" in bang
    than, khi, gio = dien.values()
    assert than[0] > 2 * khi[0] and all(
        a - b >= 10 for a, b in zip(than[1:], than[2:], strict=False)
    )
    assert gio[4] == 4 * gio[2] and than[2] > khi[2] and khi[3] > than[3]
    assert gio[3] < min(khi[3], than[3]) and gio[4] > max(khi[4], than[4])
    tre, lon = ve_bieu_do.DU_LIEU["giai-tri"]["day"].values()
    assert (sum(tre), sum(lon)) == (36, 38) and tre[1] > 3 * lon[1] and max(tre + lon) == lon[0]


def test_bang_phan_tram_cong_du_100():
    dong = re.findall(
        r"^\| (?:Borrow|Study|Use|Attend|Other)[^|]*\| (\d+) \| (\d+) \|$",
        NOI_DUNG["ngay/6.md"],
        re.M,
    )
    assert len(dong) == 5
    assert [sum(int(d[i]) for d in dong) for i in (0, 1)] == [100, 100]


def test_bieu_do_moi_nhat():
    for ten, d in ve_bieu_do.DU_LIEU.items():
        assert (DOCS / f"assets/task1-{ten}.svg").read_text(encoding="utf-8") == ve_bieu_do.ve(d)


@pytest.mark.parametrize("ten", NOI_DUNG)
def test_trinh_bay(ten):
    text = NOI_DUNG[ten]
    assert "\u2014" not in text
    # Lời của repo không xưng "tôi"; câu dẫn, đoạn trích, khối lệnh và chữ nghiêng thì được.
    loi_repo = re.sub(r"```.*?```|^ *>.*?$|\*[^*\n]+\*", "", text, flags=re.S | re.M)
    assert not re.search(r"\b[Tt]ôi\b", loi_repo)
    # Danh sách, bảng phải có dòng trống phía trước thì MkDocs mới dựng đúng.
    assert not re.search(r"^(?![|\-\s>#]|\d+\.)[^\n]+\n\|", text, re.M)
    assert not re.search(r"^(?![|\-\s>#]|\d+\.)[^\n]+\n(?:- |\d+\. )", text, re.M)
    # Các hàng của một bảng phải thụt như nhau, lệch một hàng là vỡ bảng.
    assert not re.search(r"^( *)\|[^\n]*\n(?!\1\|) *\|", text, re.M)
