---
name: direct-rfx-motion
description: Gunakan untuk menyutradarai, merancang, membuat, atau mengkritik animasi 3D, motion graphics bergaya After Effects, iklan produk, dan video sinematik. Gunakan Blender untuk aset 3D statis dan EffectCraft untuk seluruh timeline, kamera, compositing, audio serta ekspor. Terapkan juga pada storyboard, parallax, tipografi manual, kamera terukur dan revisi hasil generik atau AI slop. Gunakan juga untuk proyek selain RFX.
---

# RFX Motion Direction

**Edisi 02 · 23 Desember 2026**  
Panduan motion graphics, iklan pendek dan sinematografi 3D. File ini memuat alur, langkah dan pemeriksaan. Buka rujukan di bawah hanya saat shot membutuhkannya.

| Rujukan | Buka saat |
|---|---|
| [references/studies.md](references/studies.md) | Memilih prinsip gerak, menguji parallax, menyiapkan aset Blender, menyusun adegan di EffectCraft, melihat contoh teruji MIC 2 V2, atau membuat karakter dan interaksi tangan |
| [references/camera.md](references/camera.md) | Menentukan lensa, jarak, fokus, blur, atau kalibrasi Zoom kamera EffectCraft |
| [scripts/lens.py](scripts/lens.py) | Menghitung bidang pandang dan toleransi fokus. Contoh perintah ada di camera.md |

> Contoh pemakaian — Gunakan `$direct-rfx-motion` untuk membuat preview vertikal tiga detik. Telunjuk menaikkan fader dan fokus berpindah ke skala nol. Pertahankan audio yang disetujui dan pastikan timing masih bisa diedit setelah proyek dibuka kembali.

Mulai dari keputusan yang terlihat di layar. Deskripsikan apa yang diinginkan tokoh, apa yang berubah, dan satu benda yang membuat perubahan itu bisa terlihat. Tolak hasil generik saat menilai karya sendiri. Perbaiki bagian yang gagal sebelum menyerahkan hasil.

## Alur produksi RFX

**Buat aset 3D di Blender. Kerjakan seluruh timeline dan ekspor final di EffectCraft.** Terapkan alur ini sejak preview pertama sampai master, kecuali pengguna meminta alur lain.

| Tahap | Pekerjaan | Hasil |
|---|---|---|
| Blender | Modelkan bagian yang terlihat, atur skala, titik putar, pose dasar, UV, material dan tekstur. Simpan detail permukaan ke tekstur bila perlu. | Sumber `.blend` statis dan aset `.glb` terpisah untuk bagian yang bergerak sendiri |
| EffectCraft | Impor model ke komposisi Advanced 3D. Atur blocking, kamera, fokus, cahaya dinamis, bayangan, animasi, kurva, tipografi, transisi, efek dan audio di timeline. | Proyek `.ecproj` dengan layer dan keyframe yang bisa disunting |
| Pemeriksaan | Buka ulang proyek dari folder lain, ubah satu keyframe pada salinan, periksa dampaknya, lalu ekspor dari proyek asli di EffectCraft. | Preview atau master sesuai brief, beserta sumber portabel bila diminta |

Jangan merender seluruh shot di Blender lalu menjadikan urutan PNG atau video sebagai dasar animasi di EffectCraft. Saat timing, framing, fokus atau suara berubah, revisi langsung di `.ecproj`. Kembali ke Blender hanya saat asetnya perlu berubah. Gunakan Remotion jika diminta secara khusus.

Sebelum membuat shot lengkap, baca [Alur kerja Blender dan EffectCraft](references/studies.md#alur-kerja-blender-dan-effectcraft) dan uji bagian tersulit selama 2–3 detik. Jika ada kendala impor atau ekspor, jelaskan batas yang teruji. Pertahankan timeline di EffectCraft dan kerjakan bagian yang masih bisa diselesaikan.

## Tentukan hasil yang diminta

- **Rencana** — tulis logline, satu ide visual, pembagian waktu, aksi, kalimat yang betul-betul tampil, suara, dan shot paling berisiko untuk diuji. Tandai asumsi. Jangan mengaku sudah merender.
- **Produksi** — pertahankan materi yang telah disetujui. Buat animatic, uji shot sulit, lalu render dan periksa file final. Simpan sumber yang bisa disunting sesuai permintaan.
- **Revisi** — pisahkan yang terkunci dan yang diubah. Beri timecode, gejala yang terlihat, penyebab yang diduga, perbaikan, dan cara memeriksanya. Pertahankan kamera atau audio yang sudah disukai kecuali perubahan memang memerlukannya.
- **Studi referensi** — periksa rekaman yang tersedia. Bedakan pengamatan dari dugaan. Untuk tindakan cepat periksa beberapa frame berurutan. Jangan menyimpulkan focal length, software, atau rig persis dari tampilan akhir.

## Rancang satu adegan sampai bekerja

1. Catat rasio, durasi, fps, platform, bahasa, sumber harga atau klaim, dan hak aset. Gunakan ukuran proyek yang ada. Bila kosong, mulai uji vertikal pada 1080 × 1920, 30 fps. Untuk versi horizontal, blok ulang posisi mata, ruang gerak, teks dan jalur kamera.
2. Tulis aksi dengan kata kerja spesifik. Contoh, “Ibu jari menahan pengunci, telunjuk memutar cincin hingga dua garis bertemu.” Uji dengan mematikan logo. Bila merek apa pun bisa menggantikannya tanpa mengubah aksi, tunjukkan satu perilaku produk yang khas.
3. Buka [Studi gerak dan pilihan alat](references/studies.md). Pilih satu prinsip gerak dan satu prinsip grafis. Rancang properti, motif dan urutan baru. Jaga perbedaan antara edisi dengan mengganti konflik, lokasi, cara kerja benda dan penyelesaian.
4. Buat blocking dalam meter. Tentukan benda depan, subjek, latar, posisi kamera awal dan akhir. Ukur menurut [Kamera dan fokus](references/camera.md). Untuk close-up, hitung bidang pandang dan toleransi fokus dengan `scripts/lens.py`. Catat ulang saat kamera, target atau focal length berubah.
5. Beri benda utama volume sungguhan di Blender. Modelkan sisi belakang yang terungkap, sambungan, tebal bahan, bevel sesuai skala dan detail pakai di titik sentuh. Uji tampak miring dalam material abu-abu. Kunci harus punya batang yang bisa masuk, lubang dan poros gagang harus segaris. Pakai bidang datar hanya bila sesuai sifat benda atau bahasa kolase yang dipilih.
6. Bangun pencahayaan dari sumber di lokasi. Periksa arah bayangan kontak, pantulan dan siluet di tengah gerak. Animasikan gerak sebab-akibat, misalnya ujung kabel berhenti lebih dulu, lengkungannya menyusul. Periksa telapak, pergelangan dan jari ketika menggenggam. Beri tiap jari waktu tekan, tahan dan lepas yang sesuai bebannya. Untuk close-up, variasikan warna kulit, kekasaran permukaan dan lipatan ruas pada skala nyata. Uji detailnya di ukuran tayang.
7. Desain huruf secara manual. Pisahkan salinan teks, artwork, badan objek, kaca, dan pantulan. Tentukan peran tiap gaya huruf, grid, baseline, kerning, kontras dan ruang kosong. Rancang satu ciri khas, misalnya ekor R sejajar garis indikator. Cocokkan cetakan melalui UV, layar lewat satu permukaan emisi, dan overlay lewat layer terpisah. Hindari dua versi teks yang saling menimpa. Matikan efek dan baca lagi pada ukuran ponsel.
8. Tentukan frame awal, antisipasi, aksi, kontak, dan diam. Atur kurva kecepatan serta lintasan secara terpisah. Percepat ketika pandangan tertutup atau arah berganti. Beri waktu baca setelah gerak. Hindari Easy Ease, overshoot atau guncangan seragam. Gunakan time remap hanya untuk tujuan tertentu dan cek kontinuitas di sekitar kontak.
9. Susun VO, ambience, musik dan foley pada trek terpisah. Untuk RFX, pertahankan take Vanya yang sudah disetujui bila tersedia dan diminta. Pertahankan musik dan SFX yang dikunci. Tempatkan klik fisik tepat saat kontak, whoosh pelan untuk perlintasan yang cukup cepat. Sisakan hening. Hindari bunyi “tuing” dan swish setiap cut. Bila ada sensor, periksa VO, layar, pantulan dan subtitle.
10. Uji animatic tanpa audio, lalu dengarkan tanpa gambar. Periksa frame pertama, puncak gerak, kontak ±2 frame, fokus mendarat, dan akhir. Tinjau ekspor pada kecepatan normal, 0,25× dan ukuran ponsel dengan overlay platform terkini. Verifikasi durasi, fps, orientasi, audio, sinkronisasi, clipping dan ejaan.

## Catatan per shot

| Frame masuk–keluar | Aksi dan titik baca | Gate, mm, f-stop | Kamera → subjek / fokus / latar | Gerak, kontak dan suara | Bukti lolos |
|---|---|---|---|---|---|
| 000–059, 30 fps | Dua takik bertemu | 20,25 × 36 mm, 60 mm, f/5.6 | 0,42 / 0,42 / 1,20 m, sepanjang sumbu | Antisipasi f08, klik f32, diam f40–59 | Kedua takik tajam, jari berhenti di permukaan |

## Tolak atau perbaiki sebelum rilis

| Gejala | Uji cepat | Tindakan |
|---|---|---|
| Gerak terkunci di hasil render | Geser satu keyframe fader atau kamera di salinan proyek | Pisahkan model dan pulihkan kontrol geraknya di EffectCraft |
| Tangan terlihat seperti plastik | Periksa pantulan, pori dan lipatan di bawah dua arah cahaya | Variasikan respons permukaan dan warna lokal. Kurangi bintik yang terbaca sebagai kotoran |
| Kamera hanya memperbesar poster | Geser kamera menyamping dan lihat tepi objek | Modelkan bidang yang muncul, atur jarak dan oklusi |
| Teks tampak ditempel | Matikan layer cetak, periksa apakah tulisan masih ada | Bersihkan basis, susun ulang huruf, samakan perspektif dan cahaya |
| Gerak terasa otomatis | Baca grafik kecepatan dan tonton tanpa musik | Pindahkan aksen ke aksi, sisakan jeda, hapus gerak tanpa fungsi |
| Sorot dan blur menutupi informasi | Matikan bloom, grain dan DOF | Perbaiki hierarki dan cahaya, ukur fokus, hidupkan efek seperlunya |
| Informasi terlihat palsu | Cocokkan dengan sumber dan alur yang berlaku | Ganti data, tandai simulasi atau hapus klaim |
| Suara terasa berlebihan | Dengarkan di speaker ponsel | Kurangi efek yang menutup konsonan dan hentikan bunyi dekoratif |

Catat hasil sebagai **teruji**, **perkiraan**, atau **belum dicek**. Saat sumber tidak ada atau render gagal, sebutkan batasnya dan serahkan bagian yang benar-benar selesai. Jangan mengemas footage, identitas, font, model, rekaman suara atau musik pihak lain tanpa izin redistribusi.
