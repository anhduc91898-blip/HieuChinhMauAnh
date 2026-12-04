"""
Module: bang_dieu_khien.py
Nhiệm vụ: Khu vực 3 – Điều chỉnh thông số
Thiết kế chuẩn 3 Tab theo đúng yêu cầu:
- Tab 1: Tab RGB (Thanh trượt Đỏ, Xanh lá, Xanh dương, chế độ xem đơn sắc, nút đặt lại).
- Tab 2: Tab HSV (Thanh trượt Hue, Saturation, Value/Luminance, nút đặt lại).
- Tab 3: Tab Brightness & Contrast (Thanh trượt Độ sáng beta, Độ tương phản alpha, thứ tự Pipeline, nút đặt lại).
Giao diện Dark Theme hiện đại, phản hồi thời gian thực khi kéo thanh trượt.
"""

import tkinter as tk
from tkinter import ttk


class BangDieuKhien(ttk.Notebook):
    """
    Bảng điều khiển thông số gồm đúng 3 Tab chuẩn: RGB, HSV, Brightness & Contrast.
    """

    def __init__(self, parent, callback_thay_doi=None):
        super().__init__(parent)
        self.callback_thay_doi = callback_thay_doi

        # 1. Các biến tham số RGB
        self.var_r = tk.IntVar(value=0)
        self.var_g = tk.IntVar(value=0)
        self.var_b = tk.IntVar(value=0)
        self.var_che_do_kenh = tk.StringVar(value="FULL")

        # 2. Các biến tham số HSV
        self.var_hue = tk.DoubleVar(value=0.0)      # [-180, 180] độ
        self.var_sat = tk.DoubleVar(value=1.0)      # Hệ số bão hòa [0.0, 2.0]
        self.var_val = tk.DoubleVar(value=1.0)      # Hệ số độ sáng [0.0, 2.0]

        # 3. Các biến tham số Brightness & Contrast
        self.var_brightness = tk.IntVar(value=0)    # beta [-120, 120]
        self.var_contrast = tk.DoubleVar(value=1.0) # alpha [0.1, 3.0]
        self.var_thu_tu = tk.StringVar(value="RGB -> HSV -> BRIGHTNESS -> CONTRAST")

        # Khởi tạo 3 Tab chính
        self._tao_tab_rgb()
        self._tao_tab_hsv()
        self._tao_tab_brightness_contrast()

    def _trigger_change(self, *args):
        if self.callback_thay_doi:
            self.callback_thay_doi()

    # ========================== TAB 1: TAB RGB ==========================
    def _tao_tab_rgb(self):
        tab = tk.Frame(self, bg="#20232a", padx=12, pady=10)
        self.add(tab, text="  🎨 Tab RGB  ")

        lbl_desc = tk.Label(
            tab,
            text="HIỆU CHỈNH CÂN BẰNG MÀU RGB (-255 ĐẾN +255)",
            font=("Segoe UI", 9, "bold"),
            bg="#20232a",
            fg="#cbd5e1"
        )
        lbl_desc.pack(anchor="w", pady=(0, 10))

        # 1. Thanh trượt Kênh Red
        khung_r = tk.Frame(tab, bg="#20232a")
        khung_r.pack(fill="x", pady=5)
        lbl_r = tk.Label(khung_r, text="Đỏ (Red):", font=("Segoe UI", 9, "bold"), bg="#20232a", fg="#ff4d4f", width=12, anchor="w")
        lbl_r.pack(side=tk.LEFT)
        scale_r = ttk.Scale(khung_r, from_=-255, to=255, variable=self.var_r, command=self._cap_nhat_rgb_labels)
        scale_r.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_r = tk.Label(khung_r, text="0", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#ff7875", width=6)
        self.lbl_val_r.pack(side=tk.RIGHT)

        # 2. Thanh trượt Kênh Green
        khung_g = tk.Frame(tab, bg="#20232a")
        khung_g.pack(fill="x", pady=5)
        lbl_g = tk.Label(khung_g, text="Lá (Green):", font=("Segoe UI", 9, "bold"), bg="#20232a", fg="#52c41a", width=12, anchor="w")
        lbl_g.pack(side=tk.LEFT)
        scale_g = ttk.Scale(khung_g, from_=-255, to=255, variable=self.var_g, command=self._cap_nhat_rgb_labels)
        scale_g.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_g = tk.Label(khung_g, text="0", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#95de64", width=6)
        self.lbl_val_g.pack(side=tk.RIGHT)

        # 3. Thanh trượt Kênh Blue
        khung_b = tk.Frame(tab, bg="#20232a")
        khung_b.pack(fill="x", pady=5)
        lbl_b = tk.Label(khung_b, text="Dương (Blue):", font=("Segoe UI", 9, "bold"), bg="#20232a", fg="#1890ff", width=12, anchor="w")
        lbl_b.pack(side=tk.LEFT)
        scale_b = ttk.Scale(khung_b, from_=-255, to=255, variable=self.var_b, command=self._cap_nhat_rgb_labels)
        scale_b.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_b = tk.Label(khung_b, text="0", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#69c0ff", width=6)
        self.lbl_val_b.pack(side=tk.RIGHT)

        # Chế độ hiển thị kênh đơn sắc
        tk.Frame(tab, height=1, bg="#2c3038").pack(fill="x", pady=12)
        lbl_kenh = tk.Label(tab, text="Chế độ hiển thị kênh:", font=("Segoe UI", 8, "bold"), bg="#20232a", fg="#94a3b8")
        lbl_kenh.pack(anchor="w")

        khung_radio = tk.Frame(tab, bg="#20232a")
        khung_radio.pack(fill="x", pady=6)
        for text, val in [("Đầy đủ", "FULL"), ("Chỉ Red", "R_ONLY"), ("Chỉ Green", "G_ONLY"), ("Chỉ Blue", "B_ONLY")]:
            tk.Radiobutton(
                khung_radio, text=text, variable=self.var_che_do_kenh, value=val,
                font=("Segoe UI", 8), bg="#20232a", fg="#e2e8f0", selectcolor="#131518",
                activebackground="#20232a", activeforeground="#ffffff", command=self._trigger_change
            ).pack(side=tk.LEFT, padx=3)

        # Nút đặt lại riêng RGB
        btn_reset_rgb = tk.Button(
            tab, text="↺ Đặt lại RGB", font=("Segoe UI", 8, "bold"), bg="#2d333b", fg="#e2e8f0",
            activebackground="#3b424f", bd=0, padx=10, pady=3, cursor="hand2", command=self.dat_lai_rgb
        )
        btn_reset_rgb.pack(anchor="e", pady=(10, 0))

    def _cap_nhat_rgb_labels(self, *args):
        self.lbl_val_r.config(text=f"{self.var_r.get():+d}")
        self.lbl_val_g.config(text=f"{self.var_g.get():+d}")
        self.lbl_val_b.config(text=f"{self.var_b.get():+d}")
        self._trigger_change()

    # ========================== TAB 2: TAB HSV ==========================
    def _tao_tab_hsv(self):
        tab = tk.Frame(self, bg="#20232a", padx=12, pady=10)
        self.add(tab, text="  🌈 Tab HSV  ")

        lbl_desc = tk.Label(
            tab,
            text="HIỆU CHỈNH SẮC ĐỘ, ĐỘ BÃO HÒA & ĐỘ SÁNG",
            font=("Segoe UI", 9, "bold"),
            bg="#20232a",
            fg="#cbd5e1"
        )
        lbl_desc.pack(anchor="w", pady=(0, 10))

        # 1. Thanh trượt Hue
        khung_h = tk.Frame(tab, bg="#20232a")
        khung_h.pack(fill="x", pady=5)
        lbl_h = tk.Label(khung_h, text="Hue (Sắc độ):", font=("Segoe UI", 9), bg="#20232a", fg="#f59e0b", width=14, anchor="w")
        lbl_h.pack(side=tk.LEFT)
        scale_h = ttk.Scale(khung_h, from_=-180.0, to=180.0, variable=self.var_hue, command=self._cap_nhat_hsv_labels)
        scale_h.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_h = tk.Label(khung_h, text="0.0°", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#fbbf24", width=7)
        self.lbl_val_h.pack(side=tk.RIGHT)

        # 2. Thanh trượt Saturation
        khung_s = tk.Frame(tab, bg="#20232a")
        khung_s.pack(fill="x", pady=5)
        lbl_s = tk.Label(khung_s, text="Saturation (Bão hòa):", font=("Segoe UI", 9), bg="#20232a", fg="#a855f7", width=14, anchor="w")
        lbl_s.pack(side=tk.LEFT)
        scale_s = ttk.Scale(khung_s, from_=0.0, to=2.0, variable=self.var_sat, command=self._cap_nhat_hsv_labels)
        scale_s.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_s = tk.Label(khung_s, text="1.00x", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#c084fc", width=7)
        self.lbl_val_s.pack(side=tk.RIGHT)

        # 3. Thanh trượt Value
        khung_v = tk.Frame(tab, bg="#20232a")
        khung_v.pack(fill="x", pady=5)
        lbl_v = tk.Label(khung_v, text="Value (Độ sáng V):", font=("Segoe UI", 9), bg="#20232a", fg="#38bdf8", width=14, anchor="w")
        lbl_v.pack(side=tk.LEFT)
        scale_v = ttk.Scale(khung_v, from_=0.0, to=2.0, variable=self.var_val, command=self._cap_nhat_hsv_labels)
        scale_v.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_v = tk.Label(khung_v, text="1.00x", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#7dd3fc", width=7)
        self.lbl_val_v.pack(side=tk.RIGHT)

        # Chú thích toán học
        lbl_note = tk.Label(
            tab,
            text="* Hue xoay màu theo vòng tròn 0°..360°.\n* Saturation = 0 chuyển ảnh về thang mức xám (Grayscale).\n* Value kiểm soát độ rực rỡ và cường độ sáng không gian màu.",
            font=("Segoe UI", 8, "italic"),
            bg="#20232a",
            fg="#64748b",
            justify="left"
        )
        lbl_note.pack(anchor="w", pady=(12, 0))

        # Nút đặt lại HSV
        btn_reset_hsv = tk.Button(
            tab, text="↺ Đặt lại HSV", font=("Segoe UI", 8, "bold"), bg="#2d333b", fg="#e2e8f0",
            activebackground="#3b424f", bd=0, padx=10, pady=3, cursor="hand2", command=self.dat_lai_hsv
        )
        btn_reset_hsv.pack(anchor="e", pady=(10, 0))

    def _cap_nhat_hsv_labels(self, *args):
        self.lbl_val_h.config(text=f"{self.var_hue.get():+.1f}°")
        self.lbl_val_s.config(text=f"{self.var_sat.get():.2f}x")
        self.lbl_val_v.config(text=f"{self.var_val.get():.2f}x")
        self._trigger_change()

    # ========================== TAB 3: TAB BRIGHTNESS & CONTRAST ==========================
    def _tao_tab_brightness_contrast(self):
        tab = tk.Frame(self, bg="#20232a", padx=12, pady=10)
        self.add(tab, text="  ☀️ Tab Brightness & Contrast  ")

        lbl_desc = tk.Label(
            tab,
            text="BIẾN ĐỔI ĐỘ SÁNG TUYẾN TÍNH & ĐỘ TƯƠNG PHẢN",
            font=("Segoe UI", 9, "bold"),
            bg="#20232a",
            fg="#cbd5e1"
        )
        lbl_desc.pack(anchor="w", pady=(0, 10))

        # 1. Thanh trượt Brightness (Beta)
        khung_b = tk.Frame(tab, bg="#20232a")
        khung_b.pack(fill="x", pady=5)
        lbl_b = tk.Label(khung_b, text="Độ sáng (β):", font=("Segoe UI", 9), bg="#20232a", fg="#facc15", width=14, anchor="w")
        lbl_b.pack(side=tk.LEFT)
        scale_b = ttk.Scale(khung_b, from_=-120, to=120, variable=self.var_brightness, command=self._cap_nhat_bc_labels)
        scale_b.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_bright = tk.Label(khung_b, text="0", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#fde047", width=7)
        self.lbl_val_bright.pack(side=tk.RIGHT)

        # 2. Thanh trượt Contrast (Alpha)
        khung_c = tk.Frame(tab, bg="#20232a")
        khung_c.pack(fill="x", pady=5)
        lbl_c = tk.Label(khung_c, text="Tương phản (α):", font=("Segoe UI", 9), bg="#20232a", fg="#fb923c", width=14, anchor="w")
        lbl_c.pack(side=tk.LEFT)
        scale_c = ttk.Scale(khung_c, from_=0.1, to=3.0, variable=self.var_contrast, command=self._cap_nhat_bc_labels)
        scale_c.pack(side=tk.LEFT, fill="x", expand=True, padx=8)
        self.lbl_val_contrast = tk.Label(khung_c, text="1.00", font=("Consolas", 9, "bold"), bg="#181a1f", fg="#fdba74", width=7)
        self.lbl_val_contrast.pack(side=tk.RIGHT)

        # Thứ tự pipeline kết hợp
        tk.Frame(tab, height=1, bg="#2c3038").pack(fill="x", pady=10)
        lbl_flow = tk.Label(tab, text="Thứ tự áp dụng phép toán:", font=("Segoe UI", 8, "bold"), bg="#20232a", fg="#94a3b8")
        lbl_flow.pack(anchor="w")

        combo_flow = ttk.Combobox(
            tab,
            textvariable=self.var_thu_tu,
            values=[
                "RGB -> HSV -> BRIGHTNESS -> CONTRAST",
                "BRIGHTNESS -> CONTRAST -> RGB -> HSV",
                "HSV -> RGB -> BRIGHTNESS -> CONTRAST",
                "CONTRAST -> BRIGHTNESS -> RGB -> HSV"
            ],
            state="readonly",
            font=("Segoe UI", 8)
        )
        combo_flow.pack(fill="x", pady=(4, 8))
        combo_flow.bind("<<ComboboxSelected>>", self._trigger_change)

        # Nút đặt lại riêng Brightness & Contrast
        btn_reset_bc = tk.Button(
            tab, text="↺ Đặt lại B&C", font=("Segoe UI", 8, "bold"), bg="#2d333b", fg="#e2e8f0",
            activebackground="#3b424f", bd=0, padx=10, pady=3, cursor="hand2", command=self.dat_lai_sang_tuong_phan
        )
        btn_reset_bc.pack(anchor="e", pady=(6, 0))

    def _cap_nhat_bc_labels(self, *args):
        self.lbl_val_bright.config(text=f"{self.var_brightness.get():+d}")
        self.lbl_val_contrast.config(text=f"{self.var_contrast.get():.2f}")
        self._trigger_change()

    # ========================== RESET VÀ LẤY THAM SỐ ==========================
    def dat_lai_rgb(self):
        self.var_r.set(0)
        self.var_g.set(0)
        self.var_b.set(0)
        self.var_che_do_kenh.set("FULL")
        self._cap_nhat_rgb_labels()

    def dat_lai_hsv(self):
        self.var_hue.set(0.0)
        self.var_sat.set(1.0)
        self.var_val.set(1.0)
        self._cap_nhat_hsv_labels()

    def dat_lai_sang_tuong_phan(self):
        self.var_brightness.set(0)
        self.var_contrast.set(1.0)
        self._cap_nhat_bc_labels()

    def dat_lai_tat_ca(self):
        self.var_r.set(0)
        self.var_g.set(0)
        self.var_b.set(0)
        self.var_che_do_kenh.set("FULL")

        self.var_hue.set(0.0)
        self.var_sat.set(1.0)
        self.var_val.set(1.0)

        self.var_brightness.set(0)
        self.var_contrast.set(1.0)
        self.var_thu_tu.set("RGB -> HSV -> BRIGHTNESS -> CONTRAST")

        self._cap_nhat_rgb_labels()
        self._cap_nhat_hsv_labels()
        self._cap_nhat_bc_labels()

    def lay_tham_so(self):
        return {
            'r': self.var_r.get(),
            'g': self.var_g.get(),
            'b': self.var_b.get(),
            'che_do_kenh': self.var_che_do_kenh.get(),
            'hue': self.var_hue.get(),
            'sat': self.var_sat.get(),
            'val': self.var_val.get(),
            'brightness': self.var_brightness.get(),
            'contrast': self.var_contrast.get(),
            'thu_tu': self.var_thu_tu.get()
        }
