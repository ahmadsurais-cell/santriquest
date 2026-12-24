# SantriQuest2D (Petualangan Santri)

Game petualangan RPG santri di Pondok Pesantren dan SMP-SMA NURUL HAYAH 4, Jl. Prabu Siliwangi No. 07, Cigedang, Luragung, Kuningan, Jawa Barat 45581.

## [▶ MAIN SEKARANG](https://ahmadsurais-cell.github.io/santriquest2dnuha4/)

Buka tautan di atas di HP atau laptop, lalu tekan **▶ Main Sekarang**. Tanpa instal, tanpa daftar, dan tanpa akun.

| | |
|---|---|
| Versi | 8.4 (pembaruan web 25 Desember 2026) |
| Main di browser | https://ahmadsurais-cell.github.io/santriquest2dnuha4/ |
| APK Android | [SantriQuest2D_v8.4.apk](https://github.com/ahmadsurais-cell/santriquest2dnuha4/raw/main/unduh/SantriQuest2D_v8.4.apk) |
| Prototipe 3D | [santriquest-3d](https://ahmadsurais-cell.github.io/santriquest2dnuha4/santriquest-3d/) |

![Layar judul SantriQuest2D v8.1](docs/Pratinjau_Judul_v81.png)

## Isi game

- **40 bab cerita**, termasuk event Rajab, Isra Mi'raj, Nisfu Sya'ban, Ramadhan, Lailatul Qadar, Zakat Fitrah, Idul Fitri, dan Idul Adha. Bonus 100 poin bila bab event ditamatkan di bulan Hijriah aslinya
- **413 soal** dalam 3 tingkat (Mudah, Sedang, Menantang), Soal Tantangan EXP ×2 mulai Bab 11, waktu jawab bos bisa diatur (bawaan 45 detik)
- **Peta sesuai denah** NURUL HAYAH 4 dengan 23 tempat bernomor
- **Main bareng realtime** di ruang umum NUHA4 (server Firebase, wilayah Singapura)
- **Misi Guru:** guru membuat misi dan soal untuk kelas tertentu, siswa mengerjakannya di dalam game, hasilnya bisa diunduh ke Excel
- **Mode Guru dan Panel Admin**, serta rekap misi dan rata-rata nilai untuk Mudir 'Am
- **Jam WIB dan jadwal sholat** untuk Cigedang, Luragung, Kuningan
- **Kebun dan kolam:** menanam sayur dan pohon (harus disiram), memancing ikan
- **Tampilan kartun**, bisa dikembalikan ke piksel klasik di Menu > Atur
- **3 slot simpanan** dan tombol layar untuk HP

## Main lewat web (tanpa instal)

- Dibuat untuk Chrome di HP Android dan tablet, Safari di iPhone/iPad, dan browser laptop.
- **▶ Main Sekarang** langsung memulai cerita baru. Bila sudah ada simpanan, tombolnya menjadi **▶ Lanjut Main** dan simpanan tidak tertimpa.
- Isi **Nama santri** dulu supaya mudah dikenali saat main bareng. Bila kosong, namanya "Santri".
- Di HP, posisi mendatar paling nyaman.
- **Pasang seperti aplikasi:** tombol **📲 Pasang di HP** di layar judul (atau menu ⋮ > *Instal aplikasi*).
- Setelah sekali dibuka, mode cerita tetap bisa dimainkan tanpa internet. Main bareng, Misi Guru, dan Mode Guru butuh internet.
- Web dan APK memakai server yang sama, jadi pemainnya bisa saling terlihat di ruang NUHA4.
- Simpanan cerita disimpan di perangkat/browser masing-masing, tidak ikut pindah antara web dan APK.

## Pasang APK di Android

1. **[⬇ Unduh SantriQuest2D_v8.4.apk](https://github.com/ahmadsurais-cell/santriquest2dnuha4/raw/main/unduh/SantriQuest2D_v8.4.apk)**, lalu buka berkasnya di HP Android (5.0 ke atas).
2. Izinkan "Instal aplikasi tidak dikenal" bila diminta.

Versi baru bisa dipasang langsung di atas versi lama tanpa uninstall, dan progres tetap tersimpan. Tombol **▶ Main Sekarang** baru ada di versi web; APK v8.4 memakai tombol mulai yang lama.

## Cara main bareng

- Sejak v8.0 semua santri otomatis masuk ruang umum **NUHA4** begitu game dimulai.
- Untuk ruang kelas sendiri: tekan 🌐, pilih **Buat ruang baru**, bagikan kodenya; teman mengetik kode itu lalu **Masuk ruang**.

## Mode Guru dan Panel Admin (v8.0)

1. Di layar judul tekan **Masuk Guru / Mudir 'Am**, masuk dengan email dan sandi.
2. **🎮 Masuk ke SantriQuest2D:** pilih Ustadz/Ustadzah dan kode ruang (bawaan NUHA4). Tombol 🎓 di layar membuka Panel Guru: pengumuman, panggil santri, kuis kilat (+10 poin), beri poin, dan keluarkan pemain.
3. **🛡 Panel Admin** (peran `admin` atau `mudir`): setujui guru yang mendaftar, ubah peran, pantau dan bersihkan ruang online, tulis pengumuman layar judul, lihat statistik.

**Aturan server v8 sudah terpasang** di Firebase (19 Des 2026). Bila `database.rules.json` berubah, salin isinya ke Firebase Console > Realtime Database > Rules > Publish.

Batas paket Spark: 100 sambungan serentak.

![Peta baru v8.0](docs/Pratinjau_Peta_v8.png)

![Main realtime v8.0](docs/Pratinjau_v8.png)

![Nomor tempat sesuai denah dan jam sholat v8.2](docs/Pratinjau_Tempat_v82.png)

![Peta kecil bernomor v8.2](docs/Pratinjau_Peta_v82.png)

## SantriQuest 3D (persiapan)

Folder [`santriquest-3d/`](santriquest-3d/) berisi prototipe peta 3D yang sudah tersambung ke server yang sama: pemain 3D dan santri 2D saling terlihat di Halaman Pondok. Rancangan lengkap: [`santriquest-3d/RANCANGAN.md`](santriquest-3d/RANCANGAN.md).

## Misi Guru

- **Guru / Mudir 'Am:** di layar judul tekan **Masuk Guru / Mudir 'Am**. Akun dibuat admin sekolah di Firebase.
- **Siswa:** buka Menu > **Misi Guru**, pilih kelas, lalu ikuti panah kuning ke tokoh pemberi misi.
- Panduan lengkap: [`docs/Panduan_Guru_dan_Misi_v6.docx`](docs/Panduan_Guru_dan_Misi_v6.docx)

![Tokoh v7.0](docs/Pratinjau_Tokoh_v7.png)

![Kebun Pondok](docs/Pratinjau_Kebun_v7.png)

![Pilihan cadar, Ustadzah Anita, dan Nada](docs/Pratinjau_Cadar_Anita_Nada_v71.png)

## Riwayat versi

- **Web, 25 Desember 2026:** tombol **▶ Main Sekarang** / **▶ Lanjut Main** di layar judul, tautan disesuaikan dengan nama repo `santriquest2dnuha4`
- **v8.4:** Gudang (No. 23) dibuat simetris dengan pintu di tengah dan bisa dimasuki (rak dan lemari perlengkapan pondok). Semua gedung kini simetris: tiang di kedua tepi, jendela dan pintu di tengah
- **v8.3:** Ruang Kelas Diniyah (No. 21) kini bisa dimasuki, terpisah dari Ruang Kelas Diniyah 2 (No. 18)
- **v8.2 Waktu nyata:** jam WIB dan jadwal sholat realtime untuk Cigedang, Luragung, Kuningan (Kemenag: Subuh 20°, Isya 18°, ihtiyath 2 menit). Saat waktu sholat masuk ada pengingat adzan; datang ke Masjid (No. 6) dalam 45 menit pertama mendapat pahala berjamaah (+10 poin dan EXP). Pagi, senja, dan malam di pondok mengikuti jam (Menu > Atur > Waktu nyata)
- **v8.2 Tempat sesuai denah:** 23 tempat bernomor tampil di peta (gedung kecil, lapangan, gerbang, papan nama), di peta kecil, daftar *Nomor Tempat* di Menu > Peta, dan lokasi kamu di layar ("No. 6 · Masjid NURUL HAYAH 4")
- **v8.2 Musuh lebih wajar:** di halaman pondok musuh hanya muncul di rumput tinggi, paling cepat setelah 10 langkah di rumput, lalu peluangnya naik pelan; jalan setapak, lapangan, dan sesaat setelah keluar ruangan aman
- **v8.1:** nama game menjadi **SantriQuest2D** (layar judul, ikon HP, web, berkas APK). Id aplikasi, alamat web, dan simpanan tetap, jadi APK v8.1 langsung memperbarui versi lama
- **v8.0 Peta baru:** Halaman Pondok dan Sekolah SMP-SMA jadi satu peta sesuai denah NURUL HAYAH 4 (23 gedung, nomor sama dengan denah)
- **v8.0 Gerak analog:** joystick di layar HP (atau WASD/panah), masuk dan keluar ruangan langsung tanpa layar loading
- **v8.0 Realtime:** semua santri otomatis masuk ruang umum **NUHA4** dan saling melihat bergerak halus (bisa dimatikan di Menu > Bareng)
- **v8.0 Mode Guru:** guru dan Mudir 'Am masuk ke dalam game dengan label emas: pengumuman, panggil santri ke titik kumpul, kuis kilat, beri poin, tertibkan pemain
- **v8.0 Panel Admin:** akun & peran guru, ruang online, pengumuman & setelan lobi, statistik
- **v7.3:** nama game menjadi SantriQuest (di HP dan layar judul); simpanan lama tetap aman
- **v7.2:** logo baru SantriQuest untuk ikon aplikasi dan ikon tab browser
- **v7.1:** Ustadzah Anita di Koperasi, Nada di Gedung Kelas Diniyah, dan pilihan cadar untuk santriwati (pembuat karakter dan Menu > Karakter)
- **v7.0:** Bab 16 sampai 40, kebun, dan kolam
- **v6.0:** Misi Guru dan tampilan kartun

## Isi repositori

| Berkas | Isi |
|---|---|
| `index.html` | Game lengkap dalam satu berkas |
| `manifest.webmanifest`, `sw.js`, `ikon-*.png` | Pemasangan sebagai aplikasi web dan simpanan tanpa internet |
| `database.rules.json` | Aturan keamanan Firebase Realtime Database |
| `unduh/` | APK siap pasang |
| `android/` | Pembungkus APK (WebView) dan skrip `build.sh` |
| `tools/web/` | Tambahan versi web: tombol Pasang, Unduh APK, Layar penuh (`patch_web.py`) |
| `tools/v6/` | Kode tambahan v6.0 (Misi Guru, tampilan kartun) |
| `tools/v84/` | Gudang simetris dan bisa dimasuki, gedung simetris (`patch84.py`) |
| `tools/v83/` | Pintu dan ruang dalam Ruang Kelas Diniyah No. 21 (`patch83.py`) |
| `tools/v82/` | Waktu nyata, jadwal sholat, nomor tempat, musuh lebih wajar (`patch82.py` + `v82_waktu.js`) |
| `tools/v81/` | Ganti nama ke SantriQuest2D (`ganti_nama_2d.py`) |
| `tools/v8/` | Peta baru (`gen_map.py` dari `layout_NURUL_HAYAH_4.json`), gerak analog, realtime, Mode Guru, Panel Admin, aturan server v8 |
| `santriquest-3d/` | Prototipe SantriQuest 3D dan rancangannya |
| `tools/v7/` | Kode tambahan v7.0 dan v7.1 (Bab 16–40, kebun, kolam, bank soal, slot, cadar, tokoh baru) |
| `docs/` | Panduan guru dan pratinjau |

Kunci tanda tangan APK sengaja tidak disimpan di sini.

Dikembangkan oleh Ahmad Surais, S.Pd., guru Informatika SMP-SMA NURUL HAYAH 4.
Huruf Arab: Amiri (SIL Open Font License).
