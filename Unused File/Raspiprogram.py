import tkinter as tk
from tkinter import messagebox
import serial
import time
import threading
import socket
import cv2
import os
from datetime import datetime
from PIL import Image, ImageTk

from gpiozero import OutputDevice, LED

# ===== PCA9685 / I2C =====
import board
import busio
from adafruit_pca9685 import PCA9685

# ======================= KONFIGURASI =======================
SERIAL_PORT = "/dev/ttyUSB0"
SERIAL_BAUD = 115200

# ===== ULN2003 =====
IN1 = OutputDevice(14)
IN2 = OutputDevice(15)
IN3 = OutputDevice(9)
IN4 = OutputDevice(10)
ULN_PINS = [IN1, IN2, IN3, IN4]
ULN_DELAY = 0.002

# ===== PUMP =====
PUMP_PIN = 18

# ===== SERVO PCA9685 =====
SERVO_CH = 0
SERVO_OFF_ANGLE = 0
SERVO_ON_ANGLE  = 90

# ===== CAPTURE FOLDER =====
CAPTURE_DIR = "capture"

# ======================= KELAS UTAMA =======================
class CNCControlSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("AUTOMATIC DRILL CUTTING IMAGE ACQUISITION")

        # ===== FULLSCREEN 1024x600 =====
        self.root.geometry("1024x600")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#2c3e50")

        self.ser = None
        self.uln_running = False
        self.servo_state = False
        self.last_frame = None

        # ===== Pump =====
        self.pump = LED(PUMP_PIN)
        self.pump.off()

        # ===== PCA9685 =====
        self.i2c = busio.I2C(board.SCL, board.SDA)
        self.pca = PCA9685(self.i2c)
        self.pca.frequency = 50
        self.set_servo_angle(SERVO_OFF_ANGLE)

        # ===== ULN STEP =====
        self.step_sequence = [
            [1,0,0,0],
            [0,1,0,0],
            [0,0,1,0],
            [0,0,0,1],
        ]

        # ===== CAMERA INIT =====
        self.cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
        if not self.cap.isOpened():
            print("Kamera gagal dibuka")
        else:
            print("Kamera berhasil dibuka")

        self.init_serial()
        self.setup_gui()
        self.display_ip_address()
        self.update_camera()

    # ================= SERIAL =================
    def init_serial(self):
        try:
            self.ser = serial.Serial(SERIAL_PORT, SERIAL_BAUD, timeout=0.1)
            time.sleep(2)
            print("Serial connected")
        except Exception as e:
            print("Serial error:", e)
            self.ser = None

    def send_serial(self, cmd):
        if self.ser and self.ser.is_open:
            self.ser.write((cmd + "\n").encode())

    # ================= SERVO =================
    def set_servo_angle(self, angle):
        angle = max(0, min(180, angle))
        pulse = 500 + (angle / 180) * 2000
        duty = int((pulse / 20000) * 65535)
        self.pca.channels[SERVO_CH].duty_cycle = duty

    def toggle_uv_lens(self):
        self.servo_state = not self.servo_state
        if self.servo_state:
            self.set_servo_angle(SERVO_ON_ANGLE)
            self.uv_btn.config(text="UV OFF", bg="#e74c3c")
            self.uv_status.config(text="Status: ON", fg="#2ecc71")
        else:
            self.set_servo_angle(SERVO_OFF_ANGLE)
            self.uv_btn.config(text="UV ON", bg="#f39c12")
            self.uv_status.config(text="Status: OFF", fg="#e74c3c")

    # ================= ULN2003 =================
    def uln_motor_run(self, direction):
        seq = self.step_sequence if direction == 1 else list(reversed(self.step_sequence))
        while self.uln_running:
            for step in seq:
                for pin, val in zip(ULN_PINS, step):
                    pin.value = val
                time.sleep(ULN_DELAY)
                if not self.uln_running:
                    break
        self.uln_motor_off()

    def uln_motor_off(self):
        for pin in ULN_PINS:
            pin.off()

    def uln_start(self, direction):
        if self.uln_running:
            return
        self.uln_running = True
        threading.Thread(
            target=self.uln_motor_run,
            args=(direction,),
            daemon=True
        ).start()

    def uln_stop(self, event=None):
        self.uln_running = False

    # ================= CAMERA =================
    def update_camera(self):
        if self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                self.last_frame = frame.copy()
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = cv2.resize(frame, (480, 360))
                img = Image.fromarray(frame)
                self.imgtk = ImageTk.PhotoImage(image=img)
                self.camera_label.config(image=self.imgtk)
        self.root.after(20, self.update_camera)

    def capture_image(self):
        if self.last_frame is None:
            return
        os.makedirs(CAPTURE_DIR, exist_ok=True)
        filename = datetime.now().strftime("capture_%Y%m%d_%H%M%S.jpg")
        path = os.path.join(CAPTURE_DIR, filename)
        cv2.imwrite(path, self.last_frame)

    # ================= SHUTDOWN =================
    def shutdown_system(self):
        if messagebox.askyesno("Shutdown", "Yakin ingin mematikan Raspberry Pi?"):
            self.on_close()
            os.system("sudo shutdown now")

    # ================= GUI =================
    def display_ip_address(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            self.ip_label.config(text=f"IP Address: {ip}")
        except:
            self.ip_label.config(text="IP Address: -")

    def setup_gui(self):
        header = tk.Frame(self.root, bg="#34495e", height=60)
        header.pack(fill="x")

        tk.Label(
            header, text="AUTOMATIC DRILL CUTTING IMAGE ACQUISITION",
            font=("Arial", 16, "bold"),
            bg="#34495e", fg="white"
        ).pack()

        self.ip_label = tk.Label(header, text="IP Address: ...", bg="#34495e", fg="#bdc3c7")
        self.ip_label.pack()

        main = tk.Frame(self.root, bg="#2c3e50")
        main.pack(fill="both", expand=True)

        # ===== LEFT CAMERA =====
        left = tk.LabelFrame(main, text="📷 CAMERA VIEW", bg="#2c3e50", fg="white")
        left.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        self.camera_label = tk.Label(left, bg="black")
        self.camera_label.pack(expand=True)

        btn_frame = tk.Frame(left, bg="#2c3e50")
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame, text="📸 CAPTURE",
            width=14, height=2,
            bg="#27ae60", fg="white",
            command=self.capture_image
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame, text="⏻ SHUTDOWN",
            width=14, height=2,
            bg="#c0392b", fg="white",
            command=self.shutdown_system
        ).pack(side="left", padx=5)

        # ===== RIGHT CONTROL =====
        right = tk.Frame(main, bg="#34495e", width=300)
        right.pack(side="right", fill="y")

        self.setup_axis_controls(right)
        self.setup_uln_control(right)
        self.setup_uv_control(right)
        self.setup_pump_control(right)

    def setup_axis_controls(self, parent):
        frame = tk.LabelFrame(parent, text="AXIS CONTROL", bg="#2c3e50", fg="white")
        frame.pack(fill="x", pady=5)

        for axis in ["x", "y", "z"]:
            f = tk.Frame(frame, bg="#2c3e50")
            f.pack(pady=3)
            tk.Label(f, text=axis.upper(), fg="white", bg="#2c3e50").pack(side="left")

            self.create_btn(
                f, axis + "+",
                lambda a=axis: self.send_serial(f"{a}+_on"),
                lambda a=axis: self.send_serial(f"{a}_off")
            )
            self.create_btn(
                f, axis + "-",
                lambda a=axis: self.send_serial(f"{a}-_on"),
                lambda a=axis: self.send_serial(f"{a}_off")
            )

    def create_btn(self, parent, text, on_cmd, off_cmd):
        btn = tk.Button(parent, text=text, width=5)
        btn.pack(side="left", padx=3)
        btn.bind("<ButtonPress>", lambda e: on_cmd())
        btn.bind("<ButtonRelease>", lambda e: off_cmd())

    def setup_uln_control(self, parent):
        frame = tk.LabelFrame(parent, text="28BYJ-48 (ULN2003)", bg="#2c3e50", fg="white")
        frame.pack(fill="x", pady=5)

        btn_cw = tk.Button(frame, text="▶ MAJU", width=14, height=2)
        btn_cw.pack(pady=3)
        btn_cw.bind("<ButtonPress>", lambda e: self.uln_start(1))
        btn_cw.bind("<ButtonRelease>", self.uln_stop)

        btn_ccw = tk.Button(frame, text="◀ MUNDUR", width=14, height=2)
        btn_ccw.pack(pady=3)
        btn_ccw.bind("<ButtonPress>", lambda e: self.uln_start(-1))
        btn_ccw.bind("<ButtonRelease>", self.uln_stop)

    def setup_uv_control(self, parent):
        frame = tk.LabelFrame(parent, text="UV LENS", bg="#2c3e50", fg="white")
        frame.pack(fill="x", pady=5)

        self.uv_btn = tk.Button(
            frame, text="UV ON",
            bg="#f39c12", fg="white",
            width=12, command=self.toggle_uv_lens
        )
        self.uv_btn.pack(pady=3)

        self.uv_status = tk.Label(frame, text="Status: OFF", bg="#2c3e50", fg="white")
        self.uv_status.pack()

    def setup_pump_control(self, parent):
        frame = tk.LabelFrame(parent, text="PUMP", bg="#2c3e50", fg="white")
        frame.pack(fill="x", pady=5)

        btn = tk.Button(frame, text="💧 HOLD TO PUMP", width=16, height=2)
        btn.pack(pady=3)
        btn.bind("<ButtonPress>", lambda e: self.pump.on())
        btn.bind("<ButtonRelease>", lambda e: self.pump.off())

    # ================= CLOSE =================
    def on_close(self):
        self.uln_running = False
        self.uln_motor_off()
        self.set_servo_angle(SERVO_OFF_ANGLE)
        time.sleep(0.2)
        self.pca.deinit()
        self.pump.off()

        if self.cap:
            self.cap.release()
        if self.ser:
            self.ser.close()

        self.root.destroy()


# ======================= MAIN =======================
if __name__ == "__main__":
    root = tk.Tk()
    app = CNCControlSystem(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()
