# KLINIK MEDINARA — Business Questions

## A. Executive & KPI
1. Berapa total pasien terdaftar dan bagaimana distribusinya menurut kota, gender, dan jenis asuransi?
2. Berapa total appointment dan berapa yang completed, cancelled, rescheduled, serta no_show?
3. Berapa completion rate, cancellation rate, reschedule rate, dan no-show rate?
4. Bagaimana tren jumlah appointment dan completed visits per bulan?
5. Bagaimana tren fee tercatat per bulan? Jelaskan bahwa fee bukan otomatis revenue bersih.

## B. Operasional Appointment
6. Hari dan jam apa yang memiliki volume appointment tertinggi?
7. Hari/jam mana yang memiliki no-show atau cancellation rate tertinggi?
8. Bagaimana status appointment berbeda menurut metode pembayaran?
9. Bagaimana pola appointment menurut kota pasien?
10. Dokter mana yang menangani appointment terbanyak dan bagaimana komposisi statusnya?
11. Spesialisasi mana yang memiliki volume kunjungan tertinggi?
12. Apakah ada dokter/spesialisasi dengan fee rata-rata yang berbeda secara material?
13. Bagaimana pola appointment berdasarkan complaint yang paling sering muncul?
14. Apakah terdapat perubahan pola appointment dari 2023 ke 2024?

## C. Pasien
15. Kota mana yang menyumbang pasien dan kunjungan terbanyak?
16. Bagaimana distribusi pasien berdasarkan insurance_type?
17. Bagaimana distribusi pasien berdasarkan gender dan kelompok umur yang dihitung dari DOB?
18. Berapa proporsi pasien yang memiliki lebih dari satu appointment?
19. Siapa/kelompok pasien yang paling sering berkunjung? Gunakan agregasi patient_id dan hindari mengekspos identitas pribadi tanpa kebutuhan analisis.
20. Bagaimana pola kunjungan pasien baru berdasarkan registration_date dibandingkan periode appointment?
21. Apakah terdapat perbedaan frekuensi kunjungan berdasarkan insurance_type atau kota?

## D. Diagnosis
22. Apa diagnosis/ICD code yang paling sering muncul?
23. Bagaimana distribusi diagnosis menurut severity?
24. Diagnosis apa yang paling sering membutuhkan follow-up?
25. Bagaimana follow-up rate menurut diagnosis dan severity?
26. Bagaimana diagnosis berbeda menurut spesialisasi dokter?
27. Bagaimana tren diagnosis utama dari waktu ke waktu?
28. Apakah diagnosis tertentu memiliki pola appointment/status yang berbeda?

## E. Resep & Pengobatan
29. Obat apa yang paling sering diresepkan berdasarkan jumlah prescription rows dan total quantity?
30. Bagaimana distribusi resep menurut route?
31. Bagaimana durasi terapi (`duration_days`) tersebar menurut obat atau route?
32. Diagnosis apa yang paling banyak menghasilkan resep?
33. Berapa rata-rata jumlah item resep per diagnosis/appointment?
34. Apakah terdapat obat dengan quantity atau duration_days yang menjadi outlier?
35. Bagaimana pola resep menurut severity atau follow-up_required?
36. Apakah pola resep berubah antarperiode?

## F. Dokter & Spesialisasi
37. Bagaimana distribusi dokter menurut spesialisasi dan pengalaman?
38. Apakah dokter dengan pengalaman lebih tinggi memiliki volume appointment atau fee yang berbeda?
39. Dokter mana yang memiliki completed visits terbanyak?
40. Bagaimana mix pasien/diagnosis per spesialisasi?
41. Apakah distribusi beban appointment antar dokter terlihat timpang?
42. Bagaimana schedule_days dokter dibandingkan dengan pola appointment aktual? Jangan menyimpulkan utilisasi tanpa definisi kapasitas yang valid.

## G. Revenue/Financial Proxy
43. Berapa total fee tercatat dari appointment completed?
44. Bagaimana fee tercatat menurut dokter, spesialisasi, kota, dan metode pembayaran?
45. Bagaimana average fee per completed appointment?
46. Apakah metode pembayaran tertentu memiliki pola fee yang berbeda?
47. Bagaimana kontribusi fee tercatat bulanan?
48. Identifikasi segmen dengan volume tinggi tetapi fee rata-rata relatif rendah, tanpa menyebutnya sebagai profitabilitas.

## H. Data Quality & Governance
49. Apakah seluruh foreign key appointment, diagnosis, dan prescription dapat di-join tanpa orphan record?
50. Apakah ada duplicate ID?
51. Berapa missing value per kolom penting?
52. Apakah format tanggal konsisten dan dapat diparse?
53. Apakah ada nilai tidak wajar pada fee, quantity, duration_days, atau experience_years?
54. Apakah ada perbedaan antara tanggal appointment, diagnosis, dan prescribed_date yang perlu diperhatikan?
55. Apa keterbatasan dataset yang harus diketahui sebelum KPI dipakai untuk keputusan bisnis?

## Prinsip
Untuk setiap pertanyaan, nyatakan periode, grain, denominator, filter status, dan caveat yang relevan. Gunakan COUNT DISTINCT saat join berpotensi menggandakan transaksi.
