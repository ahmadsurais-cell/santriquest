# SantriQuest2D v8.1: ganti nama tampilan SantriQuest -> SantriQuest2D.
# Id paket, kunci localStorage, dan server Firebase tidak diubah (simpanan & progres tetap).
# Pakai: python3 tools/v81/ganti_nama_2d.py index.html
import sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if 'SantriQuest2D' in h:
    print('sudah diganti'); sys.exit()

def ganti(a, b, n=1):
    global h
    assert h.count(a) == n, (a, h.count(a))
    h = h.replace(a, b)

ganti('<meta name="apple-mobile-web-app-title" content="SantriQuest">', '<meta name="apple-mobile-web-app-title" content="SantriQuest2D">')
ganti('content="SantriQuest: game petualangan', 'content="SantriQuest2D: game petualangan')
ganti('<title>SantriQuest - Petualangan Santri NURUL HAYAH 4</title>', '<title>SantriQuest2D - Petualangan Santri NURUL HAYAH 4</title>')
ganti('<h1>SANTRI<span class="q">QUEST</span></h1>', '<h1>SANTRI<span class="q">QUEST</span><span class="d2">2D</span></h1>')
ganti('#title h1 .q{', '#title h1 .d2{display:table;margin:.12em auto 0;padding:0 .35em;font-size:.55em;letter-spacing:0;color:#0E7A4F;background:#F5B301;border-radius:.25em;text-shadow:none;box-shadow:0 3px 0 #7a4a12}\n#title h1 .q{')
ganti('SMP-SMA NURUL HAYAH 4 · v8.0</div>', 'SMP-SMA NURUL HAYAH 4 · v8.1</div>')
ganti('unduh/SantriQuest_v8.0.apk', 'unduh/SantriQuest2D_v8.1.apk')
ganti('SantriQuest kini memakai peta baru', 'SantriQuest2D kini memakai peta baru')
ganti('bab SantriQuest.', 'bab SantriQuest2D.')
ganti("'🎮 Masuk ke SantriQuest'", "'🎮 Masuk ke SantriQuest2D'")
ganti('Masuk ke SantriQuest sebagai', 'Masuk ke SantriQuest2D sebagai')
ganti('Panel Admin SantriQuest<', 'Panel Admin SantriQuest2D<')
ganti("kabar('SantriQuest sudah terpasang.", "kabar('SantriQuest2D sudah terpasang.")
left = [l for l in h.split('\n') if 'SantriQuest' in l.replace('SantriQuest2D', '')]
assert not left, left
open(p, 'w', encoding='utf-8').write(h)
print('ok')
