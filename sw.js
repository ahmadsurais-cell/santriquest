// SantriQuest2D web: simpan game agar tetap bisa dibuka tanpa internet.
// Halaman diambil dari jaringan dulu (supaya versi baru langsung terpakai), cadangan dari simpanan.
const SIMPANAN = 'santriquest-v8.3-web1';
const BERKAS = ['./', 'index.html', 'manifest.webmanifest', 'ikon-192.png', 'ikon-512.png', 'ikon-maskable-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(SIMPANAN).then(c => c.addAll(BERKAS)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('santriquest-') && k !== SIMPANAN).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;   // Firebase & server lain tidak disentuh
  if (u.pathname.endsWith('.apk')) return;
  e.respondWith(fetch(r).then(res => {
    if (res.ok) { const salin = res.clone(); caches.open(SIMPANAN).then(c => c.put(r, salin)); }
    return res;
  }).catch(() => caches.match(r, { ignoreSearch: true }).then(m => m || (r.mode === 'navigate' ? caches.match('index.html') : undefined))));
});
