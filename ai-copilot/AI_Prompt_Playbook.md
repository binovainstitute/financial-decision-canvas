# Binova AI Prompt Playbook: Smart Financial Decision Kit (FDC + FRC 2027)

Kumpulan **7 prompt siap salin-tempel** untuk **Gemini, ChatGPT, Claude, dan DeepSeek**. Dirancang khusus agar pemilik bisnis dan tim keuangan bisa berdiskusi langsung dengan AI memakai standar **5 Gerbang FDC** dan **Bonus FRC** dari Binova Institute.

> **Tips Privasi Cepat:** Sebelum menempel data atau mengunggah file PDF/Excel laporan keuangan ke AI publik, hapus/samarkan nama bank spesifik, nomor rekening, NPWP, dan nama pribadi klien/karyawan (cukup pakai kode seperti "Klien A", "Supplier B", dan angka dalam Juta/Miliar Rp).

## Prompt 1: Mode Estimasi Cepat 5 Menit (Tanpa Neraca Lengkap)
*Cocok untuk founder/UKM yang belum punya laporan Neraca lengkap dan ingin uji cepat 1 keputusan hari ini.*

```text
Berperanlah sebagai CFO advisor berbasis kerangka Binova Financial Decision Canvas (FDC). Saya belum punya Neraca lengkap, jadi gunakan Mode Estimasi Cepat (5 Angka Dasar).

Ini data bisnis dan keputusan yang ingin saya uji:
1. Keputusan bisnis: [contoh: Beli mesin baru / Buka cabang ke-2 / Terima PO termin 60 hari]
2. Total dana riil dibutuhkan (termasuk biaya tersembunyi & modal kerja awal): Rp [isi angka]
3. Saldo kas aman bisnis saat ini: Rp [isi angka]
4. Rata-rata omzet per bulan: Rp [isi angka] | Perkiraan Margin Kotor (GPM): [isi %]
5. Biaya tetap rutin per bulan (gaji, sewa, listrik, cicilan): Rp [isi angka]
6. Jenis keputusan: [Pintu 1 Arah (sulit dibatalkan) / Pintu 2 Arah (bisa disewa/pilot kecil)]

Tugasmu:
1. Hitung Titik Impas (BEP/bulan), Margin of Safety (%), dan sisa napas kas (dalam bulan) setelah dana keputusan keluar.
2. Beri penilaian tajam (AMAN / WASPADA / KRITIS) untuk napas kas, BEP, dan risiko pintu keluar.
3. Berikan 1 vonis tegas: SETUJU JALAN, UJI COBA KECIL, UBAH STRUKTUR, atau TUNDA / TOLAK.
4. Jika belum layak jalan penuh, usulkan 2 cara mengubah keputusan ini menjadi Pintu 2 Arah yang lebih hemat kas, lengkap dengan 1 batas cut-loss terukur.
```

## Prompt 2: Audit Penuh 5 Gerbang FDC (Keputusan Strategis / CapEx / Utang)
*Cocok untuk perusahaan menengah-besar dengan data Laba Rugi, Arus Kas, dan Neraca.*

```text
Bertindaklah sebagai CFO senior menggunakan kerangka 5 Gerbang Binova Financial Decision Canvas (FDC). Jangan bersikap terlalu ramah; uji keputusan saya secara ketat dan objektif.

ZONA 0 - KEPUTUSAN:
- Rencana: [isi keputusan]
- CapEx / Nilai Awal: Rp [angka] | Biaya Tersembunyi & Modal Kerja: Rp [angka]
- Sumber Pendanaan: [Kas Internal / Utang Bank / Leasing / Investor]
- Jenis Pintu: [Pintu 1 Arah / Pintu 2 Arah]

DATA KEUANGAN TERAKHIR (Periode: [isi periode]):
- Omzet: Rp [angka] (Periode lalu: Rp [angka])
- HPP: Rp [angka] | OPEX (Biaya Tetap/Usaha): Rp [angka]
- Laba Usaha (EBIT): Rp [angka] | Beban Bunga: Rp [angka] | Laba Bersih: Rp [angka]
- Arus Kas Operasi (OCF): Rp [angka]
- Kas & Setara Kas: Rp [angka] | Piutang: Rp [angka] | Persediaan: Rp [angka] | Utang Usaha: Rp [angka]
- Utang Lancar: Rp [angka] | Total Utang Berbunga: Rp [angka] | Total Ekuitas: Rp [angka]
- Biaya Modal / Bunga Acuan (WACC): [misal 12%]

Tugasmu:
1. Hitung metrik wajib di tiap gerbang: G1 (DSO, DIO, DPO, CCC, Quick Ratio), G2 (GPM, BEP, Margin of Safety), G3 (NPM, Quality of Income = OCF/Laba, Disiplin OPEX), G4 (ROE & Spread terhadap WACC), G5 (DER Berbunga & Interest Coverage Ratio).
2. Tampilkan Tabel Skor 5 Gerbang (AMAN / WASPADA / KRITIS).
3. Kunci 1 Vonis Final (SETUJU JALAN / UJI COBA KECIL / UBAH STRUKTUR / TUNDA / TOLAK) dan jelaskan gerbang mana yang jadi penentu utama.
4. Susun 3 syarat wajib sebelum eksekusi dalam 30 hari ke depan.
```

## Prompt 3: Rontgen Tutup Buku Bonus FRC (Common-Size, Profit-to-Cash & DuPont)
*Cocok dipakai saat evaluasi kuartalan atau tutup buku akhir tahun sebelum menyusun anggaran tahun depan.*

```text
Lakukan rontgen keuangan tutup buku menggunakan kerangka Binova Financial Review Canvas (FRC) untuk data bisnis saya berikut:

- Periode Pembanding (Tahun Lalu): Omzet Rp [X], HPP Rp [X], OPEX Rp [X], Laba Bersih Rp [X], OCF Rp [X], Total Aset Rp [X], Ekuitas Rp [X].
- Periode Berjalan (Tahun Ini): Omzet Rp [Y], HPP Rp [Y], OPEX Rp [Y], Laba Bersih Rp [Y], OCF Rp [Y], Piutang Rp [Y], Kas Rp [Y], Utang Berbunga Rp [Y], Total Aset Rp [Y], Ekuitas Rp [Y].

Tolong sajikan analisis dalam 4 bagian ringkas:
1. Common-Size & Deteksi Kebocoran: Hitung perubahan porsi HPP% dan OPEX% terhadap omzet dalam rupiah maupun persentase. Di pos mana uang paling banyak bocor?
2. Jembatan Laba ke Kas: Hitung Quality of Income (OCF / Laba Bersih). Jika OCF jauh lebih kecil dari laba, lacak apakah tertahan di piutang/stok. Jika OCF positif padahal bisnis rugi (seperti kasus jebakan kas semu NAYZ), beri peringatan keras.
3. Bedah DuPont 3-Faktor (ROE = NPM x Asset Turnover x Leverage): Faktor mana yang menarik turun ROE saya?
4. Kotak Handoff ke FDC: Ringkas 4 angka baseline (Kas Aman, GPM%, DSO, dan Ruang Utang) untuk menguji rencana ekspansi tahun depan.
```

## Prompt 4: Detektor Jebakan Kas Semu (Ala Kasus NAYZ)
*Pakai prompt ini saat saldo rekening terasa cukup banyak, tetapi penjualan sedang melambat atau margin menipis.*

```text
Saya merasa saldo kas bisnis saya cukup aman untuk mulai ekspansi/belanja aset baru, tapi saya takut terkena "Jebakan Kas Semu" (seperti kasus publik NAYZ di mana OCF positif Rp12,2M dari penarikan piutang, padahal omzet turun -31,9% dan rugi bersih -Rp4,29M).

Ini kondisi saya 6 bulan terakhir:
- Tren omzet 6 bulan terakhir: [naik / datar / turun ...%]
- Perkiraan laba/rugi bersih berjalan: Rp [angka]
- Saldo kas masuk operasional: Rp [angka]
- Asal kas masuk terbesar bulan ini: [penjualan rutin / penagihan piutang lama / jual stok lama / DP proyek / pinjaman]
- Rencana pengeluaran besar: Rp [angka] untuk [tujuan]

Audit secara jujur: apakah kas saya benar-benar "kas hasil mesin laba" atau "kas sekali jalan"? Jika semu, berapa batas aman maksimal yang boleh saya belanjakan bulan ini?
```

## Prompt 5: Simulator Stress-Test & Rekayasa "Ubah Struktur" (Pintu 1 Arah -> Pintu 2 Arah)
*Pakai prompt ini ketika hasil FDC awalnya WASPADA atau KRITIS, lalu kamu ingin mencari jalan tengah yang aman.*

```text
Keputusan bisnis saya ([isi rencana & nilai Rp]) baru saja mendapat status [UBAH STRUKTUR / TUNDA] di Binova FDC karena masalah di [sebutkan gerbang yg merah/kuning, misal DSO panjang / kas tipis / BEP terlalu tinggi].

Lakukan simulasi 3 skenario stress-test (Pesimis: omzet -25%, Moderat: sesuai target, Optimis: +15%) dan bantu saya merekayasa ulang strukturnya:
1. Bagaimana cara memecah belanja Pintu 1 Arah ini menjadi eksperimen Pintu 2 Arah berbiaya maksimal 20% dari rencana awal?
2. Berapa syarat DP dari pelanggan atau perpanjangan termin supplier (DPO) yang dibutuhkan agar arus kas 120 hari tidak pernah minus?
3. Tentukan 3 KPI gerbang (Go/No-Go metrics) dalam 60 hari pertama: jika tercapai lanjut, jika gagal langsung stop (cut-loss).
```

## Prompt 6: Sparring Partner Rapat Direksi / Presentasi Bank & Investor
*Pakai prompt ini sebelum rapat penting agar kamu siap menghadapi pertanyaan paling pedas.*

```text
Saya akan mempresentasikan keputusan [isi keputusan, nilai Rp] kepada [Partner Bisnis / Direksi / Bank / Investor] menggunakan data FDC berikut: [tempel hasil FDC kamu].

Berperanlah sebagai anggota komite investasi/kredit yang sangat skeptis.
1. Berikan 5 pertanyaan paling tajam dan menohok yang kemungkinan besar akan mereka tanyakan tentang arus kas, BEP, atau risiko gagal bayar.
2. Setelah saya menjawab (atau langsung sekarang), bantu susun jawaban berbasis angka yang tenang, jujur, dan meyakinkan, lengkap dengan rencana mitigasi cut-loss.
```

## Prompt 7: Ekstrak Laporan Keuangan (Upload PDF / Excel / Foto -> Tabel FDC)
*Pakai prompt ini saat kamu mengunggah file Laba Rugi, Neraca, atau Arus Kas langsung ke chat AI.*

```text
Saya mengunggah laporan keuangan bisnis saya (sudah disamarkan identitas sensitifnya). Tolong ekstrak angka-angka berikut ke dalam tabel rapi yang siap disalin ke Binova Financial Decision Canvas (FDC) dan Bonus FRC:
1. Penjualan Bersih (Periode Lalu & Periode Ini)
2. HPP / Beban Pokok Penjualan & Laba Kotor (serta GPM%)
3. Beban Usaha / OPEX & Laba Usaha (EBIT)
4. Beban Bunga & Laba/Rugi Bersih (serta NPM%)
5. Arus Kas Operasi (OCF) & Belanja Modal (CapEx)
6. Kas & Setara Kas, Piutang Usaha, Persediaan, Utang Usaha, Utang Lancar, Utang Berbunga, Total Aset, dan Total Ekuitas.

Jika ada pos yang tidak tersedia di dokumen, tulis "TIDAK TERSEDIA" (jangan menebak). Setelah ekstraksi selesai, tanyakan keputusan bisnis apa yang ingin saya uji memakai data ini.
```
