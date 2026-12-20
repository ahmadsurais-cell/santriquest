/* ================= v8.2: WAKTU NYATA, JADWAL SHOLAT, NOMOR TEMPAT SESUAI DENAH =================
   Jam WIB dari jam perangkat. Jadwal sholat dihitung untuk Cigedang, Luragung, Kuningan
   (metode Kemenag RI: Subuh 20°, Isya 18°, Ashar madzhab Syafi'i, ihtiyath 2 menit).
   Siang, senja, dan malam di peta luar mengikuti waktu nyata (bisa dimatikan di Menu > Atur). */
var Waktu = (function () {
  const LAT = -7.0050, LNG = 108.6260, TZ = 7, IHTI = 2 / 60;
  const OPT = 'petualanganSantri_waktuNyata';
  let nyala = true; try { nyala = localStorage.getItem(OPT) !== '0'; } catch (e) { }
  const FARDU = [['subuh', 'Subuh'], ['dzuhur', 'Dzuhur'], ['ashar', 'Ashar'], ['maghrib', 'Maghrib'], ['isya', 'Isya']];
  const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
  const fix = (a, b) => { a = a - b * Math.floor(a / b); return a < 0 ? a + b : a; };

  /* ---------- jam WIB ---------- */
  function wib(ms) { const d = new Date((ms === undefined ? Date.now() : ms) + TZ * 3600e3); return { y: d.getUTCFullYear(), mo: d.getUTCMonth() + 1, d: d.getUTCDate(), h: d.getUTCHours(), mi: d.getUTCMinutes(), s: d.getUTCSeconds(), wd: d.getUTCDay() }; }
  const jamDes = t => t.h + t.mi / 60 + t.s / 3600;
  const pad = n => (n < 10 ? '0' : '') + n;
  const hhmm = x => { let m = Math.round(x * 60) % 1440; return pad(Math.floor(m / 60)) + ':' + pad(m % 60); };
  const kunciHari = t => t.y + '-' + pad(t.mo) + '-' + pad(t.d);

  /* ---------- jadwal sholat (rumus astronomi standar) ---------- */
  const cache = {};
  function jadwal(t) {
    t = t || wib(); const k = kunciHari(t); if (cache[k]) return cache[k];
    const jd = Date.UTC(t.y, t.mo - 1, t.d) / 86400000 + 2440587.5 - LNG / 360, D = jd - 2451545;
    const g = rad(fix(357.529 + .98560028 * D, 360)), q = fix(280.459 + .98564736 * D, 360);
    const L = rad(fix(q + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g), 360)), e = rad(23.439 - .00000036 * D);
    const RA = fix(deg(Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L))) / 15, 24), dec = Math.asin(Math.sin(e) * Math.sin(L));
    const eqt = q / 15 - RA, lat = rad(LAT);
    const dz = fix(12 + TZ - LNG / 15 - eqt, 24);
    const T = a => deg(Math.acos((-Math.sin(rad(a)) - Math.sin(dec) * Math.sin(lat)) / (Math.cos(dec) * Math.cos(lat)))) / 15;
    const asrA = -deg(Math.atan(1 / (1 + Math.tan(Math.abs(lat - dec)))));
    const j = { subuh: dz - T(20), terbit: dz - T(.833), dzuhur: dz, ashar: dz + T(asrA), maghrib: dz + T(.833), isya: dz + T(18) };
    for (const n in j) j[n] += n === 'terbit' ? -IHTI : IHTI;
    j.imsak = j.subuh - 10 / 60;
    return (cache[k] = j);
  }
  function berikut(t) {
    t = t || wib(); const j = jadwal(t), now = jamDes(t);
    for (const [id, nm] of FARDU) if (j[id] > now) return { id, nm, t: j[id], lagi: j[id] - now };
    return { id: 'subuh', nm: 'Subuh', t: j.subuh, lagi: 24 - now + j.subuh };
  }
  function sedang(t) {   // sholat fardhu yang waktunya baru masuk (45 menit pertama)
    t = t || wib(); const j = jadwal(t), now = jamDes(t);
    for (const [id, nm] of FARDU) if (now >= j[id] && now < j[id] + .75) return { id, nm, t: j[id] };
    return null;
  }
  const lagiTxt = x => { const m = Math.max(1, Math.round(x * 60)); return m >= 60 ? Math.floor(m / 60) + ' j ' + (m % 60) + ' m' : m + ' menit'; };

  /* ---------- terang-gelap mengikuti waktu nyata ---------- */
  function suasana(t) {     // { a: kegelapan 0..1, warna }
    t = t || wib(); const j = jadwal(t), x = jamDes(t), lerp = (a, b, f) => a + (b - a) * Math.max(0, Math.min(1, f));
    const MALAM = .5;
    if (x < j.subuh - .2 || x > j.isya + .1) return { a: MALAM, c: '8,12,40' };
    if (x < j.terbit + .25) return { a: lerp(MALAM, 0, (x - (j.subuh - .2)) / (j.terbit + .25 - (j.subuh - .2))), c: x < j.terbit ? '40,30,90' : '255,150,60' };
    if (x > j.maghrib - .5) {
      if (x < j.maghrib) return { a: lerp(0, .22, (x - (j.maghrib - .5)) / .5), c: '255,120,40' };
      return { a: lerp(.22, MALAM, (x - j.maghrib) / (j.isya + .1 - j.maghrib)), c: x < j.maghrib + .3 ? '120,40,80' : '8,12,40' };
    }
    return { a: 0 };
  }
  const malam = () => nyala && suasana().a >= .4;
  function draw(cx, cy) {
    if (!nyala || !G || !MAPS[G.map].outdoor) return;
    const s = suasana(); if (!s.a) return;
    const d = dark.getContext('2d'), w = dark.width, h = dark.height;
    d.globalCompositeOperation = 'source-over'; d.clearRect(0, 0, w, h); d.fillStyle = `rgba(${s.c},${s.a})`; d.fillRect(0, 0, w, h);
    if (s.a > .25) {
      d.globalCompositeOperation = 'destination-out';
      const hole = (x, y, r) => { const g = d.createRadialGradient(x, y, 2, x, y, r); g.addColorStop(0, 'rgba(0,0,0,.9)'); g.addColorStop(1, 'rgba(0,0,0,0)'); d.fillStyle = g; d.beginPath(); d.arc(x, y, r, 0, 7); d.fill(); };
      hole(Pl.px + 8 - cx, Pl.py + 8 - cy, 58);
      (MAPS[G.map].warps || []).forEach(wp => { const x = wp.x * TS + 8 - cx, y = wp.y * TS - cy; if (x > -40 && y > -40 && x < w + 40 && y < h + 40) hole(x, y, 26); });
      d.globalCompositeOperation = 'source-over';
    }
    ctx.imageSmoothingEnabled = true; ctx.drawImage(dark, 0, 0); ctx.imageSmoothingEnabled = false;
  }

  /* ---------- tempat bernomor sesuai denah (yang tidak berupa gedung) ---------- */
  const tile = (X, Z, w, d) => { const x = (X + 96) / 2 - .5, y = (Z + 86) / 2 - .75, hw = w / 4, hd = d / 4; return { x, y, x0: x - hw, x1: x + hw, y0: y - hd, y1: y + hd }; };
  const ZONA = [
    Object.assign({ no: 1, n: 'Gerbang Utama' }, tile(0, 74, 9, 1.5)),
    Object.assign({ no: 3, n: 'Papan Nama NURUL HAYAH 4' }, tile(15, 71, 3.2, .4)),
    Object.assign({ no: 7, n: 'Lapangan Depan', area: 1 }, tile(-2, 30, 46, 32)),
    Object.assign({ no: 10, n: 'Halaman Asrama Putri', area: 1 }, tile(-56, -4, 30, 17)),
    Object.assign({ no: 16, n: 'Lapangan Sekolah SMP-SMA', area: 1 }, tile(-14, -32, 30, 22)),
    Object.assign({ no: 17, n: 'Lapangan Upacara', area: 1 }, tile(16, -32, 26, 22))
  ];
  ZONA[0].y -= 1.6; ZONA[1].y += 1.3; ZONA[1].x += .6;   // label di atas gerbang dan di bawah papan nama
  function badge(c, x, y, no, r) {
    c.fillStyle = '#0E7A4F'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = r * .22; c.stroke();
    c.fillStyle = '#fff'; c.font = `800 ${r * 1.1}px system-ui,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(no, x, y + r * .08);
  }
  function label(c, x, y, txt, fs) {
    c.font = `800 ${fs}px system-ui,sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round';
    c.strokeStyle = 'rgba(20,30,20,.8)'; c.lineWidth = fs * .3; c.strokeText(txt, x, y); c.fillStyle = '#fff'; c.fillText(txt, x, y);
  }
  function ground(M, cx, cy, w, h) {   // dipanggil setelah gedung digambar
    if (M.id !== 'halaman') return;
    ctx.imageSmoothingEnabled = true;
    ZONA.forEach(z => {
      const x = (z.x + .5) * TS - cx, y = (z.y + .5) * TS - cy; if (x < -80 || y < -30 || x > w + 80 || y > h + 30) return;
      ctx.globalAlpha = z.area ? .85 : 1; badge(ctx, x, y - 8, z.no, 4.2); label(ctx, x, y + 1, z.n, z.area ? 6 : 5); ctx.globalAlpha = 1;
    });
    (M.bld || []).forEach(b => {     // gedung kecil yang namanya tidak muat di atap
      if (!b.no || b._lab) return;
      const x = (b.x0 + b.x1 + 1) / 2 * TS - cx, y = b.y0 * TS - cy; if (x < -60 || y < -30 || x > w + 60 || y > h + 40) return;
      badge(ctx, x, y - 13, b.no, 3.8); label(ctx, x, y - 5, b.n, 4.6);
    });
    ctx.imageSmoothingEnabled = false;
  }
  function mini(c, k) {
    ZONA.forEach(z => {
      if (z.area) { c.strokeStyle = 'rgba(255,255,255,.55)'; c.setLineDash([3, 2]); c.lineWidth = 1; c.strokeRect(z.x0 * k, z.y0 * k, (z.x1 - z.x0 + 1) * k, (z.y1 - z.y0 + 1) * k); c.setLineDash([]); }
      const x = (z.x + .5) * k, y = (z.y + .5) * k; c.fillStyle = '#fff'; c.beginPath(); c.arc(x, y, 6, 0, 7); c.fill(); c.strokeStyle = '#0E7A4F'; c.lineWidth = 1.5; c.stroke();
      c.fillStyle = '#0E7A4F'; c.font = 'bold 8px system-ui'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(z.no, x, y + .5);
    });
  }
  /* daftar lengkap 23 tempat, urut nomor denah */
  function daftar() {
    const L = []; (MAPS.halaman.bld || []).forEach(b => { if (b.no) L.push({ no: b.no, n: b.n }); }); ZONA.forEach(z => L.push({ no: z.no, n: z.n }));
    return L.sort((a, b) => a.no - b.no);
  }
  /* nomor denah untuk ruang dalam (dari pintu gedung) */
  function noRuang(id) { const b = (MAPS.halaman.bld || []).find(b => (b.doors || []).some(d => d[0] === id)); return b ? b.no : 0; }
  function lokasi() {
    if (!G) return '';
    if (G.map !== 'halaman') { const no = noRuang(G.map); return (no ? 'No. ' + no + ' · ' : '') + MAPS[G.map].name; }
    const px = Pl.px / TS + .5, py = Pl.py / TS + .7; let best = null, bd = 3.2;
    const dist = (x0, y0, x1, y1) => Math.hypot(Math.max(x0 - px, 0, px - x1 - 1), Math.max(y0 - py, 0, py - y1 - 1));
    MAPS.halaman.bld.forEach(b => { if (!b.no) return; const d = dist(b.x0, b.y0, b.x1, b.y1); if (d < bd) { bd = d; best = b; } });
    if (!best) ZONA.forEach(z => { const d = dist(z.x0, z.y0, z.x1, z.y1) + (z.area ? .5 : 0); if (d < bd) { bd = d; best = z; } });
    return best ? 'No. ' + best.no + ' · ' + (bd > .6 ? 'dekat ' : '') + best.n : 'Halaman Pondok NURUL HAYAH 4';
  }

  /* ---------- HUD jam + lokasi ---------- */
  let lastTxt = '', lastAdzan = '';
  function hud() {
    const el = document.getElementById('jam'); if (!el) return;
    if (!G) { el.style.display = 'none'; return; }
    const t = wib(), b = berikut(t), s = sedang(t);
    const txt = `🕐 ${pad(t.h)}:${pad(t.mi)} WIB · ${s ? '🕌 Waktu ' + s.nm : b.nm + ' ' + hhmm(b.t) + ' (' + lagiTxt(b.lagi) + ' lagi)'}<small>📍 ${esc(lokasi())}</small>`;
    if (txt !== lastTxt) { el.innerHTML = txt; lastTxt = txt; } el.style.display = '';
  }
  function adzanSuara() { try { Snd.seq([67, 0, 72, 0, 71, 72, 74, 0, 72], .22, 'triangle', .07, .3); } catch (e) { } }
  function cek() {
    if (!G) return;
    const t = wib(), s = sedang(t), k = s ? kunciHari(t) + s.id : '';
    if (s && k !== lastAdzan && jamDes(t) - s.t < 5 / 60 && mode === 'world') {
      lastAdzan = k; adzanSuara();
      banner(`🕌 Waktu Sholat ${s.nm}`, `${hhmm(s.t)} WIB · Ayo ke Masjid NURUL HAYAH 4 (No. 6)`);
    }
    if (s && !lastAdzan) lastAdzan = k;     // baru membuka game di tengah waktu sholat: tanpa adzan ulang
    // sholat berjamaah tepat waktu di masjid
    if (s && G.map === 'masjid' && mode === 'world' && !G.staff) {
      const f = G.flags.sholat = G.flags.sholat && G.flags.sholat.d === kunciHari(t) ? G.flags.sholat : { d: kunciHari(t), s: [] };
      if (f.s.indexOf(s.id) < 0) {
        f.s.push(s.id); const p = 10, ex = 8 + G.lvl * 2; G.poin += p; G.exp += ex; G.flags.jamaah = (G.flags.jamaah || 0) + 1; updHUD(); save(true);
        Snd.sfx('levelup');
        say([{ n: 'Masjid NURUL HAYAH 4', t: `Alhamdulillah, ${G.name} sholat ${s.nm} berjamaah tepat waktu di Masjid NURUL HAYAH 4.` },
             { t: `Pahala berjamaah 27 derajat! Kamu mendapat ${p} poin ⭐ dan ${ex} EXP. Sudah ${G.flags.jamaah} kali sholat berjamaah tepat waktu.` }].concat(levelUpOutside()));
      }
    }
  }
  setInterval(() => { try { hud(); cek(); } catch (e) { console.error(e); } }, 1000);

  /* ---------- isi menu ---------- */
  function tabelSholat() {
    const t = wib(), j = jadwal(t), s = sedang(t), b = berikut(t), HR = ['Ahad', 'Senin', 'Selasa', 'Rabu', 'Kamis', "Jum'at", 'Sabtu'], BL = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
    const rows = [['imsak', 'Imsak'], ['subuh', 'Subuh'], ['terbit', 'Terbit'], ['dzuhur', t.wd === 5 ? "Jum'at" : 'Dzuhur'], ['ashar', 'Ashar'], ['maghrib', 'Maghrib'], ['isya', 'Isya']];
    const done = G && G.flags.sholat && G.flags.sholat.d === kunciHari(t) ? G.flags.sholat.s : [];
    return `<h3>🕌 Jadwal Sholat Hari Ini</h3><p class="note">${HR[t.wd]}, ${t.d} ${BL[t.mo - 1]} ${t.y} · Cigedang, Luragung, Kuningan (WIB). Datang ke Masjid (No. 6) saat waktu sholat masuk untuk pahala berjamaah: +10 poin dan EXP.</p><div class="kv">` +
      rows.map(([id, nm]) => `<span>${(s && s.id === id) || (!s && b.id === id) ? '▶ ' : ''}${nm}${done.indexOf(id) >= 0 ? ' ✅' : ''}</span><span>${hhmm(j[id])}</span>`).join('') + '</div>';
  }
  function tabelTempat() {
    return '<h3>Nomor Tempat (sesuai denah)</h3><div class="kv">' + daftar().map(p => `<span>No. ${p.no}</span><span>${esc(p.n)}</span>`).join('') + '</div>';
  }
  function setNyala(v) { nyala = !!v; try { localStorage.setItem(OPT, nyala ? '1' : '0'); } catch (e) { } }
  return { wib, jadwal, berikut, sedang, suasana, malam, draw, ground, mini, daftar, noRuang, lokasi, hud, tabelSholat, tabelTempat, get nyala() { return nyala; }, setNyala, hhmm };
})();
