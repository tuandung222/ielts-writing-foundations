/* Luyện sửa lỗi ngữ pháp: sửa ngay trên câu, đối chiếu với cách sửa và lời giải thích. */
(() => {
  "use strict";
  const KHOA = "ielts-sua-loi";
  const LUOT = 10;
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const nut = (text, fn, chinh) => {
    const b = el("button", "md-button ov-nut" + (chinh ? " md-button--primary" : ""), text);
    b.type = "button";
    b.addEventListener("click", fn);
    return b;
  };
  let tien = {};
  try { tien = JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { /* Vẫn luyện được, chỉ không nhớ tiến độ. */ }
  const ghi = (c, dung) => {
    const cu = tien[c.id] || { sai: 0 };
    tien[c.id] = { dung, sai: cu.sai + (dung ? 0 : 1) };
    try { localStorage.setItem(KHOA, JSON.stringify(tien)); } catch { /* như trên */ }
  };
  const chuan = (s) => s.trim().toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/\s+/g, " ").replace(/\.$/, "");
  const xao = (a) => {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };
  /* Phần **đậm** và *nghiêng* trong lời giải thích, dựng bằng nút DOM. */
  const vanBan = (p, s) => s.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).forEach((m) => {
    if (m.startsWith("**")) p.append(el("strong", "", m.slice(2, -2)));
    else if (m.startsWith("*")) p.append(el("em", "", m.slice(1, -1)));
    else p.append(m);
  });

  function dung(hop) {
    const tatCa = JSON.parse(hop.dataset.cau);
    hop.removeAttribute("data-cau");
    const LOC = { "Tất cả": () => true };
    [...new Set(tatCa.map((c) => c.ngay))].sort().forEach((n) => { LOC[`Mẫu của Ngày ${n}`] = (c) => c.ngay === n; });
    LOC["Câu từng sai"] = (c) => Boolean(tien[c.id] && tien[c.id].sai);
    const chon = el("select", "lt-chon");
    chon.setAttribute("aria-label", "Nhóm câu cần luyện");
    Object.keys(LOC).forEach((k) => chon.append(new Option(k, k)));
    const ngay = new URLSearchParams(location.search).get("ngay");
    if (LOC[`Mẫu của Ngày ${ngay}`]) chon.value = `Mẫu của Ngày ${ngay}`;
    const dau = el("div", "ov-dau"), than = el("div", "lt-than"), so = el("span", "ov-dem");
    dau.append(el("span", "ov-ten", "Sửa lỗi"), chon);
    hop.replaceChildren(dau, than, so);
    const nhom = () => tatCa.filter(LOC[chon.value]);
    const demLai = () => {
      const n = nhom();
      so.textContent = `Lần gần nhất làm đúng ${n.filter((c) => tien[c.id] && tien[c.id].dung).length} / ${n.length} câu trong nhóm này`;
    };

    function batDau() {
      demLai();
      const n = nhom();
      if (!n.length) {
        than.replaceChildren(el("p", "", "Chưa có câu nào từng sai. Hãy chọn một nhóm khác."));
        return;
      }
      const chua = n.filter((c) => !(tien[c.id] && tien[c.id].dung));
      const hang = [...xao(chua), ...xao(n.filter((c) => !chua.includes(c)))].slice(0, LUOT);
      than.replaceChildren(
        el("p", "", `Mỗi lượt ${hang.length} câu. Sửa thẳng vào câu trong ô. Có vài câu vốn đã đúng.`),
        nut("Bắt đầu một lượt", () => hoi(hang, 0), true),
      );
    }

    function hoi(hang, diem) {
      demLai();
      if (!hang.length) {
        than.replaceChildren(el("p", "", `Xong lượt này, đúng ngay lần đầu ${diem} câu.`), nut("Lượt nữa", batDau, true));
        return;
      }
      const [c, ...con] = hang;
      const o = el("textarea", "ov-o sl-o");
      o.value = c.goc;
      o.rows = 2;
      o.spellcheck = false;
      o.setAttribute("aria-label", "Câu cần sửa");
      const bao = el("p", "lt-bao"), giai = el("div", "sl-giai"), hang2 = el("div", "ov-dau");
      bao.setAttribute("role", "status");

      const ket = (dung) => {
        if (!c.lap) ghi(c, dung);
        if (!dung) con.splice(3, 0, { ...c, lap: true });
        hoi(con, diem + (dung && !c.lap ? 1 : 0));
      };
      const mo = (loiBao, nutTiep) => {
        o.readOnly = true;
        bao.textContent = loiBao;
        const mau = el("p"), ly = el("p"), link = el("a", "", `Xem lại mẫu ${c.mau}`);
        mau.append(el("strong", "", c.dungSan ? "Câu gốc: " : "Cách sửa: "), c.sua[0]);
        vanBan(ly, c.giai + " ");
        link.href = c.link;
        link.target = "_blank";
        link.rel = "noopener";
        ly.append(link);
        giai.replaceChildren(mau, ly);
        hang2.replaceChildren(...nutTiep);
        nutTiep[0].focus();
      };
      const cham = () => {
        const v = chuan(o.value);
        if (v === chuan(c.goc)) { bao.textContent = "Câu chưa đổi gì. Nếu thấy câu đã đúng, bấm \u201cCâu này đã đúng\u201d."; return; }
        if (c.dungSan) mo("Câu gốc vốn không có lỗi.", [nut("Câu tiếp", () => ket(false), true)]);
        else if (c.sua.some((s) => chuan(s) === v)) mo("Đúng.", [nut("Câu tiếp", () => ket(true), true)]);
        else mo("Câu của bạn khác cách sửa ở đây. Đọc lời giải thích rồi tự chấm.", [
          nut("Mình sửa đúng lỗi này", () => ket(true), true),
          nut("Mình chưa sửa được", () => ket(false)),
        ]);
      };
      const khongLoi = () => {
        if (c.dungSan) mo("Đúng, câu này không có lỗi.", [nut("Câu tiếp", () => ket(true), true)]);
        else mo("Câu này có lỗi.", [nut("Câu tiếp", () => ket(false), true)]);
      };
      hang2.append(nut("Kiểm tra", cham, true), nut("Câu này đã đúng", khongLoi));
      o.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); if (!o.readOnly) cham(); } });
      than.replaceChildren(o, bao, giai, hang2);
      o.focus({ preventScroll: true });
    }

    chon.addEventListener("change", batDau);
    batDau();
  }

  const chay = () => document.querySelectorAll(".sua-loi").forEach(dung);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", chay); else chay();
})();
