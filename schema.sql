CREATE TABLE patients (
    patient_id text PRIMARY KEY,
    birth_year integer,
    gender text,
    city text,
    blood_type text,
    registration_date date,
    registration_date_raw text,
    insurance_type text
);

CREATE TABLE doctors (
    doctor_id text PRIMARY KEY,
    specialization text,
    schedule_days text,
    experience_years integer,
    consultation_fee_idr integer
);

CREATE TABLE appointments (
    appt_id text PRIMARY KEY,
    patient_id text REFERENCES patients,
    doctor_id text REFERENCES doctors,
    appt_date date,
    appt_date_raw text,
    appt_time time,
    complaint text,
    status text,
    fee_idr integer,
    payment_method text
);

CREATE TABLE diagnoses (
    diagnosis_id text PRIMARY KEY,
    appt_id text REFERENCES appointments,
    icd_code text,
    description text,
    severity text,
    follow_up_required boolean
);

CREATE TABLE prescriptions (
    rx_id text PRIMARY KEY,
    diagnosis_id text REFERENCES diagnoses,
    patient_id text REFERENCES patients,
    medicine_name text,
    dosage text,
    route text,
    duration_days integer,
    prescribed_date date,
    prescribed_date_raw text,
    quantity integer
);
