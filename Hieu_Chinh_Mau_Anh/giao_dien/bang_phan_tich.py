"""
Module: bang_phan_tich.py
Nhiệm vụ: Khu vực 4 – Phân tích kết quả:
- Biểu đồ Histogram thời gian thực (hỗ trợ Chế độ Màu RGB đa kênh, Mức xám, So sánh Before/After).
- Bảng thống kê mức sáng (Mean, Median, Min, Max, Độ lệch chuẩn Std, Phương sai Variance).
- So sánh định lượng trước và sau xử lý với độ chênh lệch (Delta).
Thiết kế Dark Theme chuẩn Studio ăn khớp với thanh bên (Sidebar).
"""

import os
import tempfile
os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "matplotlib_cache"))

import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from xu_ly_anh.bieu_do_histogram import tinh_histogram_muc_xam, tinh_histogram_rgb
from xu_ly_anh.thong_ke_muc_sang import tinh_thong_ke_muc_sang


class BangPhanTich(ttk.Frame):
    """
    Khu vực phân tích định lượng và biểu đồ Histogram trực quan đặt tại Sidebar.
    """

    def __init__(self, parent):
        super().__init__(parent)
        self.che_do_hist = tk.StringVar(value="COLOR")  # COLOR, GRAY, COMPARE

        self.img_goc_cache = None
        self.img_moi_cache = None

        self._khoi_tao_giao_dien()

    def _khoi_tao_giao_dien(self):
        self.rowconfigure(0, weight=0)  # Tiêu đề & Đồ thị Histogram
        self.rowconfigure(1, weight=0)  # Bộ chọn chế độ xem Histogram
        self.rowconfigure(2, weight=1)  # Bảng chỉ số thống kê & So sánh
        self.columnconfigure(0, weight=1)

        # 1. KHUNG VẼ HISTOGRAM
        khung_hist = tk.Frame(self, bg="#16181d", bd=1, relief="solid")
        khung_hist.grid(row=0, column=0, sticky="ew", padx=6, pady=(4, 2))
        khung_hist.columnconfigure(0, weight=1)

        # Tiêu đề nhỏ
        lbl_hist_title = tk.Label(
            khung_hist,
            text="📊 BIỂU ĐỒ HISTOGRAM PHÂN BỐ MÀU & SÁNG",
            font=("Segoe UI", 9, "bold"),
            bg="#16181d",
            fg="#9aa0ac",
            anchor="w"
        )
        lbl_hist_title.pack(fill="x", padx=8, pady=(4, 2))

        # Khởi tạo Figure Matplotlib nền tối
        self.fig = Figure(figsize=(4.2, 1.8), dpi=85)
        self.fig.patch.set_facecolor('#16181d')

        self.ax = self.fig.add_subplot(1, 1, 1)
        self.ax.set_facecolor('#121417')
        self._cau_hinh_truc_hist()

        self.canvas_hist = FigureCanvasTkAgg(self.fig, master=khung_hist)
        self.canvas_hist.get_tk_widget().pack(fill="both", expand=True, padx=4, pady=2)

        # 2. CHẾ ĐỘ XEM HISTOGRAM
        khung_mode = tk.Frame(self, bg="#20232a", pady=3)
        khung_mode.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 4))

        rb_col = tk.Radiobutton(
            khung_mode, text="● Màu (RGB)", variable=self.che_do_hist, value="COLOR",
            font=("Segoe UI", 8, "bold"), bg="#20232a", fg="#00b4d8", selectcolor="#16181d",
            activebackground="#20232a", activeforeground="#ffffff", command=self._ve_lai_histogram
        )
        rb_col.pack(side=tk.LEFT, padx=6)

        rb_gray = tk.Radiobutton(
            khung_mode, text="○ Mức xám", variable=self.che_do_hist, value="GRAY",
            font=("Segoe UI", 8), bg="#20232a", fg="#d0d5dd", selectcolor="#16181d",
            activebackground="#20232a", activeforeground="#ffffff", command=self._ve_lai_histogram
        )
        rb_gray.pack(side=tk.LEFT, padx=6)

        rb_cmp = tk.Radiobutton(
            khung_mode, text="○ So sánh Trước/Sau", variable=self.che_do_hist, value="COMPARE",
            font=("Segoe UI", 8), bg="#20232a", fg="#4ade80", selectcolor="#16181d",
            activebackground="#20232a", activeforeground="#ffffff", command=self._ve_lai_histogram
        )
        rb_cmp.pack(side=tk.LEFT, padx=6)

        # 3. BẢNG THỐNG KÊ MỨC SÁNG & SO SÁNH
        khung_thong_ke = tk.LabelFrame(
            self,
            text=" 📋 BẢNG THỐNG KÊ & SO SÁNH CHỈ SỐ MỨC SÁNG ",
            font=("Segoe UI", 8, "bold"),
            bg="#20232a",
            fg="#9aa0ac",
            bd=1,
            relief="solid",
            padx=4,
            pady=4
        )
        khung_thong_ke.grid(row=2, column=0, sticky="nsew", padx=6, pady=(2, 6))
        khung_thong_ke.rowconfigure(0, weight=1)
        khung_thong_ke.columnconfigure(0, weight=1)

        cot = ("chi_so", "truoc", "sau", "chenh_lech")
        self.tree = ttk.Treeview(khung_thong_ke, columns=cot, show="headings", height=6)

        self.tree.heading("chi_so", text="Chỉ số")
        self.tree.heading("truoc", text="Trước (Gốc)")
        self.tree.heading("sau", text="Sau xử lý")
        self.tree.heading("chenh_lech", text="Chênh lệch (Δ)")

        self.tree.column("chi_so", width=120, anchor="w")
        self.tree.column("truoc", width=80, anchor="center")
        self.tree.column("sau", width=80, anchor="center")
        self.tree.column("chenh_lech", width=95, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew")

        # Khung tóm tắt đánh giá khoa học
        self.lbl_danh_gia = tk.Label(
            khung_thong_ke,
            text="Sẵn sàng: Hãy tải ảnh và kéo thanh trượt để xem biểu đồ và chỉ số phân tích.",
            font=("Segoe UI", 8, "italic"),
            bg="#16181d",
            fg="#abb2bf",
            anchor="w",
            padx=6,
            pady=4,
            wraplength=380,
            justify="left"
        )
        self.lbl_danh_gia.grid(row=1, column=0, sticky="ew", pady=(4, 0))

    def _cau_hinh_truc_hist(self):
        self.ax.clear()
        self.ax.set_facecolor('#121417')
        self.ax.set_xlim([0, 255])
        self.ax.tick_params(colors='#6c7380', labelsize=7)
        for spine in self.ax.spines.values():
            spine.set_color('#2c3038')
        self.ax.grid(True, linestyle=":", alpha=0.3, color='#404652')
        self.fig.tight_layout(pad=1.2)

    def cap_nhat_phan_tich(self, img_goc, img_moi):
        self.img_goc_cache = img_goc
        self.img_moi_cache = img_moi

        if img_goc is None or img_moi is None:
            return

        # 1. Vẽ Histogram
        self._ve_lai_histogram()

        # 2. Tính toán 6 chỉ số thống kê định lượng
        stats_goc = tinh_thong_ke_muc_sang(img_goc)
        stats_moi = tinh_thong_ke_muc_sang(img_moi)

        # 3. Cập nhật Bảng chỉ số
        for item in self.tree.get_children():
            self.tree.delete(item)

        danh_sach = [
            ("Trung bình (Mean)", stats_goc['mean'], stats_moi['mean'], f"{stats_moi['mean'] - stats_goc['mean']:+.2f}"),
            ("Trung vị (Median)", stats_goc['median'], stats_moi['median'], f"{stats_moi['median'] - stats_goc['median']:+d}"),
            ("Nhỏ nhất (Min)", stats_goc['min'], stats_moi['min'], f"{stats_moi['min'] - stats_goc['min']:+d}"),
            ("Lớn nhất (Max)", stats_goc['max'], stats_moi['max'], f"{stats_moi['max'] - stats_goc['max']:+d}"),
            ("Độ lệch chuẩn (Std)", stats_goc['std'], stats_moi['std'], f"{stats_moi['std'] - stats_goc['std']:+.2f}"),
            ("Phương sai (Var)", stats_goc['variance'], stats_moi['variance'], f"{stats_moi['variance'] - stats_goc['variance']:+.2f}"),
        ]

        for chi_so, g, m, d in danh_sach:
            self.tree.insert("", "end", values=(chi_so, g, m, d))

        # 4. Nhận xét định tính ngắn gọn
        delta_m = stats_moi['mean'] - stats_goc['mean']
        delta_s = stats_moi['std'] - stats_goc['std']
        nhan_xet_m = "Tăng sáng" if delta_m > 1 else ("Giảm sáng" if delta_m < -1 else "Độ sáng giữ nguyên")
        nhan_xet_s = "Tương phản tăng" if delta_s > 1 else ("Tương phản giảm" if delta_s < -1 else "Tương phản tương đương")

        self.lbl_danh_gia.config(
            text=f"💡 Đánh giá: {nhan_xet_m} (ΔMean={delta_m:+.1f}) | {nhan_xet_s} (ΔStd={delta_s:+.1f}) | Dải động: [{stats_moi['min']}..{stats_moi['max']}]"
        )

    def _ve_lai_histogram(self):
        if self.img_moi_cache is None:
            return

        self._cau_hinh_truc_hist()
        mode = self.che_do_hist.get()

        x = np.arange(256)

        if mode == "COLOR":
            # Vẽ 3 sóng màu Red, Green, Blue như ảnh tham khảo của studio
            hr, hg, hb = tinh_histogram_rgb(self.img_moi_cache)
            self.ax.fill_between(x, hr, color='#ff4d4f', alpha=0.45, label='R')
            self.ax.fill_between(x, hg, color='#52c41a', alpha=0.45, label='G')
            self.ax.fill_between(x, hb, color='#1890ff', alpha=0.45, label='B')

            self.ax.plot(x, hr, color='#ff7875', linewidth=0.9)
            self.ax.plot(x, hg, color='#95de64', linewidth=0.9)
            self.ax.plot(x, hb, color='#69c0ff', linewidth=0.9)

        elif mode == "GRAY":
            # Vẽ phân bố mức xám của ảnh kết quả
            h_gray = tinh_histogram_muc_xam(self.img_moi_cache)
            self.ax.fill_between(x, h_gray, color='#00b4d8', alpha=0.5)
            self.ax.plot(x, h_gray, color='#90e0ef', linewidth=1.0)

        elif mode == "COMPARE":
            # So sánh Trước (Gốc - xám mờ) và Sau (Kết quả - xanh ngọc)
            if self.img_goc_cache is not None:
                h_goc = tinh_histogram_muc_xam(self.img_goc_cache)
                self.ax.plot(x, h_goc, color='#8c93a0', linestyle="--", linewidth=1.0, label='Before')
            h_moi = tinh_histogram_muc_xam(self.img_moi_cache)
            self.ax.fill_between(x, h_moi, color='#4ade80', alpha=0.45)
            self.ax.plot(x, h_moi, color='#22c55e', linewidth=1.2, label='After')

        self.fig.tight_layout(pad=1.2)
        self.canvas_hist.draw()

    def dat_lai(self):
        self.img_goc_cache = None
        self.img_moi_cache = None
        self._cau_hinh_truc_hist()
        self.canvas_hist.draw()
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.lbl_danh_gia.config(
            text="Sẵn sàng: Hãy tải ảnh và kéo thanh trượt để xem biểu đồ và chỉ số phân tích."
        )
