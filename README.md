# Financial Decision Canvas & Financial Review Canvas

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content_License-CC_BY--SA_4.0-lightgrey.svg)](LICENSE-CONTENT-CC-BY-SA-4.0.txt)
[![Code License: Apache 2.0](https://img.shields.io/badge/Code_License-Apache_2.0-blue.svg)](LICENSE-CODE-APACHE-2.0.txt)
[![Binova Institute](https://img.shields.io/badge/By-Binova_Institute-191839.svg)](https://binovainstitute.com/financial-decision-canvas/)

> **Uji keputusan bisnis dalam 15 menit sebelum mengeluarkan puluhan juta rupiah.**
> Kerangka kerja terbuka (*open access*), aplikasi offline interaktif, dokumen PDF siap ketik, paket **AI Copilot Keuangan**, dan mesin hitung 5 gerbang yang dikembangkan oleh **[Binova Institute](https://binovainstitute.com/)** (PT Inovasi Berdampak Besar).

## Kenapa Proyek Ini Dibuka Gratis?

Banyak bisnis tetap mengalami krisis kas meskipun saldo bank terlihat tebal. Melalui riset laporan keuangan publik emiten Bursa Efek Indonesia tahun buku 2025 dan pengalaman kelas di **Binova Institute**, pola *"Jebakan Kas Semu"* (arus kas positif sesaat karena menarik piutang lama, sementara omzet turun dan usaha rugi) menjadi pemicu tersering salah langkah saat ekspansi atau tutup buku.

Kami membuka seluruh paket **Financial Decision Canvas** dan **Financial Review Canvas** secara **100% gratis dan terbuka** agar pemilik usaha, manajer, dosen, mahasiswa, hingga pengembang agen AI di Indonesia dapat menggunakannya secara luas dengan standar yang jelas.

## Isi Repositori

| Folder / File | Isi & Kegunaan | Lisensi |
| --- | --- | --- |
| `app/financial-decision-canvas.html` | Aplikasi web interaktif 100% offline (cukup klik 2x di browser) | Apache 2.0 |
| `canvas-pdf/` | Tautan resmi PDF Interaktif 10 halaman (74 field ketik), Decision Memo 1 halaman, Panduan 5 Red Flag Arus Kas, & Google Sheets 10 Tab | CC BY-SA 4.0 |
| `ai-copilot/` | Playbook Prompt, file `SKILL.md`, panduan Custom Gem/GPT, dan Knowledge Base JSON | CC BY-SA 4.0 |
| `core/engine.mjs` | Mesin hitung 5 gerbang *zero-dependency* (siap dipakai untuk CLI, aplikasi web, dan **MCP Server**) | Apache 2.0 |
| `datasets/idx-fy2025-benchmarks.json` | Dataset 4 studi kasus emiten Bursa Efek Indonesia FY2025 (NAYZ, PPGL, MIKA, MYOR) | CC BY-SA 4.0 |
| `templates/` | Template pesan WhatsApp permintaan data ke admin dan format Decision Memo 1 halaman | CC BY-SA 4.0 |

## 5 Gerbang Financial Decision Canvas

1. **Gerbang 1 (Napas Kas):** Memastikan sisa kas setelah belanja tetap cukup membiayai operasional wajib minimal 3 bulan.
2. **Gerbang 2 (Titik Impas & Ruang Aman):** Menghitung batas aman penjualan minimal 20% di atas titik impas.
3. **Gerbang 3 (Kualitas Laba Tunai):** Menyaring jebakan kas semu agar uang yang dibelanjakan benar berasal dari laba sehat, bukan sekadar penarikan piutang sementara.
4. **Gerbang 4 (Imbal Hasil & Balik Modal):** Mengukur proporsi belanja terhadap kas dan estimasi waktu balik modal.
5. **Gerbang 5 (Pintu 1 Arah vs 2 Arah):** Membedakan keputusan permanen berisiko tinggi dari eksperimen kecil yang mudah dibatalkan.

## Cara Pakai Cepat

### 1. Untuk Pemilik Usaha & Praktisi (Tanpa Coding)
1. Unduh paket lengkap PDF siap ketik & Google Sheets 10 Tab langsung di [Folder Google Drive Resmi Binova](https://drive.google.com/drive/folders/1e0umIeG0s3L2E_uMfONBsjSg8XJsBCwk) atau klik **Code -> Download ZIP** di repositori ini.
2. Buka `app/financial-decision-canvas.html` langsung di Chrome, Safari, atau Edge (berjalan 100% di perangkatmu, data keuangan tidak dikirim ke server mana pun).
3. Gunakan Decision Memo 1 halaman saat rapat manajemen atau tutup buku.

### 2. Untuk Developer & Integrasi MCP Server
```bash
node core/engine.test.mjs
```

```js
import { evaluateFinancialDecision } from "./core/engine.mjs";

const hasil = evaluateFinancialDecision({
  cashBalance: 1_000_000_000,
  monthlyFixedCost: 150_000_000,
  monthlyRevenue: 500_000_000,
  grossMarginPct: 45,
  investmentCost: 250_000_000,
  isOneWayDoor: true,
  expectedMonthlyNetLift: 25_000_000,
});

console.log(hasil.verdict, hasil.metrics);
```

## Lisensi, Atribusi Wajib & Jaminan Privasi Korporat

Repositori ini gratis dipakai untuk kebutuhan pribadi, edukasi, maupun komersial dengan ketentuan:
- **Kanvas, PDF, Prompt, Dataset:** [CC BY-SA 4.0](LICENSE-CONTENT-CC-BY-SA-4.0.txt) (wajib atribusi ke **Binova Institute** dan turunan yang dibagikan ulang ke publik wajib ikut CC BY-SA 4.0).
- **Pemakaian Internal Perusahaan 100% Privat:** Mengisi atau memodifikasi kanvas untuk kebutuhan internal perusahaan tidak pernah mewajibkan publikasi data keuangan atau dokumen internal ke publik.
- **Kode Aplikasi & Engine:** [Apache 2.0](LICENSE-CODE-APACHE-2.0.txt) (wajib mempertahankan file [NOTICE](NOTICE)).

Lihat contoh format atribusi siap salin di [ATTRIBUTION.md](ATTRIBUTION.md) dan batasan edukasi di [DISCLAIMER.md](DISCLAIMER.md).

## Butuh Pendampingan Implementasi di Perusahaan?

Kerangka kerja dan kit ini selalu gratis. Jika perusahaanmu membutuhkan sesi bedah laporan keuangan tertutup (*Boardroom Clinic*), audit SOP dan margin 1 hari, atau *6-Week Execution Sprint* bersama tim praktisi **Binova Institute**, pelajari jalur korporat kami di:
- Website resmi: [binovainstitute.com/financial-decision-canvas](https://binovainstitute.com/financial-decision-canvas/)
- Paket persetujuan direksi: [binovainstitute.com/boardroom-pack](https://binovainstitute.com/boardroom-pack/)
- Konsultasi korporat: [tally.so/r/0V8M0Q](https://tally.so/r/0V8M0Q)
- Email: `info@binovainstitute.com`
