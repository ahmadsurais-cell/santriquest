# SantriQuest2D v8.3 -> v8.4
# - Gudang (No. 23) dibuat simetris (3x3 ubin, atap seng besar, pintu di tengah) dan bisa dimasuki
# - semua gedung simetris: tiang juga di tepi kanan, jendela/pintu di tengah celah antartiang
# Pakai: python3 tools/v84/patch84.py index.html
import json, sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if "MAPS.gudang = " in h:
    print('sudah ditambal'); sys.exit()

def ganti(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:90], h.count(a))
    h = h.replace(a, b)

# ---------- peta: gudang 3x3 (x 89-91, y 3-5), pintu batu di tengah (90,5) ----------
i = h.index('const MAP8 = ') + len('const MAP8 = ')
d, _ = json.JSONDecoder().raw_decode(h[i:])
r3, r5 = d['rows'][3], d['rows'][5]
assert r3[89:92] == '...' and r5[89:92] == 'βββ', (r3[89:92], r5[89:92])
ganti('"' + r3 + '"', '"' + r3[:89] + 'βββ' + r3[92:] + '"')
ganti('"' + r5 + '"', '"' + r5[:90] + 'δ' + r5[91:] + '"')
ganti('"id":"gudang","n":"Gudang","no":23,"t":"gudang","x0":89,"y0":4,', '"id":"gudang","n":"Gudang","no":23,"t":"gudang","x0":89,"y0":3,')
ganti('"d":"Gudang seng di tepi kebun dan hutan, tanah merah di depannya.","doors":[]',
      '"d":"Gudang seng di tepi kebun dan hutan, tanah merah di depannya.","doors":[["gudang",90,5]]')

# ---------- ruang dalam gudang ----------
ganti("  MAPS.koperasi = { id: 'koperasi', name: 'Koperasi NURUL HAYAH 4', g: kp, music: 'indoor', exit: [6, 8] };\n",
      "  MAPS.koperasi = { id: 'koperasi', name: 'Koperasi NURUL HAYAH 4', g: kp, music: 'indoor', exit: [6, 8] };\n"
      "  const gd = interior(11, 8, 'I', 'F', 5, 'x');   // v8.4: Gudang (No. 23), rak dan lemari simetris\n"
      "  putG(gd, [[1, 1], [2, 1], [3, 1], [7, 1], [8, 1], [9, 1]], ':'); putG(gd, [[1, 4], [9, 4]], 'L'); putG(gd, [[1, 5], [9, 5]], 'L'); putG(gd, [[4, 3], [6, 3]], 'Q'); gd[0][5] = 'e';\n"
      "  MAPS.gudang = { id: 'gudang', name: 'Gudang', g: gd, music: 'indoor', exit: [5, 7] };\n")
ganti("'lab', 'koperasi'];", "'lab', 'koperasi', 'gudang'];")
ganti("PLACE_INFO.kelasDin = 'Ruang belajar kitab diniyah';", "PLACE_INFO.kelasDin = 'Ruang belajar kitab diniyah'; PLACE_INFO.gudang = 'Alat kebun, kursi, dan perlengkapan pondok';")

# ---------- gambar gedung simetris ----------
ganti("  const wr = th <= 2 ? 1 : b.t === 'masjid' ? 3 : (b.fl >= 2 ? 3 : 2), rH = (th - wr) * 16;",
      "  const wr = th <= 2 || b.t === 'gudang' ? 1 : b.t === 'masjid' ? 3 : (b.fl >= 2 ? 3 : 2), rH = (th - wr) * 16;\n"
      "  // v8.4: titik tengah celah antartiang tiap ubin (tiang kiri tiap ubin + tiang tepi kanan) supaya simetris\n"
      "  const pil = L.pillars !== false, gapC = tx => (tx * 16 + (pil ? 2.2 : 0) + (tx === tw - 1 && pil ? tx * 16 + 13.8 : tx * 16 + 16)) / 2;")
ganti("      if (L.pillars !== false) R(x, y, 2.2, 16, trim);\n      if (ground && doorX.includes(tx)) continue;",
      "      if (pil) { R(x, y, 2.2, 16, trim); if (tx === tw - 1) R(W - 2.2, y, 2.2, 16, trim); }\n      if (ground && doorX.includes(tx)) continue;\n      const gc = gapC(tx);")
ganti("        R(x + 3, y + 2, 12, 7, '#3a3a40'); R(x + 3, y + 9, 12, 5, '#f7f3ea'); for (let k = 4; k < 15; k += 2) R(x + k, y + 10, 1, 3, '#b8ad99'); R(x + 2, y + 14, 14, 1.2, trim);",
      "        R(gc - 6, y + 2, 12, 7, '#3a3a40'); R(gc - 6, y + 9, 12, 5, '#f7f3ea'); for (let k = -5; k < 6; k += 2) R(gc + k, y + 10, 1, 3, '#b8ad99'); R(gc - 6.5, y + 14, 13, 1.2, trim);")
ganti("        R(x + 4, y + 4, 9, 8, '#3d4a52'); R(x + 4, y + 4, 9, 1.4, trim);",
      "        R(gc - 4.5, y + 4, 9, 8, '#3d4a52'); R(gc - 4.5, y + 4, 9, 1.4, trim);")
ganti("""        R(x + 4, y + 6, 10, 10, '#3a2c26'); c.fillStyle = '#3a2c26'; c.beginPath(); c.arc(x + 9, y + 6.5, 5, Math.PI, 0); c.fill();
        c.strokeStyle = trim; c.lineWidth = 1; c.beginPath(); c.arc(x + 9, y + 6.5, 5.5, Math.PI, 0); c.stroke();""",
      """        R(gc - 5, y + 6, 10, 10, '#3a2c26'); c.fillStyle = '#3a2c26'; c.beginPath(); c.arc(gc, y + 6.5, 5, Math.PI, 0); c.fill();
        c.strokeStyle = trim; c.lineWidth = 1; c.beginPath(); c.arc(gc, y + 6.5, 5.5, Math.PI, 0); c.stroke();""")
ganti("        R(x + 4, y + 4, 9, 7, '#46565e'); R(x + 4, y + 4, 9, 1.2, '#7d97a3'); R(x + 8, y + 4, 1, 7, sh(wall, .7));",
      "        R(gc - 4.5, y + 4, 9, 7, '#46565e'); R(gc - 4.5, y + 4, 9, 1.2, '#7d97a3'); R(gc - .5, y + 4, 1, 7, sh(wall, .7));")
ganti("""    const x = (dx - b.x0) * 16, y = Hh - 16;
    R(x + 2, y, 13, 16, sh(trim, .85)); R(x + 3.5, y + 2, 10, 14, '#6b3f22'); R(x + 8.2, y + 2, .8, 14, '#4a2a16'); R(x + 6.5, y + 8, 1, 2, '#e0c060'); R(x + 10, y + 8, 1, 2, '#e0c060');
    const onl = MAPS[to] && MAPS[to].only; if (onl) { c.fillStyle = onl === 'f' ? '#e05a9a' : '#3a78c8'; c.beginPath(); c.arc(x + 8.5, y - 3, 2.6, 0, 7); c.fill(); }""",
      """    const gc = gapC(dx - b.x0), y = Hh - 16;
    R(gc - 6, y, 12, 16, sh(trim, .85)); R(gc - 4.8, y + 2, 9.6, 14, '#6b3f22'); R(gc - .4, y + 2, .8, 14, '#4a2a16'); R(gc - 2.2, y + 8, 1, 2, '#e0c060'); R(gc + 1.2, y + 8, 1, 2, '#e0c060');
    const onl = MAPS[to] && MAPS[to].only; if (onl) { c.fillStyle = onl === 'f' ? '#e05a9a' : '#3a78c8'; c.beginPath(); c.arc(gc, y - 3, 2.6, 0, 7); c.fill(); }""")
# atap seng: garis simetris dari tengah
ganti("    R(0, 0, W, rH, rc); for (let x = 0; x < W; x += 2.5) R(x, 0, .8, rH, sh(rc, 1.12)); R(0, rH - 1.5, W, 1.5, sh(rc, .7));",
      "    R(0, 0, W, rH, rc); for (let o = 0; o < W / 2; o += 2.5) { R(W / 2 - o - .4, 0, .8, rH, sh(rc, 1.12)); if (o) R(W / 2 + o - .4, 0, .8, rH, sh(rc, 1.12)); } R(0, rH - 1.5, W, 1.5, sh(rc, .7));")

ganti("SMP-SMA NURUL HAYAH 4 · v8.3</div>", "SMP-SMA NURUL HAYAH 4 · v8.4</div>")
ganti("unduh/SantriQuest2D_v8.3.apk", "unduh/SantriQuest2D_v8.4.apk")
open(p, 'w', encoding='utf-8').write(h)
print('ok')
