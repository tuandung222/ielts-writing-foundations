/* Luyện nhớ cụm từ: điền vào câu ví dụ, cụm sai quay lại sớm. Tiến độ chỉ nằm trong trình duyệt. */
(() => {
  "use strict";
  const KHOA = "ielts-tu-vung";
  const THUOC = 2; /* Đúng hai lần liên tiếp thì coi là thuộc. */
  const LUOT = 12;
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
  const doc = () => { try { return JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { return {}; } };
  const tien = doc();
  const luu = () => { try { localStorage.setItem(KHOA, JSON.stringify(tien)); } catch { /* Vẫn luyện được, chỉ không nhớ tiến độ. */ } };
  const muc = (t) => (tien[t.id] ? tien[t.id].muc : 0);
  const tungSai = (t) => Boolean(tien[t.id] && tien[t.id].sai);
  const chuan = (s) => s.trim().toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/\s+/g, " ").replace(/[.,]$/, "");
  const xao = (a) => {
    a = a.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  };

  function dung(hop) {
    const tatCa = JSON.parse(hop.dataset.tu);
    hop.removeAttribute("data-tu");
    const LOC = {
      "Cụm cốt lõi (★)": (t) => t.loi,
      "Tất cả": () => true,
      "Cụm từng sai": tungSai,
    };
    const chon = el("select", "lt-chon");
    chon.setAttribute("aria-label", "Nhóm cụm từ cần luyện");
    Object.keys(LOC).forEach((k) => chon.append(new Option(k, k)));
    const dau = el("div", "ov-dau"), than = el("div", "lt-than"), so = el("span", "ov-dem");
    dau.append(el("span", "ov-ten", "Luyện nhớ"), chon);
    hop.replaceChildren(dau, than, so);
    const nhom = () => tatCa.filter(LOC[chon.value]);
    const demLai = () => {
      const n = nhom();
      so.textContent = `Đã thuộc ${n.filter((t) => muc(t) >= THUOC).length} / ${n.length} cụm trong nhóm này`;
    };

    function batDau() {
      demLai();
      const n = nhom();
      if (!n.length) {
        than.replaceChildren(el("p", "", "Chưa có cụm nào từng sai. Hãy luyện nhóm cốt lõi trước."));
        return;
      }
      const chua = xao(n.filter((t) => muc(t) < THUOC));
      than.replaceChildren(
        el("p", "", chua.length
          ? `Mỗi lượt ${Math.min(LUOT, chua.length)} cụm. Đọc nghĩa, điền cụm tiếng Anh còn thiếu vào câu.`
          : "Nhóm này đã thuộc hết. Có thể ôn lại một lượt."),
        nut("Bắt đầu một lượt", () => hoi((chua.length ? chua : xao(n)).slice(0, LUOT), 0), true),
      );
    }

    function hoi(hang, dung_) {
      demLai();
      if (!hang.length) {
        than.replaceChildren(el("p", "", `Xong lượt này, đúng ngay lần đầu ${dung_} cụm.`), nut("Lượt nữa", batDau, true));
        return;
      }
      const [t, ...con] = hang;
      const [truoc, dapAn, sau] = t.vd;
      const nghia = el("p", "lt-nghia", t.vi);
      const cau = el("p", "lt-cau"), o = el("input", "lt-o"), bao = el("p", "lt-bao");
      bao.setAttribute("role", "status");
      Object.assign(o, { type: "text", autocomplete: "off", spellcheck: false });
      o.setAttribute("autocapitalize", "off");
      o.setAttribute("aria-label", "Cụm tiếng Anh còn thiếu");
      o.style.width = `${Math.max(8, dapAn.length + 2)}ch`;
      cau.append(truoc, o, sau);
      const hang2 = el("div", "ov-dau");
      const goiY = nut("Gợi ý chữ đầu", () => {
        o.placeholder = dapAn.split(" ").map((w) => w[0] + "\u2026").join(" ");
        o.focus();
      });
      const cham = () => {
        const v = chuan(o.value);
        const dung = v === chuan(dapAn);
        /* Nhớ đúng cụm nhưng chưa chia động từ: nhắc rồi cho sửa, không tính sai. */
        if (!dung && v === chuan(t.en)) { bao.textContent = "Đúng cụm rồi. Hãy chia lại cho khớp với câu."; return; }
        /* Từ đồng nghĩa hợp câu: khen, rồi mời gõ đúng cụm đang học. */
        if (!dung && t.khac.some((k) => chuan(k) === v)) { bao.textContent = `Dùng được. Cụm đang học ở đây là một cách nói khác, bắt đầu bằng "${dapAn[0]}". Hãy thử lại.`; o.select(); return; }
        const cu = tien[t.id] || { muc: 0, sai: 0 };
        const lanDau = !t.lap;
        tien[t.id] = dung
          ? { muc: lanDau ? Math.min(THUOC, cu.muc + 1) : cu.muc, sai: cu.sai }
          : { muc: 0, sai: cu.sai + 1 };
        luu();
        o.value = dapAn;
        o.readOnly = true;
        cau.classList.add(dung ? "lt-dung" : "lt-sai");
        bao.textContent = dung ? "Đúng." : `Đáp án: ${dapAn}. Cụm này sẽ quay lại sau vài câu.`;
        if (!dung) con.splice(3, 0, { ...t, lap: true });
        const tiep = nut("Câu tiếp", () => hoi(con, dung_ + (dung && lanDau ? 1 : 0)), true);
        hang2.replaceChildren(tiep);
        if (!dung && v) {
          const bo = nut("Từ của mình cũng hợp", () => {
            tien[t.id] = cu; luu(); demLai();
            const i = con.findIndex((x) => x.id === t.id && x.lap);
            if (i >= 0) con.splice(i, 1);
            bao.textContent = `Không tính sai. Cụm đang học là: ${dapAn}.`;
            bo.remove(); tiep.focus();
          });
          hang2.append(bo);
        }
        tiep.focus();
        demLai();
      };
      hang2.append(nut("Kiểm tra", cham, true), goiY);
      o.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); cham(); } });
      than.replaceChildren(nghia, cau, bao, hang2);
      o.focus({ preventScroll: true });
    }

    chon.addEventListener("change", batDau);
    batDau();

    document.querySelectorAll(".xuat-anki").forEach((cho) => {
      cho.replaceChildren(nut("Tải bộ từ cho Anki", () => {
        const dong = tatCa.map((t) => [`${t.vi}<br>${t.vd[0]}_____${t.vd[2]}`, `<b>${t.en}</b><br>${t.vd.join("")}`].join("\t"));
        const a = el("a");
        a.href = URL.createObjectURL(new Blob(["#separator:tab\n#html:true\n" + dong.join("\n")], { type: "text/plain" }));
        a.download = "ielts-writing-anki.txt";
        a.click();
        setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      }));
    });
  }

  const chay = () => document.querySelectorAll(".luyen-tu").forEach(dung);
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", chay); else chay();
})();
