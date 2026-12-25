# Cutting Image Analysis System Dashboard

Aplikasi desktop Python (PySide6) untuk Raspberry Pi. Fungsinya mengendalikan sumbu X/Y/Z, lensa, pompa, dan servo UV dari satu layar sentuh atau monitor 1024×600, sambil menampilkan gambar kamera secara langsung.

![Demo Cutting Image Analysis System Dashboard](docs/demo.gif)

> Screenshot dan GIF di halaman ini direkam di PC Windows dari widget asli aplikasi. Hardware, gambar kamera, kursor, dan alamat IP adalah **simulasi**. Di Raspberry Pi, bentuk huruf bisa sedikit berbeda karena font Segoe UI biasanya tidak tersedia.

## Tentang proyek

| | |
|---|---|
| Proyek | PDU (Parama Data Unit) |
| Periode | November 2025 – Januari 2026 |

## Daftar isi

- [Tentang proyek](#tentang-proyek)
- [Fitur](#fitur)
- [Screenshot](#screenshot)
- [Hardware dan pin](#hardware-dan-pin)
- [Protokol serial](#protokol-serial)
- [Instalasi di Raspberry Pi](#instalasi-di-raspberry-pi)
- [Menjalankan](#menjalankan)
- [Struktur proyek](#struktur-proyek)
- [Membuat ulang screenshot dan GIF](#membuat-ulang-screenshot-dan-gif)
- [Keterbatasan yang diketahui](#keterbatasan-yang-diketahui)

## Fitur

| Kontrol | Cara pakai | Yang terjadi |
|---|---|---|
| Left / Right, Up / Down (X dan Y) | Tahan | Mengirim perintah gerak lewat serial, berhenti saat dilepas |
| Up / Down (Z) | Tahan | Sama, untuk sumbu Z |
| Lens + / Lens - | Tahan | Memutar motor stepper lensa (ULN2003) |
| Pump | Tahan | Pompa menyala selama ditekan, indikator jadi hijau |
| UV Lens | Klik (toggle) | Servo pindah ke 90° (ON) atau 0° (OFF) |
| Capture | Klik | Menyimpan frame kamera ke `capture/capture_YYYYMMDD_HHMMSS.jpg` |
| Shutdown | Klik, lalu konfirmasi | Membereskan hardware lalu menjalankan `sudo shutdown now` |
| Minimize / Close | Klik | Jendela tanpa bingkai; bisa digeser lewat bar judul |

Bar atas menampilkan jam dan tanggal. Bar bawah menampilkan alamat IP perangkat.

## Screenshot

| Tampilan awal | Menggerakkan sumbu |
|---|---|
| ![Tampilan awal](docs/screenshots/01-dashboard.png) | ![Gerak sumbu](docs/screenshots/02-gerak-sumbu.png) |

| Pompa aktif | UV lens aktif |
|---|---|
| ![Pompa aktif](docs/screenshots/03-pompa-aktif.png) | ![UV lens aktif](docs/screenshots/04-uv-lens-aktif.png) |

## Hardware dan pin

- Raspberry Pi dengan layar 1024×600
- Kamera yang terbaca sebagai perangkat V4L2 indeks 0 (misalnya webcam atau mikroskop USB)
- Driver stepper ULN2003 dan motor untuk lensa
- Modul servo PCA9685 (I2C) dan servo untuk UV lens
- Rangkaian driver pompa (jangan sambungkan pompa langsung ke GPIO)
- Kontroler sumbu X/Y/Z yang tersambung lewat USB serial

Nomor GPIO memakai penomoran **BCM**.

| Fungsi | GPIO (BCM) | Pin fisik |
|---|---|---|
| ULN2003 IN1 | 14 | 8 |
| ULN2003 IN2 | 15 | 10 |
| ULN2003 IN3 | 9 | 21 |
| ULN2003 IN4 | 10 | 19 |
| Pompa | 18 | 12 |
| PCA9685 SDA | 2 | 3 |
| PCA9685 SCL | 3 | 5 |

Servo UV ada di **channel 0** PCA9685, 50 Hz, pulsa 500–2500 µs. Stepper lensa digerakkan satu koil bergantian dengan jeda 2 ms per langkah.

> GPIO 14/15 juga dipakai UART, dan GPIO 9/10 dipakai SPI. Matikan **serial console** dan **SPI** supaya tidak bentrok.

## Protokol serial

Port `/dev/ttyUSB0`, 115200 baud, tiap perintah diakhiri `\n`.

| Sumbu | Mulai gerak positif | Mulai gerak negatif | Berhenti |
|---|---|---|---|
| X | `x+_on` (Right) | `x-_on` (Left) | `x_off` |
| Y | `y+_on` (Up) | `y-_on` (Down) | `y_off` |
| Z | `z+_on` (Up) | `z-_on` (Down) | `z_off` |

Firmware penerima perintah ini tidak ada di folder proyek. Kalau port serial tidak ditemukan, aplikasi tetap terbuka dan tombol sumbu tidak mengirim apa-apa.

## Instalasi di Raspberry Pi

> Langkah di bagian ini disusun dari isi kode dan **belum diuji di Raspberry Pi**.

1. Aktifkan I2C, matikan serial console dan SPI:

   ```bash
   sudo raspi-config
   ```

   Menu *Interface Options*: **I2C** aktif, **SPI** nonaktif, **Serial Port** → login shell **tidak**.

2. Pasang paket sistem:

   ```bash
   sudo apt update
   sudo apt install python3-venv python3-lgpio libxcb-cursor0
   ```

3. Beri akses serial, kamera, GPIO, dan I2C ke user, lalu login ulang:

   ```bash
   sudo usermod -aG dialout,video,gpio,i2c $USER
   ```

4. Buat environment baru. `--system-site-packages` dipakai supaya `lgpio` dari sistem terbaca:

   ```bash
   python3 -m venv --system-site-packages ~/pdu-env
   source ~/pdu-env/bin/activate
   pip install -r requirements.txt
   ```

   Folder `.venv` bawaan proyek dibuat di Windows dan **tidak bisa dipakai** di Linux.

5. Tombol Shutdown butuh `sudo shutdown` tanpa password. Kalau user Anda masih diminta password, tambahkan aturan ini lewat `sudo visudo` (ganti `namauser`):

   ```text
   namauser ALL=(root) NOPASSWD: /usr/sbin/shutdown
   ```

## Menjalankan

Jalankan dari folder proyek, karena folder `capture/` dibuat relatif terhadap folder kerja:

```bash
source ~/pdu-env/bin/activate
python main.py
```

Kalau jendela tidak bisa digeser di desktop Wayland, coba:

```bash
QT_QPA_PLATFORM=xcb python main.py
```

Konfigurasi (port serial, baud, pin pompa, sudut servo, folder capture) ada di bagian atas [`main.py`](main.py).

## Struktur proyek

```text
.
├── main.py               Program utama: UI, kamera, serial, GPIO, servo
├── ui_mainwindow.py      Hasil konversi pdu.ui (jangan diedit manual)
├── pdu.ui                Desain Qt Designer
├── ui_functions.py       Geser dan maximize jendela
├── uv_setup.py           Memasang tombol toggle UV ke layout
├── widgets/
│   └── servo_button.py   Widget toggle beranimasi
├── resources.qrc         Daftar ikon
├── resources_rc.py       Ikon yang sudah dikompilasi
├── images/               Ikon minimize dan close
├── requirements.txt
├── docs/                 Screenshot, GIF, dan skrip pembuatnya
└── Unused File/          Versi lama dan contoh, tidak dipakai main.py
```

Setelah mengubah `pdu.ui` atau ikon, buat ulang file Python-nya:

```bash
pyside6-uic pdu.ui -o ui_mainwindow.py
pyside6-rcc resources.qrc -o resources_rc.py
```

## Membuat ulang screenshot dan GIF

Bisa dijalankan di PC tanpa hardware. Kode aplikasi tidak diubah; skrip mengganti GPIO, PCA9685, serial, kamera, alamat IP, dan shutdown dengan tiruan.

```bash
pip install PySide6 opencv-python numpy pillow
python docs/tools/make_demo.py
```

### Kualitas warna GIF

GIF hanya punya 256 warna. Supaya warna antarmuka tidak bergeser, skrip memakai satu palet untuk semua frame, menyimpan warna tema persis apa adanya, membagi sisa palet untuk warna halus (tepi huruf dan gambar kamera), dan tidak memakai dithering.

Hasil rekaman terakhir, dibandingkan dengan frame asli sebelum dijadikan GIF:

| Ukuran | Nilai |
|---|---|
| Durasi, resolusi, ukuran file | 10 detik (12,5 fps), 1024×600, sekitar 1 MB |
| Warna unik di rekaman asli | sekitar 13.900 |
| 41 warna tema yang diperiksa | 100% piksel persis sama |
| Seluruh piksel yang identik | 90,4% |
| Selisih warna (ΔE) rata-rata | 0,11 |
| ΔE persentil 99,9 / maksimum | 7,6 / 22,7 |

Selisih ΔE di bawah sekitar 2 umumnya sulit dilihat mata. Selisih yang lebih besar hanya ada di sebagian kecil piksel, terutama tepi garis dan huruf. Perbandingan visualnya:

![Perbandingan warna asli dan GIF](docs/perbandingan-warna.png)

## Keterbatasan yang diketahui

- Tombol **Zeroing** dan **Go to Zero** belum terhubung ke fungsi apa pun.
- Judulnya "Cutting Image Analysis System", tetapi belum ada kode analisis gambar; yang ada tampilan kamera dan capture.
- Aplikasi gagal dibuka kalau PCA9685 tidak terbaca di I2C.
- Label status hanya berganti warna untuk pompa (teksnya tetap "Pump: On/Off"). Label UV baru menampilkan ON/OFF setelah toggle pertama kali diklik.
- Tombol Capture tidak memberi tanda bahwa foto sudah tersimpan.
