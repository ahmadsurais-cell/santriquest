# SantriQuest2D v8.1 -> v8.2
# - musuh muncul lebih jarang dan wajar (hanya di rumput tinggi di halaman pondok, peluang naik pelan)
# - nomor & nama tempat sesuai denah (23 tempat): label di peta, peta kecil, daftar, lokasi di HUD
# - jam WIB, jadwal sholat Cigedang realtime, adzan, pahala berjamaah, siang/senja/malam nyata
# Pakai: python3 tools/v82/patch82.py index.html
import os, sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if 'var Waktu = (function' in h:
    print('sudah ditambal'); sys.exit()
here = os.path.dirname(os.path.abspath(__file__))

def ganti(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:80], h.count(a))
    h = h.replace(a, b)

# ---------- 1. pertemuan musuh lebih wajar ----------
ganti("""  const t = tileAt(G.x, G.y); let p = 0;
  if (t === ',') { if (Pl.sinceBattle >= 3) p = M.wild ? .22 : .17; }
  else if (t !== '=' && t !== 'o' && t !== '6' && Pl.sinceBattle >= 8) p = M.wild ? .05 : .03;
  if (p && Math.random() < p) {""", """  // v8.2: musuh hanya di rumput tinggi (di kebun juga di tanah liar), dihitung dari langkah di rumput saja.
  // Minimal 10 langkah di rumput setelah pertarungan/pindah tempat, lalu peluangnya naik pelan (maks. 14%).
  const t = tileAt(G.x, G.y), tall = t === ',';
  const wildGround = M.wild && !tall && t !== '=' && t !== 'o' && t !== '6' && t !== 'κ' && t !== 'λ';
  if (!tall && !wildGround) return;
  const n = Pl.grass = (Pl.grass || 0) + 1, min = tall ? 10 : 22;
  if (n < min || performance.now() < (Pl.calmT || 0)) return;
  let p = tall ? Math.min(.14, .03 + (n - min) * .007) : Math.min(.05, .012 + (n - min) * .002);
  if (M.wild) p *= 1.2;
  if (Math.random() < p) {
    Pl.grass = 0;""")
# langkah rumput dan jeda tenang dihitung ulang setelah pertarungan dan pindah tempat
ganti("Bt.bossLine = false; Pl.sinceBattle = 0;", "Bt.bossLine = false; Pl.sinceBattle = 0; Pl.grass = 0;")
ganti("updHUD(); Pl.sinceBattle = 0; if (window.Net) Net.moved(true);", "updHUD(); Pl.sinceBattle = 0; Pl.grass = 0; Pl.calmT = performance.now() + 2500; if (window.Net) Net.moved(true);")

# ---------- 2. nama & nomor tempat ----------
ganti("  if (rH >= 12 || th >= 3) {\n", "  b._lab = !!(rH >= 12 || th >= 3);\n  if (rH >= 12 || th >= 3) {\n")
ganti("""  drawBlds(M, cx, cy, w, h);
  if (M.flag && G""", """  drawBlds(M, cx, cy, w, h);
  if (window.Waktu) Waktu.ground(M, cx, cy, w, h);
  if (M.flag && G""")
ganti("""  const goal = questGoal(), r = goal && routeTo(goal);
  if (G && G.map === 'halaman' && r)""", """  if (window.Waktu) Waktu.mini(c, k);
  const goal = questGoal(), r = goal && routeTo(goal);
  if (G && G.map === 'halaman' && r)""")
# nama ruang dalam = nama gedung di denah
ganti("""  Object.assign(MAPS.guru, { name: 'Kantor Guru SMP-SMA' });
})();""", """  Object.assign(MAPS.guru, { name: 'Kantor Guru SMP-SMA' });
  Object.assign(MAPS.kelas, { name: 'Ruang Kelas Diniyah 2' });
  Object.assign(MAPS.halaman, { name: 'Halaman Pondok NURUL HAYAH 4' });
})();""")
# daftar pindah tempat diberi nomor denah
ganti("""const lbl = `${goal && goal.map === id ? '📍 ' : ''}${seen ? M.name : '???'}""",
      """const no = window.Waktu && Waktu.noRuang(id), lbl = `${goal && goal.map === id ? '📍 ' : ''}${seen ? (no ? 'No. ' + no + ' · ' : '') + M.name : '???'}""")
ganti("""<p class="note">Titik merah = kamu, kuning = tujuan, putih = teman, emas = guru.</p>'); drawMiniMap($('miniMap'));""",
      """<p class="note">Titik merah = kamu, kuning = tujuan, putih = teman, emas = guru. Angka = nomor tempat di denah.</p>'); drawMiniMap($('miniMap'));
    if (window.Waktu) { add(Waktu.tabelSholat()); add(Waktu.tabelTempat()); }""")

# ---------- 3. waktu nyata ----------
ganti("""  <div id="netTick" class="panel"></div>""", """  <div id="jam" class="panel" style="display:none"></div>
  <div id="netTick" class="panel"></div>""")
ganti("#obj small{display:block;color:#bfe3c9;font-size:11px}",
      "#obj small{display:block;color:#bfe3c9;font-size:11px}\n#jam{margin-top:6px;padding:4px 9px;font-size:12px;max-width:min(62vw,380px);color:#fff;line-height:1.3}\n#jam small{display:block;color:#bfe3c9;font-size:11px}")
ganti("#obj{max-width:min(46vw,380px)}", "#obj{max-width:min(46vw,380px)}\n#jam{max-width:min(46vw,380px)}")
ganti("  if (isNight()) drawNight(cx, cy);\n", "  if (isNight()) drawNight(cx, cy); else if (window.Waktu) Waktu.draw(cx, cy);\n")
ganti("if (isNight()) return 'night'; return MAPS[G.map].outdoor", "if (isNight() || (window.Waktu && MAPS[G.map].outdoor && Waktu.malam())) return 'night'; return MAPS[G.map].outdoor")
ganti("Bt.night = isNight();", "Bt.night = isNight() || !!(window.Waktu && !Bt.indoor && Waktu.malam());")
ganti("""    l.appendChild(mbtn('Efek suara: ' + (Snd.sfxOn""", """    if (window.Waktu) l.appendChild(mbtn('🕐 Waktu nyata: ' + (Waktu.nyala ? 'Nyala' : 'Mati') + '<br><span class="note">Pagi, senja, dan malam di pondok mengikuti jam WIB. Jadwal sholat tetap tampil.</span>', () => { Waktu.setNyala(!Waktu.nyala); renderMenu(); }));
    l.appendChild(mbtn('Efek suara: ' + (Snd.sfxOn""")

# modul waktu, sebelum game dimulai
js = open(os.path.join(here, 'v82_waktu.js'), encoding='utf-8').read()
ganti("showTitle(); syncSoundUI();\nrequestAnimationFrame(loop);", js + "showTitle(); syncSoundUI();\nrequestAnimationFrame(loop);")

# ---------- 4. versi ----------
ganti("SMP-SMA NURUL HAYAH 4 · v8.1</div>", "SMP-SMA NURUL HAYAH 4 · v8.2</div>")
ganti("unduh/SantriQuest2D_v8.1.apk", "unduh/SantriQuest2D_v8.2.apk")
open(p, 'w', encoding='utf-8').write(h)
print('ok')
