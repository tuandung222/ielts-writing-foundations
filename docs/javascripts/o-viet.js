/* Ô viết: đồng hồ, đếm từ, tự lưu trong trình duyệt. Không gửi dữ liệu đi đâu. */
(() => {
  "use strict";
  const TIEN_TO = "ielts-writing:";
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  };
  const nut = (text, fn) => {
    const b = el("button", "md-button ov-nut", text);
    b.type = "button";
    b.addEventListener("click", fn);
    return b;
  };
  const demTu = (s) => (s.match(/\S*[\p{L}\p{N}]\S*/gu) || []).length;
  const gio = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;

  /* Trình duyệt chặn lưu trữ thì ô viết vẫn dùng được, chỉ mất phần tự lưu. */
  const doc = (k) => { try { return localStorage.getItem(TIEN_TO + k) || ""; } catch { return ""; } };
  const luu = (k, v) => {
    try {
      if (v) localStorage.setItem(TIEN_TO + k, v); else localStorage.removeItem(TIEN_TO + k);
      return true;
    } catch { return false; }
  };

  function dongHo(phut, hop) {
    const mat = el("span", "ov-gio", gio(phut * 60));
    let con = phut * 60, id = null, moc = 0;
    const dung = () => { clearInterval(id); id = null; };
    const b = nut("Bắt đầu", () => {
      if (id) { dung(); b.textContent = "Tiếp tục"; return; }
      b.textContent = "Tạm dừng";
      /* Tính theo giờ hệ thống vì tab chạy nền bị trình duyệt làm chậm. */
      moc = Date.now() + con * 1000;
      id = setInterval(() => {
        con = Math.max(0, Math.round((moc - Date.now()) / 1000));
        mat.textContent = gio(con);
        if (con === 0) { dung(); b.disabled = true; b.textContent = "Hết giờ"; hop.classList.add("ov-het"); }
      }, 250);
    });
    return [mat, b];
  }

  function dung(hop) {
    const { id, phut, tu, nhan, dong } = hop.dataset;
    const o = el("textarea", "ov-o");
    o.rows = Number(dong || 8);
    o.spellcheck = false;
    o.setAttribute("aria-label", nhan);
    o.value = doc(id);

    const dem = el("span", "ov-dem");
    const capNhat = () => {
      const n = demTu(o.value);
      dem.textContent = tu ? `${n} / ${tu} từ` : `${n} từ`;
      dem.classList.toggle("ov-du", Boolean(tu) && n >= Number(tu));
      dem.classList.toggle("ov-thieu", Boolean(tu) && n > 0 && n < Number(tu));
    };
    o.addEventListener("input", () => {
      capNhat();
      if (!luu(id, o.value)) dem.textContent += " (trình duyệt không cho lưu, hãy sao chép bài ra ngoài)";
    });
    capNhat();

    const chep = nut("Sao chép", async () => {
      try { await navigator.clipboard.writeText(o.value); chep.textContent = "Đã chép"; }
      catch { o.select(); chep.textContent = "Nhấn Ctrl hoặc Cmd + C"; }
      setTimeout(() => { chep.textContent = "Sao chép"; }, 2000);
    });

    const dau = el("div", "ov-dau");
    dau.append(el("span", "ov-ten", nhan), ...(phut ? dongHo(Number(phut), hop) : []));
    const cuoi = el("div", "ov-cuoi");
    cuoi.append(dem, chep);
    hop.replaceChildren(dau, o, cuoi);
  }

  function xuat(hop) {
    const bao = el("span", "ov-dem");
    hop.append(nut("Tải mọi bài đã viết", () => {
      const bai = [];
      try {
        for (let i = 0; i < localStorage.length; i++) {
          const k = localStorage.key(i);
          if (k.startsWith(TIEN_TO)) bai.push([k.slice(TIEN_TO.length), localStorage.getItem(k)]);
        }
      } catch { /* Không đọc được thì coi như chưa có bài. */ }
      if (!bai.length) { bao.textContent = " Chưa có bài nào được lưu trong trình duyệt này."; return; }
      bai.sort(([a], [b]) => a.localeCompare(b));
      const a = el("a");
      a.href = URL.createObjectURL(new Blob([bai.map(([k, v]) => `## ${k}\n\n${v}\n`).join("\n")], { type: "text/markdown" }));
      a.download = "bai-viet-ielts.md";
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      bao.textContent = ` Đã xuất ${bai.length} bài.`;
    }), bao);
  }

  const chay = () => {
    document.querySelectorAll(".o-viet").forEach(dung);
    document.querySelectorAll(".xuat-bai").forEach(xuat);
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", chay); else chay();
})();
