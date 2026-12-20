# SantriQuest2D v8.2 -> v8.3: Ruang Kelas Diniyah (No. 21) kini bisa dimasuki,
# terpisah dari Ruang Kelas Diniyah 2 (No. 18). Pakai: python3 tools/v83/patch83.py index.html
import sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if "'kelasDin'" in h:
    print('sudah ditambal'); sys.exit()

def ganti(a, b, n=1):
    global h
    assert h.count(a) == n, (a[:80], h.count(a))
    h = h.replace(a, b)

# pintu di sisi selatan gedung No. 21, menghadap jalan paving
ganti('"d":"Ruang kelas diniyah bertiang oranye dengan papan pengumuman dan pohon mangga.","doors":[]',
      '"d":"Ruang kelas diniyah bertiang oranye dengan papan pengumuman dan pohon mangga.","doors":[["kelasDin",67,11]]')
# ubin pintu (batu, bisa diinjak) di baris 11 kolom 67
i = h.index('const MAP8 = ') + len('const MAP8 = ')
import json
d, _ = json.JSONDecoder().raw_decode(h[i:])
old = d['rows'][11]; assert old[67] == 'β', old[67]
new = old[:67] + 'δ' + old[68:]
ganti('"' + old + '"', '"' + new + '"')
# ruang dalam No. 21: tata letak kelas yang sama (meja, papan tulis, lemari kitab)
ganti("  MAPS.kelas = { id: 'kelas', name: 'Gedung Kelas Diniyah', g: kl, music: 'indoor', exit: [8, 9] };",
      "  MAPS.kelas = { id: 'kelas', name: 'Gedung Kelas Diniyah', g: kl, music: 'indoor', exit: [8, 9] };\n"
      "  MAPS.kelasDin = { id: 'kelasDin', name: 'Ruang Kelas Diniyah', g: kl.map(r => r.slice()), music: 'indoor', exit: [8, 9] };")
ganti("'hanafi', 'kelas', 'makan',", "'hanafi', 'kelas', 'kelasDin', 'makan',")
ganti("PLACE_INFO.kebun = 'Petak sayur, pohon, kolam ikan';", "PLACE_INFO.kebun = 'Petak sayur, pohon, kolam ikan'; PLACE_INFO.kelasDin = 'Ruang belajar kitab diniyah';")
ganti("SMP-SMA NURUL HAYAH 4 · v8.2</div>", "SMP-SMA NURUL HAYAH 4 · v8.3</div>")
ganti("unduh/SantriQuest2D_v8.2.apk", "unduh/SantriQuest2D_v8.3.apk")
open(p, 'w', encoding='utf-8').write(h)
print('ok')
