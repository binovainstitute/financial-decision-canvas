# Panduan Kontribusi

Terima kasih sudah tertarik ikut mengembangkan ekosistem terbuka **Financial Decision Canvas** bersama **Binova Institute**!

## Bentuk Kontribusi yang Sangat Diterima
1. **Studi Kasus Emiten Publik Baru:** Menambahkan ringkasan laporan keuangan auditan ke `datasets/idx-fy2025-benchmarks.json` (wajib menyertakan tautan sumber resmi laporan keuangan).
2. **Peningkatan Mesin Hitung & Validasi:** Perbaikan *edge case*, penambahan unit test di `core/engine.test.mjs`, atau wrapper SDK/MCP Server.
3. **Adaptasi Industri & Terjemahan:** Contoh penerapan kanvas untuk sektor F&B, ritel, manufaktur ringan, jasa profesional, atau terjemahan bahasa Inggris.

## Alur Pull Request
1. Fork repositori ini dan buat branch baru (misalnya `feat/tambah-kasus-emiten`).
2. Pastikan unit test berjalan hijau dengan menjalankan `node core/engine.test.mjs`.
3. Ajukan Pull Request dengan penjelasan singkat konteks perubahan.

Dengan mengirimkan kontribusi, kamu setuju kontribusimu dilisensikan sesuai struktur lisensi repositori ini (**CC BY-SA 4.0** untuk konten/dataset dan **Apache 2.0** untuk kode).
