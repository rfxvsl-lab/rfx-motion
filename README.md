<p align="center"><img src="assets/banner.svg" alt="RFX Motion" width="100%"></p>

<p align="center">
  <b>Skill menyutradarai animasi 3D, motion graphics, iklan produk, dan video sinematik untuk AI agent.</b><br>
  Kamera terukur · gerak sebab-akibat · tipografi manual · suara yang tahu kapan diam.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/skill-direct--rfx--motion-102a43?style=for-the-badge" alt="skill">
  <img src="https://img.shields.io/badge/install-npx-ffd21f?style=for-the-badge" alt="npx">
  <img src="https://img.shields.io/badge/agents-Codex%20%C2%B7%20Claude%20%C2%B7%20Cursor-3aa655?style=for-the-badge" alt="agents">
</p>

---

## ⚡ Pasang dalam 10 detik

```bash
npx github:rfxvsl-lab/rfx-motion
```

Satu perintah masang ke **Codex · Claude · Agents · Cursor** sekaligus. Nggak perlu clone, nggak perlu copy manual.

<details>
<summary><b>Target satu agent saja</b></summary>

```bash
npx github:rfxvsl-lab/rfx-motion codex
npx github:rfxvsl-lab/rfx-motion claude
npx github:rfxvsl-lab/rfx-motion agents
npx github:rfxvsl-lab/rfx-motion cursor
```

</details>

## 🎬 Pakai

Di agent mana pun, panggil skill-nya pakai tag favoritmu:

| Tag | Contoh | Buat apa |
|---|---|---|
| `$` | `$direct-rfx-motion rancang shot iklan 15 detik` | Codex |
| `@` | `@direct-rfx-motion kritik animasi ini` | mention file/skill |
| `/` | `/direct-rfx-motion storyboard prewedding` | slash command |

<p align="center"><img src="assets/frames.svg" alt="Antisipasi aksi kontak diam" width="100%"></p>

## 🧭 Cara skill ini bekerja

1. **Keputusan yang terlihat** — apa yang diinginkan tokoh, apa yang berubah, benda apa yang membuat perubahan itu terlihat.
2. **Blocking terukur** — benda depan, subjek, latar, kamera awal–akhir, dalam meter. Bukan kira-kira.
3. **Volume sungguhan** — sisi belakang, sambungan, bevel, detail titik sentuh. Poster yang di-zoom ditolak.
4. **Tipografi manual** — grid, baseline, kerning, satu ciri khas. Teks ditempel = gagal.
5. **Frame jujur** — antisipasi, aksi, kontak, diam. Tanpa Easy Ease seragam.
6. **Suara tahu diri** — klik tepat saat kontak, whoosh seperlunya, hening disisakan.

## 📦 Isi skill

| File | Isi |
|---|---|
| `SKILL.md` | Alur menyutradarai: rencana, produksi, revisi, studi referensi |
| `references/studies.md` | Studi gerak dan pilihan alat |
| `references/camera.md` | Kamera, fokus, blocking terukur |
| `scripts/lens.py` | Hitung bidang pandang dan toleransi fokus |
| `agents/openai.yaml` | Metadata Codex/OpenAI |

## 🚫 Yang ditolak skill ini

- Kamera cuma memperbesar poster
- Teks tampak ditempel, dua versi teks menimpa
- Gerak terasa otomatis, overshoot seragam
- Bloom/blur menutupi informasi
- Klaim palsu tanpa sumber
- Bunyi "tuing" dan swish di setiap cut

---

<p align="center"><i>Direct the shot. Earn the movement.</i><br><b>RFX Visual</b> · Malang</p>
