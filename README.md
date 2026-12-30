# Automated Inventory & Smart Shelf System
Proyek UAS IoT for Business (ED625338), Opsi 2. Seluruh data adalah data simulasi.

## Alur
ESP32 + HX711 (Wokwi) -> HTTPS -> Apps Script -> Google Sheets -> Looker Studio -> Alert Telegram

## Isi
- `index.html`: prototipe dashboard web (data batch November 2026)
- `data/`: log sensor dummy dan data master SKU
- `src/generate_data.py`: pembuat data dummy (`python src/generate_data.py`)
- `apps_script/Code.gs`: penerima data dan alert
- `wokwi/`: simulasi sensor

## Menjalankan
1. Buat Google Sheets berisi tab `Log`, `Master` (impor dari `data/`) dan `Stok_Terkini` (rumus di Lampiran A laporan).
2. Extensions > Apps Script, tempel `Code.gs`, isi Script Properties, lalu Deploy sebagai Web app (Execute as: Me, access: Anyone).
3. Di wokwi.com buat proyek ESP32, salin isi folder `wokwi/`, isi URL dan token, lalu jalankan.
4. Hubungkan Looker Studio ke tab `Stok_Terkini` dan `Log`.
