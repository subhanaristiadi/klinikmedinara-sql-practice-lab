# KLINIK MEDINARA — Data Reference

## Ringkasan
Dataset terdiri dari 5 CSV:
- `patients(1).csv`: 2,000 baris
- `doctors(1).csv`: 25 baris
- `appointments(1).csv`: 5,000 baris
- `diagnoses(1).csv`: 3,880 baris
- `prescriptions(1).csv`: 6,000 baris

Hasil pemeriksaan awal menunjukkan ID utama pada kelima tabel tidak duplikat dan foreign key yang diperiksa tidak memiliki orphan record.

## 1. patients
**Grain:** 1 baris = 1 pasien.
- `patient_id`: ID unik pasien.
- `name`: nama pasien.
- `nik_masked`: NIK yang telah dimasking; data sensitif.
- `dob`: tanggal lahir.
- `gender`: Female/Male.
- `address`: alamat; data sensitif.
- `city`: kota pasien.
- `phone`: nomor telepon; data sensitif.
- `blood_type`: golongan darah; dapat missing.
- `registration_date`: tanggal registrasi pasien.
- `insurance_type`: Mandiri, BPJS, Umum, Perusahaan.

## 2. doctors
**Grain:** 1 baris = 1 dokter.
- `doctor_id`: ID unik dokter.
- `name`: nama dokter.
- `specialization`: spesialisasi.
- `schedule_days`: hari praktik yang tercatat.
- `phone`: nomor telepon; data sensitif.
- `experience_years`: tahun pengalaman.
- `consultation_fee_idr`: tarif konsultasi tercatat dalam IDR.

Spesialisasi yang ditemukan: Penyakit Dalam, Anak, Gigi, Kulit, Umum, Kandungan, Mata, THT.

## 3. appointments
**Grain:** 1 baris = 1 appointment.
- `appt_id`: ID unik appointment.
- `patient_id`: FK ke patients.
- `doctor_id`: FK ke doctors.
- `appt_date`: tanggal appointment; format perlu dinormalisasi.
- `appt_time`: waktu appointment.
- `complaint`: keluhan pasien.
- `status`: completed, cancelled, rescheduled, no_show.
- `fee_idr`: fee yang tercatat untuk appointment.
- `payment_method`: Asuransi, BPJS, Tunai, Transfer.

**Catatan:** `fee_idr` adalah fee tercatat, bukan bukti revenue bersih/profit. Definisi revenue harus dinyatakan secara eksplisit.

## 4. diagnoses
**Grain:** 1 baris = 1 diagnosis yang terkait appointment.
- `diagnosis_id`: ID unik diagnosis.
- `appt_id`: FK ke appointments.
- `icd_code`: kode ICD yang tercatat.
- `description`: deskripsi diagnosis.
- `severity`: mild, moderate, severe.
- `follow_up_required`: boolean kebutuhan follow-up.
- `notes`: catatan klinis.

**Catatan:** satu appointment dapat memiliki diagnosis, sehingga join ke appointments dapat menggandakan appointment bila lebih dari satu diagnosis.

## 5. prescriptions
**Grain:** 1 baris = 1 item resep.
- `rx_id`: ID unik resep.
- `diagnosis_id`: FK ke diagnoses.
- `patient_id`: FK ke patients.
- `medicine_name`: nama obat.
- `dosage`: aturan/dosis tertulis.
- `route`: oral, topikal, inhaler, injeksi.
- `duration_days`: durasi dalam hari.
- `prescribed_date`: tanggal resep; format perlu dinormalisasi.
- `quantity`: jumlah yang diresepkan.

**Catatan:** satu diagnosis dapat memiliki beberapa item resep. Jangan menghitung baris prescription sebagai jumlah pasien atau jumlah kunjungan.

## Relasi
`patients 1—N appointments`
`doctors 1—N appointments`
`appointments 1—N diagnoses`
`diagnoses 1—N prescriptions`
`patients 1—N prescriptions`

## Rentang tanggal yang terdeteksi
- Patients `registration_date`: 2021-01-01 s.d. 2024-05-31.
- Appointments `appt_date`: data 2023–2024 setelah parsing format tanggal.
- Prescriptions `prescribed_date`: data 2023–2024 setelah parsing format tanggal.
Tanggal pada appointments dan prescriptions memiliki format campuran (mis. ISO dan format hari/bulan/tahun), sehingga wajib diparse dengan aturan yang konsisten dan divalidasi.

## Data-quality guidance
1. Periksa missing value sebelum analisis.
2. Parse seluruh field tanggal menjadi tipe tanggal standar.
3. Pertahankan ID sebagai string.
4. Hindari penggunaan phone/NIK/alamat untuk analisis kecuali benar-benar diperlukan.
5. Saat join appointments→diagnoses→prescriptions, gunakan DISTINCT ID atau agregasi pada grain yang tepat untuk mencegah double counting.
6. Untuk age, hitung dari `dob` terhadap tanggal referensi yang jelas; jangan memakai umur tersimpan karena tidak ada kolom umur.
7. Jangan menganggap semua appointment sebagai kunjungan selesai; filter `status='completed'` bila metrik memang mengukur layanan yang selesai.
8. Jangan menganggap `fee_idr` atau `consultation_fee_idr` sebagai pembayaran aktual/net revenue tanpa field transaksi keuangan yang mendukung.
9. Dataset cocok untuk analisis deskriptif/operasional; tidak cukup untuk menyimpulkan efektivitas terapi, outcome klinis, profitabilitas, atau causal effect.

## Pemeriksaan awal
- doctors: 25 baris, 7 kolom.
- patients: 2,000 baris, 11 kolom.
- appointments: 5,000 baris, 9 kolom.
- diagnoses: 3,880 baris, 7 kolom.
- prescriptions: 6,000 baris, 9 kolom.
- ID utama yang diperiksa tidak memiliki duplicate.
- FK appointments→patients/doctors, diagnoses→appointments, dan prescriptions→patients/diagnoses tidak menunjukkan orphan record pada pemeriksaan awal.
