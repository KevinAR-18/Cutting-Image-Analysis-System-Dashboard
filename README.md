# Cutting Image Analysis System Dashboard

A Python (PySide6) desktop application for Raspberry Pi. It controls the X/Y/Z axes, the lens, the pump, and the UV servo from a single 1024×600 touchscreen or monitor, while showing a live camera view.

![Cutting Image Analysis System Dashboard demo](docs/demo.gif)

> The screenshots and GIF on this page were recorded on a Windows PC from the application's real widgets. The hardware, camera image, cursor, and IP address are **simulated**. On a Raspberry Pi, text may look slightly different because the Segoe UI font is usually not available.

## About the project

| | |
|---|---|
| Project | PDU (Parama Data Unit) |
| Period | November 2025 – January 2026 |

## Table of contents

- [About the project](#about-the-project)
- [Features](#features)
- [Screenshots](#screenshots)
- [Hardware and pinout](#hardware-and-pinout)
- [Serial protocol](#serial-protocol)
- [Installation on Raspberry Pi](#installation-on-raspberry-pi)
- [Running the app](#running-the-app)
- [Project structure](#project-structure)
- [Known limitations](#known-limitations)

## Features

| Control | Action | Result |
|---|---|---|
| Left / Right, Up / Down (X and Y) | Hold | Sends a move command over serial, stops on release |
| Up / Down (Z) | Hold | Same, for the Z axis |
| Lens + / Lens - | Hold | Turns the lens stepper motor (ULN2003) |
| Pump | Hold | Pump runs while pressed, indicator turns green |
| UV Lens | Click (toggle) | Servo moves to 90° (ON) or 0° (OFF) |
| Capture | Click | Saves the camera frame to `capture/capture_YYYYMMDD_HHMMSS.jpg` |
| Shutdown | Click, then confirm | Cleans up the hardware, then runs `sudo shutdown now` |
| Minimize / Close | Click | Frameless window; drag it by the title bar |

The top bar shows the time and date. The bottom bar shows the device's IP address. The confirmation dialog for Shutdown is in Indonesian.

## Screenshots

| Start screen | Moving an axis |
|---|---|
| ![Start screen](docs/screenshots/01-dashboard.png) | ![Moving an axis](docs/screenshots/02-gerak-sumbu.png) |

| Pump active | UV lens active |
|---|---|
| ![Pump active](docs/screenshots/03-pompa-aktif.png) | ![UV lens active](docs/screenshots/04-uv-lens-aktif.png) |

## Hardware and pinout

- Raspberry Pi with a 1024×600 display
- A camera exposed as V4L2 device index 0 (for example a USB webcam or USB microscope)
- ULN2003 stepper driver and motor for the lens
- PCA9685 servo module (I2C) and a servo for the UV lens
- Pump driver circuit (do not connect the pump directly to a GPIO pin)
- X/Y/Z axis controller connected over USB serial

GPIO numbers use **BCM** numbering.

| Function | GPIO (BCM) | Physical pin |
|---|---|---|
| ULN2003 IN1 | 14 | 8 |
| ULN2003 IN2 | 15 | 10 |
| ULN2003 IN3 | 9 | 21 |
| ULN2003 IN4 | 10 | 19 |
| Pump | 18 | 12 |
| PCA9685 SDA | 2 | 3 |
| PCA9685 SCL | 3 | 5 |

The UV servo is on PCA9685 **channel 0**, 50 Hz, 500–2500 µs pulse. The lens stepper energizes one coil at a time with a 2 ms delay per step.

> GPIO 14/15 are also used by UART, and GPIO 9/10 by SPI. Disable the **serial console** and **SPI** to avoid conflicts.

## Serial protocol

Port `/dev/ttyUSB0`, 115200 baud, every command ends with `\n`.

| Axis | Start positive move | Start negative move | Stop |
|---|---|---|---|
| X | `x+_on` (Right) | `x-_on` (Left) | `x_off` |
| Y | `y+_on` (Up) | `y-_on` (Down) | `y_off` |
| Z | `z+_on` (Up) | `z-_on` (Down) | `z_off` |

The firmware that receives these commands is not part of this repository. If the serial port is not found, the app still opens and the axis buttons send nothing.

## Installation on Raspberry Pi

> These steps were derived from the source code and **have not been tested on a Raspberry Pi**.

1. Enable I2C, and disable the serial console and SPI:

   ```bash
   sudo raspi-config
   ```

   In *Interface Options*: **I2C** enabled, **SPI** disabled, **Serial Port** → login shell **No**.

2. Install the system packages:

   ```bash
   sudo apt update
   sudo apt install python3-venv python3-lgpio libxcb-cursor0
   ```

3. Give your user access to serial, camera, GPIO, and I2C, then log in again:

   ```bash
   sudo usermod -aG dialout,video,gpio,i2c $USER
   ```

4. Create a new environment. `--system-site-packages` makes the system's `lgpio` visible:

   ```bash
   python3 -m venv --system-site-packages ~/pdu-env
   source ~/pdu-env/bin/activate
   pip install -r requirements.txt
   ```

5. The Shutdown button needs `sudo shutdown` without a password. If your user is still asked for one, add this rule with `sudo visudo` (replace `username`):

   ```text
   username ALL=(root) NOPASSWD: /usr/sbin/shutdown
   ```

## Running the app

Run it from the project folder, because the `capture/` folder is created relative to the working directory:

```bash
source ~/pdu-env/bin/activate
python main.py
```

If the window cannot be dragged on a Wayland desktop, try:

```bash
QT_QPA_PLATFORM=xcb python main.py
```

The configuration (serial port, baud rate, pump pin, servo angles, capture folder) is at the top of [`main.py`](main.py).

## Project structure

```text
.
├── main.py               Main program: UI, camera, serial, GPIO, servo
├── ui_mainwindow.py      Generated from pdu.ui (do not edit by hand)
├── pdu.ui                Qt Designer layout
├── ui_functions.py       Window dragging and maximize
├── uv_setup.py           Adds the UV toggle button to the layout
├── widgets/
│   └── servo_button.py   Animated toggle widget
├── resources.qrc         Icon list
├── resources_rc.py       Compiled icons
├── images/               Minimize and close icons
├── requirements.txt
├── docs/                 Screenshots and GIF
└── Unused File/          Older versions and samples, not used by main.py
```

After changing `pdu.ui` or the icons, regenerate the Python files:

```bash
pyside6-uic pdu.ui -o ui_mainwindow.py
pyside6-rcc resources.qrc -o resources_rc.py
```

## Known limitations

- The **Zeroing** and **Go to Zero** buttons are not connected to any function yet.
- The title says "Cutting Image Analysis System", but there is no image analysis code yet; the app provides a camera view and capture only.
- The app fails to start if the PCA9685 is not detected on I2C.
- The pump status label only changes color (its text stays "Pump: On/Off"). The UV label shows ON/OFF only after the toggle has been clicked once.
- The Capture button gives no feedback that the photo was saved.
