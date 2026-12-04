"""
Module: hien_thi_anh.py
Nhiệm vụ: Khu vực 2 – Hiển thị ảnh (Ảnh gốc, Ảnh sau xử lý).
Thiết kế theo phong cách Dark Theme Studio chuyên nghiệp:
- Hai khung ảnh đặt cạnh nhau để so sánh trực tiếp.
- Huy hiệu "Before" (Ảnh gốc) và "After" (Ảnh kết quả).
- Thanh công cụ chân trang hiển thị kích thước, tỉ lệ và nút chuyển đổi chế độ xem.
"""

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import numpy as np


class KhungHienThiAnh(ttk.Frame):
    """
    Khu vực hiển thị ảnh Trước & Sau chuẩn Studio biên tập ảnh chuyên nghiệp.
    """

    def __init__(self, parent, callback_reset=None):
        super().__init__(parent)
        self.callback_reset = callback_reset

        self.anh_goc_raw = None
        self.anh_moi_raw = None

        self.anh_goc_photo = None
        self.anh_moi_photo = None

        # Chế độ xem: 'SPLIT' (2 ảnh cạnh nhau), 'AFTER' (chỉ ảnh mới), 'BEFORE' (chỉ ảnh gốc)
        self.che_do_xem = tk.StringVar(value="SPLIT")

        self._khoi_tao_giao_dien()

    def _khoi_tao_giao_dien(self):
        self.configure(style="Workspace.TFrame")
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=0)
        self.columnconfigure(0, weight=1)

        # ==================== KHUNG CHỨA 2 ẢNH VIEWPORT ====================
        self.khung_viewport = tk.Frame(self, bg="#181a1f", bd=1, relief="solid", highlightthickness=0)
        self.khung_viewport.grid(row=0, column=0, sticky="nsew", padx=6, pady=(6, 2))
        self.khung_viewport.rowconfigure(0, weight=1)

        # 1. Khung Ảnh Gốc (Before)
        self.panel_before = tk.Frame(self.khung_viewport, bg="#131518", bd=1, relief="flat")
        self.panel_before.rowconfigure(1, weight=1)
        self.panel_before.columnconfigure(0, weight=1)

        # Huy hiệu Before
        self.lbl_badge_before = tk.Label(
            self.panel_before,
            text=" BEFORE ",
            font=("Segoe UI", 9, "bold"),
            bg="#3a404a",
            fg="#e0e4eb",
            padx=8,
            pady=3,
            relief="flat"
        )
        self.lbl_badge_before.grid(row=0, column=0, sticky="nw", padx=8, pady=8)

        self.lbl_canvas_before = tk.Label(
            self.panel_before,
            text="[Chưa có ảnh gốc]\nNhấn 'Tải ảnh' để bắt đầu",
            font=("Segoe UI", 11),
            bg="#131518",
            fg="#6c7380"
        )
        self.lbl_canvas_before.grid(row=1, column=0, sticky="nsew", padx=4, pady=4)

        # 2. Vách ngăn ở giữa
        self.vach_ngan = tk.Frame(self.khung_viewport, width=2, bg="#2c3038")

        # 3. Khung Ảnh Sau Xử Lý (After)
        self.panel_after = tk.Frame(self.khung_viewport, bg="#131518", bd=1, relief="flat")
        self.panel_after.rowconfigure(1, weight=1)
        self.panel_after.columnconfigure(0, weight=1)

        # Huy hiệu After
        self.lbl_badge_after = tk.Label(
            self.panel_after,
            text=" AFTER ",
            font=("Segoe UI", 9, "bold"),
            bg="#007acc",
            fg="#ffffff",
            padx=8,
            pady=3,
            relief="flat"
        )
        self.lbl_badge_after.grid(row=0, column=0, sticky="ne", padx=8, pady=8)

        self.lbl_canvas_after = tk.Label(
            self.panel_after,
            text="[Chưa có kết quả xử lý]",
            font=("Segoe UI", 11),
            bg="#131518",
            fg="#6c7380"
        )
        self.lbl_canvas_after.grid(row=1, column=0, sticky="nsew", padx=4, pady=4)

        # Áp dụng layout ban đầu
        self._ap_dung_layout_xem()

        # ==================== THANH ĐIỀU KHIỂN DƯỚI VIEWPORT ====================
        khung_chan = tk.Frame(self, bg="#20232a", height=36, padx=8, pady=4)
        khung_chan.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 6))

        # Nút khôi phục nhanh
        btn_reset_nhanh = tk.Button(
            khung_chan,
            text="↺ Khôi phục",
            font=("Segoe UI", 9, "bold"),
            bg="#2c313a",
            fg="#d0d5dd",
            activebackground="#3b424f",
            activeforeground="#ffffff",
            bd=0,
            padx=10,
            pady=2,
            relief="flat",
            cursor="hand2",
            command=self._on_click_reset
        )
        btn_reset_nhanh.pack(side=tk.LEFT, padx=(0, 10))

        # Nhóm radio buttons chọn chế độ xem
        lbl_mode = tk.Label(khung_chan, text="Chế độ xem:", font=("Segoe UI", 9), bg="#20232a", fg="#9aa0ac")
        lbl_mode.pack(side=tk.LEFT, padx=(4, 6))

        rb_split = tk.Radiobutton(
            khung_chan, text="So sánh Before / After", variable=self.che_do_xem, value="SPLIT",
            font=("Segoe UI", 9), bg="#20232a", fg="#d0d5dd", selectcolor="#181a1f",
            activebackground="#20232a", activeforeground="#ffffff", command=self._thay_doi_che_do_xem
        )
        rb_split.pack(side=tk.LEFT, padx=4)

        rb_after = tk.Radiobutton(
            khung_chan, text="Chỉ ảnh xử lý (After)", variable=self.che_do_xem, value="AFTER",
            font=("Segoe UI", 9), bg="#20232a", fg="#d0d5dd", selectcolor="#181a1f",
            activebackground="#20232a", activeforeground="#ffffff", command=self._thay_doi_che_do_xem
        )
        rb_after.pack(side=tk.LEFT, padx=4)

        rb_before = tk.Radiobutton(
            khung_chan, text="Chỉ ảnh gốc (Before)", variable=self.che_do_xem, value="BEFORE",
            font=("Segoe UI", 9), bg="#20232a", fg="#d0d5dd", selectcolor="#181a1f",
            activebackground="#20232a", activeforeground="#ffffff", command=self._thay_doi_che_do_xem
        )
        rb_before.pack(side=tk.LEFT, padx=4)

        # Thông tin kích thước ở góc phải
        self.lbl_thong_tin_size = tk.Label(
            khung_chan,
            text="📐 Kích thước: -- x -- px",
            font=("Segoe UI", 9, "italic"),
            bg="#20232a",
            fg="#8c93a0"
        )
        self.lbl_thong_tin_size.pack(side=tk.RIGHT, padx=6)

        # Bắt sự kiện thay đổi kích thước cửa sổ để co giãn ảnh thông minh
        self.khung_viewport.bind("<Configure>", self._on_resize_khung)

    def _on_click_reset(self):
        if self.callback_reset:
            self.callback_reset()

    def _thay_doi_che_do_xem(self):
        self._ap_dung_layout_xem()
        self._ve_lai_anh()

    def _ap_dung_layout_xem(self):
        mode = self.che_do_xem.get()
        # Xóa grid cũ
        self.panel_before.grid_forget()
        self.vach_ngan.grid_forget()
        self.panel_after.grid_forget()

        if mode == "SPLIT":
            self.khung_viewport.columnconfigure(0, weight=1, uniform="anh")
            self.khung_viewport.columnconfigure(1, weight=0)
            self.khung_viewport.columnconfigure(2, weight=1, uniform="anh")

            self.panel_before.grid(row=0, column=0, sticky="nsew")
            self.vach_ngan.grid(row=0, column=1, sticky="ns")
            self.panel_after.grid(row=0, column=2, sticky="nsew")

        elif mode == "BEFORE":
            self.khung_viewport.columnconfigure(0, weight=1)
            self.khung_viewport.columnconfigure(1, weight=0)
            self.khung_viewport.columnconfigure(2, weight=0)
            self.panel_before.grid(row=0, column=0, sticky="nsew")

        elif mode == "AFTER":
            self.khung_viewport.columnconfigure(0, weight=0)
            self.khung_viewport.columnconfigure(1, weight=0)
            self.khung_viewport.columnconfigure(2, weight=1)
            self.panel_after.grid(row=0, column=2, sticky="nsew")

    def _on_resize_khung(self, event=None):
        self._ve_lai_anh()

    def _ve_lai_anh(self):
        if self.anh_goc_raw is None:
            return

        mode = self.che_do_xem.get()
        view_w = max(200, self.khung_viewport.winfo_width())
        view_h = max(200, self.khung_viewport.winfo_height())

        if mode == "SPLIT":
            panel_w = max(100, int(view_w / 2) - 10)
        else:
            panel_w = max(100, view_w - 15)

        panel_h = max(100, view_h - 20)

        # Cập nhật ảnh gốc nếu cần
        if mode in ["SPLIT", "BEFORE"] and self.anh_goc_raw is not None:
            self.anh_goc_photo = self._tao_photo_image(self.anh_goc_raw, panel_w, panel_h)
            self.lbl_canvas_before.config(image=self.anh_goc_photo, text="")

        # Cập nhật ảnh sau xử lý nếu cần
        if mode in ["SPLIT", "AFTER"] and self.anh_moi_raw is not None:
            self.anh_moi_photo = self._tao_photo_image(self.anh_moi_raw, panel_w, panel_h)
            self.lbl_canvas_after.config(image=self.anh_moi_photo, text="")

    def _tao_photo_image(self, img_array, max_w, max_h):
        img_pil = Image.fromarray(img_array.astype(np.uint8))
        orig_w, orig_h = img_pil.size

        ti_le = min(max_w / orig_w, max_h / orig_h)
        new_w = max(1, int(orig_w * ti_le))
        new_h = max(1, int(orig_h * ti_le))

        img_resized = img_pil.resize((new_w, new_h), Image.Resampling.BILINEAR)
        return ImageTk.PhotoImage(img_resized)

    def cap_nhat_anh_goc(self, img_array, thong_tin):
        self.anh_goc_raw = img_array
        w = thong_tin.get('chieu_rong', img_array.shape[1])
        h = thong_tin.get('chieu_cao', img_array.shape[0])
        dung_luong = thong_tin.get('dung_luong_kb', 0)
        so_kenh = thong_tin.get('so_kenh', 3)

        self.lbl_thong_tin_size.config(
            text=f"📐 {w} × {h} px | {so_kenh} kênh | {dung_luong} KB"
        )
        self._ve_lai_anh()

    def cap_nhat_anh_moi(self, img_array):
        self.anh_moi_raw = img_array
        self._ve_lai_anh()

    def dat_lai(self):
        self.anh_goc_raw = None
        self.anh_moi_raw = None
        self.anh_goc_photo = None
        self.anh_moi_photo = None
        self.lbl_canvas_before.config(image="", text="[Chưa có ảnh gốc]\nNhấn 'Tải ảnh' để bắt đầu")
        self.lbl_canvas_after.config(image="", text="[Chưa có kết quả xử lý]")
        self.lbl_thong_tin_size.config(text="📐 Kích thước: -- x -- px")
