<p align="center"><img src="assets/banner.svg" alt="RFX Motion" width="100%"></p>

<p align="center">
  <img src="assets/cat.svg" width="150" alt="Kucing kameramen">
  <img src="assets/key.svg" width="150" alt="Kunci RFX">
  <img src="assets/robot.svg" width="150" alt="Robot sutradara">
</p>

<p align="center">
  <b>Skill menyutradarai animasi 3D, motion graphics, iklan produk, dan video sinematik untuk AI agent.</b><br>
  Kamera terukur · gerak sebab-akibat · tipografi manual · suara yang tahu kapan diam.<br>
  Edisi 03 menambah sistem produksi berulang: pengukuran referensi · STYLE.md per klien · template terkunci · QA hook-first · cek pra-posting terukur.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skill-direct--rfx--motion-102a43?style=for-the-badge" alt="skill">
  <img src="https://img.shields.io/badge/install-npx-ffd21f?style=for-the-badge" alt="npx">
  <img src="https://img.shields.io/badge/agents-Codex%20%C2%B7%20Claude%20%C2%B7%20Cursor-3aa655?style=for-the-badge" alt="agents">
</p>

<img src="assets/divider.svg" width="100%" alt="">

<table>
<tr>
<td width="180"><img src="assets/cat.svg" width="170" alt="Kucing kameramen"></td>
<td>

## ⚡ Pasang dalam 10 detik

```bash
npx github:rfxvsl-lab/rfx-motion
```

Satu perintah masang dua skill, `direct-rfx-motion` dan `poster-tipografis`, ke **Codex · Claude · Agents · Cursor** sekaligus. Nggak perlu clone, nggak perlu copy manual.

<details>
<summary><b>Target satu agent saja</b></summary>

```bash
npx github:rfxvsl-lab/rfx-motion codex
npx github:rfxvsl-lab/rfx-motion claude
npx github:rfxvsl-lab/rfx-motion agents
npx github:rfxvsl-lab/rfx-motion cursor
```

</details>

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

<table>
<tr>
<td>

## 🎬 Pakai

Di agent mana pun, panggil skill-nya pakai tag favoritmu:

| Tag | Contoh | Buat apa |
|---|---|---|
| `$` | `$direct-rfx-motion rancang shot iklan 15 detik` | Codex |
| `@` | `@direct-rfx-motion kritik animasi ini` | mention file/skill |
| `/` | `/direct-rfx-motion storyboard prewedding` | slash command |
| `/` | `/poster-tipografis feed promo 4:5` | poster yang hurufnya jadi bintang |

</td>
<td width="180"><img src="assets/robot.svg" width="170" alt="Robot sutradara"></td>
</tr>
</table>

<p align="center"><img src="assets/frames.svg" alt="Antisipasi aksi kontak diam" width="100%"></p>

<img src="assets/divider.svg" width="100%" alt="">

<table>
<tr>
<td width="180"><img src="assets/key.svg" width="170" alt="Kunci RFX"></td>
<td>

## 🧭 Cara skill ini bekerja

1. **Keputusan yang terlihat** — apa yang diinginkan tokoh, apa yang berubah, benda apa yang membuat perubahan itu terlihat.
2. **Blocking terukur** — benda depan, subjek, latar, kamera awal–akhir, dalam meter. Bukan kira-kira.
3. **Volume sungguhan** — sisi belakang, sambungan, bevel, detail titik sentuh. Poster yang di-zoom ditolak.
4. **Tipografi manual** — grid, baseline, kerning, satu ciri khas. Teks ditempel = gagal.
5. **Frame jujur** — antisipasi, aksi, kontak, diam. Tanpa Easy Ease seragam.
6. **Suara tahu diri** — klik tepat saat kontak, whoosh seperlunya, hening disisakan.

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

## 📦 Isi skill

| File | Isi |
|---|---|
| `SKILL.md` | Alur menyutradarai: rencana, produksi, revisi, studi referensi |
| `references/studies.md` | Studi gerak dan pilihan alat |
| `references/camera.md` | Kamera, fokus, blocking terukur |
| `scripts/lens.py` | Hitung bidang pandang dan toleransi fokus |
| `agents/openai.yaml` | Metadata Codex/OpenAI |

### 🔠 `poster-tipografis`

Untuk poster, feed, thumbnail dan key visual. Mulai dari tujuan iklan dan urutan baca, baru gaya. Isinya juga enam teknik huruf (tembus badan, script menabrak, huruf jadi benda, foto di dalam huruf, keluar bingkai, huruf gelembung), susunan lapisan, pasangan font bebas lisensi, palet, kode Python untuk memanjangkan huruf tanpa merusak tebalnya, dan daftar periksa sebelum kirim.

<table>
<tr>
<td>

## 🚫 Yang ditolak skill ini

- Kamera cuma memperbesar poster
- Teks tampak ditempel, dua versi teks menimpa
- Gerak terasa otomatis, overshoot seragam
- Bloom/blur menutupi informasi
- Klaim palsu tanpa sumber
- Bunyi "tuing" dan swish di setiap cut

</td>
<td width="180"><img src="assets/cat.svg" width="170" alt="Kucing kameramen"></td>
</tr>
</table>

<p align="center">
  <img src="assets/robot.svg" width="120" alt="Robot">
  <img src="assets/cat.svg" width="120" alt="Kucing">
  <img src="assets/key.svg" width="120" alt="Kunci">
</p>

<p align="center"><i>Direct the shot. Earn the movement.</i><br><b>RFX Visual</b> · Malang</p>

<img src="assets/wave.svg" width="100%" alt="">
