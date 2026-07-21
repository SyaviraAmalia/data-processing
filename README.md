# Data Processing

Proyek ETL (Extract, Transform, Load) sederhana berbasis Python untuk melakukan scraping data produk dari sumber web, membersihkan/mentransformasi datanya, lalu menyimpannya ke file CSV. Proyek ini juga menyediakan opsi untuk memuat data ke PostgreSQL dan Google Sheets.

## Fitur

- **Extract** — mengambil data mentah melalui scraping (`utils/extract.py`)
- **Transform** — membersihkan dan menstrukturkan data hasil scraping (`utils/transform.py`)
- **Load** — menyimpan data hasil transformasi ke `products.csv` (`utils/load.py`)
- Dukungan opsional untuk memuat data ke PostgreSQL dan Google Sheets (saat ini dinonaktifkan/di-*comment*)
- Unit test dan pengukuran test coverage menggunakan `pytest`

## Struktur Proyek

```
data-processing/
├── main.py              # Entry point, menjalankan pipeline ETL
├── products.csv          # Output data hasil ETL
├── requirements.txt       # Daftar dependency
├── submission.txt         # Catatan perintah & link Google Sheets
├── utils/                 # Modul extract, transform, load
└── tests/                 # Unit test
```

## Instalasi

1. Clone repository:
   ```bash
   git clone https://github.com/SyaviraAmalia/data-processing.git
   cd data-processing
   ```

2. (Opsional) buat virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. Install dependency:
   ```bash
   pip install -r requirements.txt
   ```

## Cara Menjalankan

Jalankan pipeline ETL secara penuh:

```bash
python main.py
```

Proses ini akan menjalankan tahap **Extract → Transform → Load**, dan menyimpan hasilnya ke `products.csv`.

## Testing

Menjalankan unit test:

```bash
python -m pytest tests
```

Menjalankan test dengan coverage report:

```bash
coverage run -m pytest tests
coverage report
```

## Dependency Utama

- `pandas` — manipulasi dan transformasi data
- `requests` & `beautifulsoup4` — scraping data dari web
- `sqlalchemy` & `psycopg2-binary` — koneksi ke PostgreSQL (opsional)
- `google-api-python-client` & `google-auth` — integrasi Google Sheets (opsional)
- `python-crontab` — penjadwalan job otomatis
- `pytest-cov` — pengukuran test coverage

## Output

Hasil akhir proses ETL disimpan pada `products.csv`. Data juga tersedia pada Google Sheets berikut:
[Lihat Google Sheets](https://docs.google.com/spreadsheets/d/1uNWMiN1vQajpH2MpgWj4R2ly_QKefEcg/edit?usp=drive_link)

## Lisensi

Belum ditentukan.
