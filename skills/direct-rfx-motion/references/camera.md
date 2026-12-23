# Kamera dan fokus

## Muat ukuran sebenarnya

- Pakai 1 unit Blender = 1 m. Ukur lebar properti. Untuk benda 10 cm yang mengisi 70% lebar gambar, target lebar bidang pada subjek sekitar 14,3 cm.
- Pilih gate aktif, yaitu bidang sensor yang benar-benar masuk hasil. Preset vertikal memakai 20,25 × 36 mm, piksel persegi, 1080 × 1920. Bila memakai kamera uji aset di Blender, pilih Perspective, Sensor Fit **Vertical**, tinggi 36 mm, skala render 100%. Untuk 1920 × 1080 gunakan tinggi 20,25 mm agar lebar tetap 36 mm. Tetapkan ulang posisi kamera.
- Ukur dari pusat proyeksi kamera sepanjang arah pandang. Di luar pusat layar gunakan kedalaman aksial. Periksa konvensi sumbu di tiap aplikasi. Di tiap keyframe catat jarak ke detail subjek d, bidang fokus s dan latar b secara terpisah. Fokuskan ke titik kontak atau mata terdekat. Di EffectCraft, animasikan Focus Distance pada kamera dan periksa hasil ketika kamera bergerak.
- Pilih posisi untuk perspektif. Dari posisi tetap, ganti focal length untuk mengatur cakupan. Bergerak mendekat dengan lensa lebih lebar mengubah perbandingan ukuran benda depan dan belakang. Translasi kamera menimbulkan parallax. Zoom optik dari titik tetap tidak menghasilkan pergeseran relatif yang sama.
- Mulai eksplorasi pada 18–28 mm untuk melintas dekat benda, 35–50 mm untuk ruang dan aksi, atau 55–100 mm untuk detail dari jarak kerja lebih jauh. Ini rentang uji dengan gate di atas. Cek batas fokus dekat lensa fisik, clipping dan ruang gerak model.

## Kalibrasi kamera EffectCraft

Untuk piksel persegi, tentukan Zoom dalam piksel dengan rumus **focal length × tinggi gambar / tinggi gate aktif**. Gunakan satuan mm untuk lensa dan gate. Untuk lensa 65 mm, gate vertikal 36 mm dan tinggi 1920 px, Zoom ≈ 3466,67 px. Pertahankan titik pandang saat membandingkan hasil proyeksi.

Tetapkan skala dunia saat impor GLB. Dalam contoh MIC 2 V2, 1 m = 10.000 unit komposisi, jadi pergeseran 55 mm setara 550 unit. Fokus 0,27 m setara 2.700 unit pada skala itu. Jangan memasukkan angka f-stop langsung sebagai nilai Aperture dalam piksel. Bandingkan detail tajam dan ukuran blur pada frame uji sebelum mengunci setelan.

## Jalankan kalkulator

Jalankan dari folder skill dengan Python 3, tanpa paket tambahan. Rumus dan tabel di bawah juga dapat dipakai langsung.

```sh
python3 scripts/lens.py --mm 20 --stop 1.8 --focus .35 --background 5
python3 scripts/lens.py --mm 20 --stop 1.8 --focus 2 --background 5
python3 scripts/lens.py --mm 60 --stop 5.6 --subject .43 --focus .42 --background 1.2
python3 scripts/lens.py --mm 40 --stop 4 --focus 1 --background 4 --pixels 1920 1080 --gate-height 20.25 --coc .01875
```

Jarak dalam meter. Focal length, tinggi gate, dan ambang ketajaman (CoC) dalam mm. Tanpa `--subject`, d sama dengan s. Untuk ambang 1 piksel pakai tinggi gate dibagi tinggi hasil dalam piksel. Pilih ambang sesuai ukuran tayang dan kebutuhan keterbacaan.

| Lensa | Fokus = subjek | Latar dari kamera | Lebar bidang | Rentang tajam perkiraan | Diameter blur latar |
|---|---:|---:|---:|---:|---:|
| 20 mm f/1.8 | 0,35 m | 5 m | 35,44 cm | 34,05–36,00 cm | 33,4 px |
| 20 mm f/1.8 | 2 m | 5 m | 202,50 cm | 1,714–2,401 m | 3,6 px |
| 50 mm f/1.8 | 0,875 m | 5,525 m | 35,44 cm | 86,54–88,49 cm | 75,6 px |
| 60 mm f/5.6 | 0,42 m | 1,2 m | 14,18 cm | 41,56–42,45 cm | 61,9 px |

Dua baris pertama mengubah jarak fokus dan posisi subjek. Bandingkan baris pertama dan ketiga untuk framing setara. Kamera mundur 52,5 cm, jarak subjek ke latar tetap. Rentang tajam di subjek hampir sama meski ukuran blur latarnya berubah. Karakter bokeh juga bergantung pada bentuk bukaan, highlight dan lensa. Angka mm kecil tidak menjamin bokeh kuat.

## Perhitungan dan pemeriksaan

Gunakan satuan mm dalam rumus. Ambil lebar gate W, focal length f, angka aperture N, ambang c dan tinggi gate H. Untuk proyeksi perspektif, lebar bidang = W × d / f dan sudut horizontal = 2 atan(W / 2f). Estimasi jarak kerja untuk lebar bidang target L adalah d = f × L / W.

Untuk lensa tipis ideal, tetapkan k = N c (s − f) / f². Batas dekat = s / (1 + k), jauh = s / (1 − k) atau tak hingga bila k ≥ 1. Diameter blur pada kedalaman z = f² |z − s| / [N z (s − f)]. Kalikan dengan tinggi piksel / H. Ini estimasi optik untuk merencanakan shot. Perbedaan model blur renderer, focus breathing, makro, dan bentuk iris bisa mengubah hasil. Jangan menjanjikan ukuran bokeh render persis.

1. Letakkan penggaris virtual sejajar bidang sensor di kedalaman subjek dan cek framing tanpa DOF. Uji kamera awal, tengah dan akhir.
2. Hidupkan DOF, periksa render detail penting pada 100%. Untuk benda miring ukur kedua ujungnya. Bila satu ujung kabur, naikkan angka f, ratakan sudut atau pindahkan fokus. Periksa ulang pantulan kaca.
3. Contoh perpindahan fokus pada 30 fps, tahan di tangan sampai f12, mulai pindah f13, mendarat di indikator f24 dan beri waktu baca. Ukur ulang ketika dolly bergerak. Uji hasil tanpa motion blur agar salah fokus mudah terlihat.
4. Mulai shutter 180° atau 1/60 detik pada 30 fps. Uji 90° bila teks bergerak terlalu kabur. Bandingkan dengan memperlambat gerak atau memperpanjang diam. Hindari motion blur ganda saat compositing.

Rujukan lanjutan tersedia di [kamera Blender](https://docs.blender.org/manual/en/latest/render/cameras.html), [panduan aperture Nikon](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/how-to-use-aperture-and-nd-filters-to-control-the-depth-of-field-in-movies) dan [persamaan DoF](https://www.dofmaster.com/equations.html).
