# Versi web SantriQuest2D: manifest PWA, service worker, tombol Pasang / Unduh APK / Layar penuh.
# Aman untuk APK: semua kode web hanya jalan bila halaman dibuka lewat http(s), bukan file://.
# Pakai: python3 tools/web/patch_web.py index.html
import sys
p = sys.argv[1]
h = open(p, encoding='utf-8').read()
if 'id="webBar"' in h:
    print('sudah ditambal'); sys.exit()

def ganti(a, b):
    global h
    assert h.count(a) == 1, a
    h = h.replace(a, b)

ganti('<title>', '''<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#0E7A4F">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="SantriQuest2D">
<meta name="description" content="SantriQuest2D: game petualangan santri SMP-SMA NURUL HAYAH 4 Cigedang, Luragung, Kuningan. Main langsung di browser HP, tablet, dan laptop.">
<title>''')

ganti('</style>', '''/* versi web */
#webBar{display:none;gap:6px;flex-wrap:wrap;justify-content:center;margin-top:8px}
#webBar.on{display:flex}
#webBar button,#webBar a{font:600 13px/1 system-ui,sans-serif;padding:7px 11px;border-radius:999px;border:1px solid rgba(255,255,255,.35);background:rgba(14,122,79,.92);color:#fff;text-decoration:none;cursor:pointer;white-space:nowrap}
#webBar a{background:rgba(0,0,0,.45)}
#webBar [hidden]{display:none}
#webTip{position:absolute;left:50%;bottom:calc(14px + env(safe-area-inset-bottom));transform:translateX(-50%);max-width:min(92vw,520px);background:rgba(0,0,0,.82);color:#fff;font:14px/1.4 system-ui,sans-serif;padding:10px 14px;border-radius:12px;z-index:6;display:none;text-align:center}
</style>''')

ganti('SMP-SMA NURUL HAYAH 4 · Cigedang, Luragung, Kuningan</div>', '''SMP-SMA NURUL HAYAH 4 · Cigedang, Luragung, Kuningan<div id="webBar"><button id="wbPasang" hidden>📲 Pasang di HP</button><button id="wbLayar" hidden>⛶ Layar penuh</button><a id="wbApk" href="https://github.com/ahmadsurais-cell/santriquest2dnuha4/raw/main/unduh/SantriQuest2D_v8.4.apk" hidden>⬇ Unduh APK</a></div></div>''')
ganti('<div id="title" class="overlay">', '<div id="title" class="overlay">\n <div id="webTip"></div>')

ganti('</body>', '''<script>
// ---- versi web (GitHub Pages) ----
(function () {
  if (!/^https?:$/.test(location.protocol)) return;          // di APK (file://) tidak dipakai
  const bar = document.getElementById('webBar'), tip = document.getElementById('webTip');
  const bPasang = document.getElementById('wbPasang'), bLayar = document.getElementById('wbLayar'), aApk = document.getElementById('wbApk');
  const standalone = matchMedia('(display-mode: standalone), (display-mode: fullscreen)').matches || navigator.standalone;
  const ua = navigator.userAgent, android = /Android/i.test(ua), ios = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const sentuh = 'ontouchstart' in window || navigator.maxTouchPoints > 0;
  let tipT;
  function kabar(t, ms) { tip.textContent = t; tip.style.display = 'block'; clearTimeout(tipT); tipT = setTimeout(() => tip.style.display = 'none', ms || 6000); }
  if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
  if (standalone) return;                                    // sudah dipasang: tidak perlu tombol
  bar.classList.add('on');
  if (android) aApk.hidden = false;
  if (sentuh && document.documentElement.requestFullscreen) bLayar.hidden = false;
  let tawaran = null;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); tawaran = e; bPasang.hidden = false; });
  addEventListener('appinstalled', () => { bPasang.hidden = true; kabar('SantriQuest2D sudah terpasang. Buka dari ikon di layar HP.'); });
  if (ios) bPasang.hidden = false;
  bPasang.onclick = async () => {
    if (tawaran) { tawaran.prompt(); await tawaran.userChoice.catch(() => {}); tawaran = null; bPasang.hidden = true; return; }
    if (ios) kabar('iPhone/iPad: tekan tombol Bagikan di Safari, lalu pilih "Tambahkan ke Layar Utama".', 9000);
    else kabar('Buka menu browser (⋮), lalu pilih "Instal aplikasi" atau "Tambahkan ke layar utama".', 9000);
  };
  bLayar.onclick = async () => {
    try { await document.documentElement.requestFullscreen({ navigationUI: 'hide' }); if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').catch(() => {}); }
    catch (e) { kabar('Browser ini tidak mengizinkan layar penuh.'); }
  };
  document.addEventListener('fullscreenchange', () => { bLayar.hidden = !!document.fullscreenElement || !sentuh; });
})();
</script>
</body>''')
open(p, 'w', encoding='utf-8').write(h)
print('ok')
