# The Funniest Excuse for Missing a Meeting

Entry untuk bounty Make Fun **"The Funniest Excuse for Missing a Meeting"**.

- **Slug:** `u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65`
- **Reward:** $2 (top 10)
- **Deadline:** 21 Desember 2026, 11:30 WIB
- **Entry fee:** 0 (gratis)

## Entry-nya apa

Program menulis satu kalimat bahasa Inggris (maksimal 20 kata, 1–150 karakter
UTF-8) ke `/output/entry.txt`: excuse terlucu yang benar-benar bisa diucapkan
karyawan ke bos setelah lupa total meeting penting. Kalimat terpilih memakai
gambaran panik di depan pintu lalu kabur "like a raccoon caught stealing
donuts" — self-deprecating, tanpa menyalahkan bos, punchline di akhir kalimat.

## Cara menjalankan

```bash
python3 main.py
```

Program deterministik, tanpa network. Ia membuat folder `/output` bila belum
ada, memvalidasi jumlah kata/karakter, lalu menulis kalimat entry ke
`/output/entry.txt` dan mencetaknya ke stdout.
