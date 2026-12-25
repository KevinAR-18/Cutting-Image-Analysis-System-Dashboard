"""Buat screenshot dan GIF demo "Cutting Image Analysis System Dashboard" di PC tanpa hardware Raspberry Pi.

GPIO, PCA9685, serial, kamera, alamat IP, dan shutdown diganti tiruan di dalam
proses ini saja; kode aplikasi tidak diubah. Yang direkam adalah widget asli
dari main.py. Gambar kamera dan kursor adalah simulasi.

Pakai (dari folder proyek):
    python docs/tools/make_demo.py
"""
import argparse
import os
import re
import sys
import tempfile
import types
from pathlib import Path

os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "0"
os.environ["QT_SCALE_FACTOR"] = "1"
sys.dont_write_bytecode = True

import cv2
import numpy as np
from PIL import Image, ImageDraw

FRAME_MS = 80          # 12,5 fps
TOTAL_FRAMES = 125     # 125 x 80 ms = 10 detik
BACKDROP = (13, 13, 26)  # warna di balik sudut jendela yang membulat


# ---------------------------------------------------------------- hardware tiruan
class Pin:
    def __init__(self, *args, **kwargs):
        self.value = 0

    def on(self):
        self.value = 1

    def off(self):
        self.value = 0


class FakePCA9685:
    def __init__(self, i2c):
        self.frequency = 0
        self.channels = [types.SimpleNamespace(duty_cycle=0) for _ in range(16)]

    def deinit(self):
        pass


class Sim:
    """Keadaan 'dunia nyata' yang menentukan gambar kamera simulasi."""

    def __init__(self):
        self.x = self.y = 0.0
        self.zoom = 1.0
        self.blur = 2.4
        self.moving = set()
        self.window = None
        self.commands = []
        self.scene = self._make_scene()

    def command(self, text):
        self.commands.append(text)
        if text.endswith("_on"):
            self.moving.add(text[:-3])
        else:
            axis = text[0]
            self.moving = {m for m in self.moving if m[0] != axis}

    def step(self):
        for move in self.moving:
            sign = 1 if move[1] == "+" else -1
            if move[0] == "x":
                self.x += 7 * sign
            elif move[0] == "y":
                self.y -= 7 * sign
            else:
                self.zoom = min(1.5, max(0.7, self.zoom + 0.018 * sign))
        if self.window is not None and self.window.uln_running:
            direction = 1 if self.window.ui.btn_lens_plus.isDown() else -1
            self.blur = max(0.0, self.blur - 0.24 * direction)

    @staticmethod
    def _make_scene():
        img = np.full((960, 1280, 3), (52, 46, 44), np.uint8)  # BGR
        for gx in range(0, 1280, 64):
            cv2.line(img, (gx, 0), (gx, 959), (70, 62, 60), 1)
        for gy in range(0, 960, 64):
            cv2.line(img, (0, gy), (1279, gy), (70, 62, 60), 1)
        cv2.rectangle(img, (390, 300), (890, 660), (150, 176, 196), -1)
        cv2.rectangle(img, (390, 300), (890, 660), (96, 112, 128), 4, cv2.LINE_AA)
        for i, gx in enumerate(range(470, 851, 95)):
            cv2.line(img, (gx, 325), (gx - 30, 635), (70, 80, 150), 3 + i % 2, cv2.LINE_AA)
        cv2.circle(img, (640, 480), 62, (120, 142, 164), -1, cv2.LINE_AA)
        cv2.circle(img, (640, 480), 62, (82, 96, 112), 3, cv2.LINE_AA)
        cv2.drawMarker(img, (640, 480), (60, 70, 90), cv2.MARKER_CROSS, 40, 2, cv2.LINE_AA)
        return img

    def render(self):
        w, h = int(640 / self.zoom), int(480 / self.zoom)
        cx = min(1280 - w / 2, max(w / 2, 640 + self.x))
        cy = min(960 - h / 2, max(h / 2, 480 + self.y))
        crop = cv2.getRectSubPix(self.scene, (w, h), (cx, cy))
        view = cv2.resize(crop, (640, 480), interpolation=cv2.INTER_AREA)
        if self.blur > 0.05:
            view = cv2.GaussianBlur(view, (0, 0), self.blur)
        uv_on = (self.window is not None
                 and self.window.pca.channels[0].duty_cycle > 3000)
        if uv_on:
            view = np.clip(view * np.array([1.35, 0.62, 0.95]) + (28, 0, 12),
                           0, 255).astype(np.uint8)
        cv2.putText(view, "SIMULASI KAMERA", (16, 462), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (220, 220, 220), 1, cv2.LINE_AA)
        return view


SIM = Sim()


class FakeCapture:
    def __init__(self, *args):
        pass

    def isOpened(self):
        return True

    def read(self):
        return True, SIM.render()

    def release(self):
        pass


class FakeSerial:
    def __init__(self, *args, **kwargs):
        self.is_open = True

    def write(self, data):
        SIM.command(data.decode().strip())

    def close(self):
        self.is_open = False


def install_fakes():
    def module(name, **attrs):
        mod = types.ModuleType(name)
        mod.__dict__.update(attrs)
        sys.modules[name] = mod

    module("gpiozero", OutputDevice=Pin, LED=Pin)
    module("board", SCL=3, SDA=2)
    module("busio", I2C=lambda *a, **k: object())
    module("adafruit_pca9685", PCA9685=FakePCA9685)
    module("serial", Serial=FakeSerial)
    cv2.VideoCapture = FakeCapture
    os.system = lambda command: 0  # jangan pernah mematikan PC ini


# ---------------------------------------------------------------- perekaman
def record(root):
    install_fakes()
    sys.path.insert(0, str(root))
    os.chdir(tempfile.mkdtemp(prefix="pdu-demo-"))  # hasil Capture masuk ke sini

    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtGui import QImage
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication

    import main

    main.MainWindow.get_ip_address = lambda self: "192.168.1.100"

    class DemoWindow(main.MainWindow):
        def show(self):
            self.setAttribute(Qt.WA_DontShowOnScreen, True)
            super().show()

    app = QApplication.instance() or QApplication(sys.argv[:1])
    window = DemoWindow()
    SIM.window = window
    window.date_helper.update_time(window.ui.clockInfo)
    ui = window.ui
    QTest.qWait(400)

    def grab():
        image = window.grab().toImage().convertToFormat(QImage.Format_RGBA8888)
        data = np.frombuffer(image.constBits(), np.uint8)
        data = data.reshape(image.height(), image.bytesPerLine() // 4, 4)
        return Image.fromarray(data[:, : image.width()].copy(), "RGBA")

    def centre(widget):
        p = widget.mapTo(window, QPoint(widget.width() // 2, widget.height() // 2))
        return np.array([p.x(), p.y()], float)

    # (frame mulai tekan, frame lepas, tombol, nama screenshot, frame screenshot)
    actions = [
        (10, 22, ui.btn_axis_x_plus, "02-gerak-sumbu", 18),
        (28, 37, ui.btn_axis_y_plus, None, None),
        (43, 51, ui.btn_axis_z_plus, None, None),
        (57, 68, ui.btn_lens_plus, None, None),
        (74, 87, ui.btn_pump, "03-pompa-aktif", 82),
        (94, 96, window.uv_button, "04-uv-lens-aktif", 103),
        (108, 111, ui.btn_capture, None, None),
        (117, 119, window.uv_button, None, None),
    ]
    presses = {a[0]: a[2] for a in actions}
    releases = {a[1]: a[2] for a in actions}
    shots = {a[4]: a[3] for a in actions if a[3]}
    shots[5] = "01-dashboard"

    keys = [(0, np.array([560.0, 330.0]))]
    for start, end, widget, _, _ in actions:
        target = centre(widget) + (8, 6)
        keys += [(start - 1, target), (end + 1, target)]
    keys.append((TOTAL_FRAMES, np.array([560.0, 330.0])))

    def cursor_at(i):
        for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
            if f0 <= i <= f1:
                t = 0 if f1 == f0 else (i - f0) / (f1 - f0)
                t = t * t * (3 - 2 * t)
                return p0 + (p1 - p0) * t
        return keys[-1][1]

    def draw_cursor(image, pos):
        x, y = pos
        shape = [(0, 0), (0, 19), (5, 15), (8, 22), (12, 20), (9, 14), (15, 14)]
        ImageDraw.Draw(image).polygon([(x + a, y + b) for a, b in shape],
                                      fill=(255, 255, 255), outline=(20, 20, 20))

    frames, screenshots = [], {}
    for i in range(TOTAL_FRAMES):
        if i in presses:
            QTest.mousePress(presses[i], Qt.LeftButton)
        if i in releases:
            QTest.mouseRelease(releases[i], Qt.LeftButton)
        QTest.qWait(FRAME_MS)
        SIM.step()
        window.update_camera_frame()
        app.processEvents()
        shot = grab()
        if i in shots:
            screenshots[shots[i]] = shot
        flat = Image.new("RGBA", shot.size, BACKDROP + (255,))
        flat.alpha_composite(shot)
        flat = flat.convert("RGB")
        draw_cursor(flat, cursor_at(i))
        frames.append(np.asarray(flat))

    window.close()
    return np.stack(frames), screenshots


# ---------------------------------------------------------------- palet & GIF
def theme_colours(root):
    text = "".join((root / name).read_text(encoding="utf-8")
                   for name in ("ui_mainwindow.py", "widgets/servo_button.py"))
    found = sorted({m.upper() for m in re.findall(r"#([0-9A-Fa-f]{6})\b", text)})
    return np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in found])


def pack(a):
    a = a.astype(np.uint32)
    return (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]


def unpack(codes):
    return np.stack([(codes >> 16) & 255, (codes >> 8) & 255, codes & 255], -1)


def nearest(colours, palette):
    index = np.empty(len(colours), np.uint8)
    dist = np.empty(len(colours), np.float32)
    pal = palette.astype(np.float32)
    for s in range(0, len(colours), 4096):
        block = colours[s:s + 4096].astype(np.float32)
        d = ((block[:, None, :] - pal[None]) ** 2).sum(-1)
        index[s:s + 4096] = d.argmin(1)
        dist[s:s + 4096] = d.min(1)
    return index, dist


def build_palette(codes, counts, theme, size=256):
    """Warna tema dan warna datar dipertahankan persis, sisanya k-means."""
    colours = unpack(codes).astype(np.float32)
    fixed = [c for c in theme if pack(c) in codes]
    for i in np.argsort(counts)[::-1]:
        if len(fixed) >= 150:
            break
        if ((np.array(fixed, np.float32) - colours[i]) ** 2).sum(1).min() >= 25:
            fixed.append(colours[i])
    fixed = np.array(fixed, np.float32)

    weight = np.sqrt(counts.astype(np.float32))
    free = []
    _, dist = nearest(colours, fixed)
    for _ in range(size - len(fixed)):
        pick = int(np.argmax(dist * weight))
        free.append(colours[pick])
        dist = np.minimum(dist, ((colours - colours[pick]) ** 2).sum(1))
    free = np.array(free, np.float32)

    for _ in range(12):
        index, _ = nearest(colours, np.vstack([fixed, free]))
        for k in range(len(free)):
            member = index == len(fixed) + k
            if member.any():
                free[k] = np.average(colours[member], 0, counts[member])
    return np.rint(np.vstack([fixed, free])).astype(np.uint8)


def write_gif(frames, theme, path):
    packed = pack(frames)
    codes, inverse, counts = np.unique(packed, return_inverse=True, return_counts=True)
    palette = build_palette(codes, counts, theme)
    index, _ = nearest(unpack(codes), palette)
    indexed = index[inverse.reshape(packed.shape)]
    images = []
    for frame in indexed:
        image = Image.fromarray(frame, "P")
        image.putpalette(palette.tobytes())
        images.append(image)
    images[0].save(path, save_all=True, append_images=images[1:], duration=FRAME_MS,
                   loop=0, disposal=1, optimize=False)
    return len(codes)


# ---------------------------------------------------------------- cek warna
def read_gif(path):
    frames = []
    with Image.open(path) as gif:
        for i in range(gif.n_frames):
            gif.seek(i)
            repeat = round(gif.info["duration"] / FRAME_MS)
            frames += [np.asarray(gif.convert("RGB"))] * repeat
    return np.stack(frames)


def delta_e(a, b):
    lab = [cv2.cvtColor(x.astype(np.float32) / 255, cv2.COLOR_RGB2LAB) for x in (a, b)]
    return np.sqrt(((lab[0] - lab[1]) ** 2).sum(-1))


def compare(frames, path, theme, report_image):
    decoded = read_gif(path)
    assert decoded.shape == frames.shape, (decoded.shape, frames.shape)
    errors = np.stack([delta_e(a, b) for a, b in zip(frames, decoded)])
    print(f"GIF: {len(decoded)} frame, {len(decoded) * FRAME_MS / 1000:.1f} detik, "
          f"{decoded.shape[2]}x{decoded.shape[1]}, {path.stat().st_size / 1e6:.2f} MB")
    print(f"Piksel identik: {(frames == decoded).all(-1).mean() * 100:.2f}%")
    print(f"Delta E rata-rata {errors.mean():.3f}, persentil 99,9 "
          f"{np.percentile(errors, 99.9):.2f}, maksimum {errors.max():.2f}")

    source = pack(frames)
    print("Warna tema (piksel yang di aslinya persis warna itu):")
    worst = 0.0
    for colour in theme:
        mask = source == pack(colour)
        if mask.sum() < 500:
            continue
        got = decoded[mask]
        same = (got == colour).all(1).mean() * 100
        worst = max(worst, 100 - same)
        print(f"  #{''.join(f'{v:02X}' for v in colour)}  {mask.sum():>9} piksel"
              f"  persis {same:6.2f}%")
    print(f"Selisih terburuk warna tema: {worst:.2f}% piksel berubah")

    worst_frame = int(errors.mean((1, 2)).argmax())
    a, b = frames[worst_frame], decoded[worst_frame]
    diff = np.clip(np.abs(a.astype(int) - b.astype(int)) * 8, 0, 255).astype(np.uint8)
    h, w = a.shape[:2]
    sheet = Image.new("RGB", (w, (h + 28) * 3), (255, 255, 255))
    draw = ImageDraw.Draw(sheet)
    for row, (title, pixels) in enumerate(
            [(f"Asli (frame {worst_frame}, selisih terbesar)", a),
             ("Hasil GIF 256 warna", b), ("Selisih diperbesar 8x", diff)]):
        draw.text((8, row * (h + 28) + 8), title, fill=(0, 0, 0))
        sheet.paste(Image.fromarray(pixels), (0, row * (h + 28) + 28))
    sheet.save(report_image, optimize=True)


def main_cli():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    out = (args.out or root / "docs").resolve()
    (out / "screenshots").mkdir(parents=True, exist_ok=True)

    theme = theme_colours(root)
    frames, screenshots = record(root)
    for name, image in screenshots.items():
        image.save(out / "screenshots" / f"{name}.png", optimize=True)
    unique = write_gif(frames, theme, out / "demo.gif")
    print(f"Warna unik di rekaman asli: {unique}")
    print(f"Perintah serial terkirim: {SIM.commands}")
    compare(frames, out / "demo.gif", theme, out / "perbandingan-warna.png")


if __name__ == "__main__":
    main_cli()
