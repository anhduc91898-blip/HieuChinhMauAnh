"""
Module: cua_so_chinh.py
Nhiệm vụ: Cửa sổ trung tâm điều phối toàn bộ ứng dụng theo bố cục chuẩn Studio:
- Khu vực 1 – Quản lý ảnh: Nút tải ảnh, Nút lưu ảnh, Nút khôi phục, Thông tin kích thước ảnh.
- Khu vực 2 – Hiển thị ảnh: Ảnh gốc, Ảnh sau xử lý, đặt cạnh nhau so sánh trực tiếp Before / After.
- Khu vực 3 – Điều chỉnh thông số: Tab RGB, Tab HSV, Tab Brightness & Contrast, thanh trượt thời gian thực.
- Khu vực 4 – Phân tích kết quả: Histogram đa kênh, Bảng thống kê mức sáng, So sánh chỉ số trước và sau xử lý.
"""

import time
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import numpy as np

from tien_ich.doc_anh import doc_hinh_anh
from tien_ich.luu_anh import luu_hinh_anh
from xu_ly_anh.xu_ly_rgb import dieu_chinh_rgb, tach_kenh_rgb, tao_anh_don_sac
from xu_ly_anh.xu_ly_hsv import dieu_chinh_hsv
from xu_ly_anh.dieu_chinh_do_sang import bien_doi_do_sang
from xu_ly_anh.dieu_chinh_do_tuong_phan import bien_doi_do_tuong_phan

from giao_dien.hien_thi_anh import KhungHienThiAnh
from giao_dien.bang_dieu_khien import BangDieuKhien
from giao_dien.bang_phan_tich import BangPhanTich


class UngDungHieuChinhAnh(tk.Tk):
    """
    Ứng dụng chính thiết kế Dark Theme chuẩn Studio biên tập ảnh chuyên nghiệp.
    """

    def __init__(self):
        super().__init__()

        self.title("PHOTO STUDIO - HIỆU CHỈNH MÀU RGB & HSV, BIẾN ĐỔI ĐỘ SÁNG & ĐỘ TƯƠNG PHẢN")
        self.geometry("1380x880")
        self.minsize(1150, 760)
        self.configure(bg="#181a1f")

        # Trạng thái dữ liệu ảnh
        self.anh_goc = None
        self.anh_sau_xu_ly = None
        self.thong_tin_anh = {}

        # Bộ đệm debounce giúp thanh trượt mượt mà
        self._timer_cap_nhat = None

        self._cai_dat_phong_cach_dark()
        self._khoi_tao_giao_dien()

    def _cai_dat_phong_cach_dark(self):
        self.style = ttk.Style(self)
        try:
            self.style.theme_use("clam")
        except Exception:
            pass

        # Cấu hình giao diện nền tối sang trọng
        self.style.configure(".", background="#181a1f", foreground="#e2e8f0", font=("Segoe UI", 9))
        self.style.configure("TFrame", background="#181a1f")
        self.style.configure("Workspace.TFrame", background="#131518")

        # Cấu hình Tab Notebook
        self.style.configure("TNotebook", background="#181a1f", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#262a33", foreground="#94a3b8", padding=[12, 6], font=("Segoe UI", 9, "bold"))
        self.style.map("TNotebook.Tab",
            background=[("selected", "#007acc"), ("active", "#333945")],
            foreground=[("selected", "#ffffff"), ("active", "#ffffff")]
        )

        # Cấu hình thanh trượt Scale
        self.style.configure("Horizontal.TScale", background="#20232a", troughcolor="#121417")

        # Cấu hình Treeview thống kê
        self.style.configure(
            "Treeview",
            background="#16181d",
            foreground="#e2e8f0",
            fieldbackground="#16181d",
            rowheight=22,
            font=("Segoe UI", 8)
        )
        self.style.configure(
            "Treeview.Heading",
            background="#262b34",
            foreground="#ffffff",
            font=("Segoe UI", 8, "bold"),
            relief="flat"
        )
        self.style.map("Treeview", background=[("selected", "#007acc")])

    def _khoi_tao_giao_dien(self):
        # ==================== KHU VỰC 1: QUẢN LÝ ẢNH (TOP TOOLBAR) ====================
        self._tao_khu_vuc_1_quan_ly_anh()

        # ==================== THÂN CHÍNH: KHU VỰC 2 & KHU VỰC 3, 4 ====================
        khung_than = tk.Frame(self, bg="#181a1f")
        khung_than.pack(fill=tk.BOTH, expand=True, padx=8, pady=4)

        # Chia 2 cột: Cột trái (Khu vực 2 - Hiển thị ảnh), Cột phải (Sidebar - Khu vực 4 & 3)
        khung_than.columnconfigure(0, weight=6)  # Viewport chiếm 60%
        khung_than.columnconfigure(1, weight=4)  # Sidebar chiếm 40%
        khung_than.rowconfigure(0, weight=1)

        # KHU VỰC 2: HIỂN THỊ ẢNH (BEFORE / AFTER SIDE BY SIDE)
        self.khung_hien_thi = KhungHienThiAnh(khung_than, callback_reset=self.xu_ly_khoi_phuc)
        self.khung_hien_thi.grid(row=0, column=0, sticky="nsew", padx=(0, 4))

        # SIDEBAR BÊN PHẢI (CHỨA KHU VỰC 4 VÀ KHU VỰC 3)
        khung_sidebar = tk.Frame(khung_than, bg="#20232a", bd=1, relief="solid")
        khung_sidebar.grid(row=0, column=1, sticky="nsew", padx=(4, 0))
        khung_sidebar.columnconfigure(0, weight=1)
        khung_sidebar.rowconfigure(0, weight=4)  # Khu vực 4: Histogram & Thống kê
        khung_sidebar.rowconfigure(1, weight=6)  # Khu vực 3: Tab RGB, HSV, B&C

        # KHU VỰC 4: PHÂN TÍCH KẾT QUẢ (HISTOGRAM & BẢNG THỐNG KÊ SO SÁNH)
        self.bang_phan_tich = BangPhanTich(khung_sidebar)
        self.bang_phan_tich.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

        # Vách ngăn thẩm mỹ
        tk.Frame(khung_sidebar, height=2, bg="#2c3038").grid(row=0, column=0, sticky="sew")

        # KHU VỰC 3: ĐIỀU CHỈNH THÔNG SỐ (TAB RGB, TAB HSV, TAB BRIGHTNESS & CONTRAST)
        self.bang_dieu_khien = BangDieuKhien(khung_sidebar, callback_thay_doi=self._yeu_cau_cap_nhat_anh)
        self.bang_dieu_khien.grid(row=1, column=0, sticky="nsew", padx=2, pady=(4, 2))

        # ==================== THANH TRẠNG THÁI STATUS BAR ====================
        self.thanh_trang_thai = tk.Label(
            self,
            text="Trạng thái: Sẵn sàng. Vui lòng nhấn 'Tải ảnh' để bắt đầu làm việc.",
            bg="#121417",
            fg="#8c93a0",
            font=("Segoe UI", 9),
            anchor="w",
            padx=10,
            pady=3
        )
        self.thanh_trang_thai.pack(side=tk.BOTTOM, fill=tk.X)

    # ========================== KHU VỰC 1: QUẢN LÝ ẢNH ==========================
    def _tao_khu_vuc_1_quan_ly_anh(self):
        khung_top = tk.Frame(self, bg="#20232a", height=50, padx=10, pady=6)
        khung_top.pack(fill=tk.X, side=tk.TOP)

        # 1. Logo / Tiêu đề ứng dụng
        lbl_logo = tk.Label(
            khung_top,
            text="📸 PHOTO STUDIO",
            font=("Segoe UI", 11, "bold"),
            bg="#20232a",
            fg="#38bdf8"
        )
        lbl_logo.pack(side=tk.LEFT, padx=(0, 16))

        # 2. Nút Tải ảnh
        btn_tai_anh = tk.Button(
            khung_top,
            text="📂 Tải ảnh",
            font=("Segoe UI", 9, "bold"),
            bg="#2d333b",
            fg="#e2e8f0",
            activebackground="#3b424f",
            activeforeground="#ffffff",
            bd=0,
            padx=14,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=self.xu_ly_tai_anh
        )
        btn_tai_anh.pack(side=tk.LEFT, padx=4)

        # 3. Nút Khôi phục
        btn_khoi_phuc = tk.Button(
            khung_top,
            text="↺ Khôi phục",
            font=("Segoe UI", 9, "bold"),
            bg="#2d333b",
            fg="#e2e8f0",
            activebackground="#3b424f",
            activeforeground="#ffffff",
            bd=0,
            padx=14,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=self.xu_ly_khoi_phuc
        )
        btn_khoi_phuc.pack(side=tk.LEFT, padx=4)

        # 4. Thông tin kích thước ảnh (Hiển thị ngay trên Khu vực 1)
        self.lbl_size_info = tk.Label(
            khung_top,
            text="[Chưa nạp ảnh]",
            font=("Consolas", 9),
            bg="#16181d",
            fg="#94a3b8",
            padx=10,
            pady=4,
            bd=1,
            relief="solid"
        )
        self.lbl_size_info.pack(side=tk.LEFT, padx=12)

        # 5. Nút Thoát
        btn_thoat = tk.Button(
            khung_top,
            text="Thoát",
            font=("Segoe UI", 9),
            bg="#2d333b",
            fg="#94a3b8",
            activebackground="#ef4444",
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=self.destroy
        )
        btn_thoat.pack(side=tk.RIGHT, padx=4)

        # 6. Nút Lưu ảnh (Nổi bật màu xanh dương như trong ảnh mẫu)
        btn_luu_anh = tk.Button(
            khung_top,
            text="💾 Lưu ảnh",
            font=("Segoe UI", 9, "bold"),
            bg="#007acc",
            fg="#ffffff",
            activebackground="#0098ff",
            activeforeground="#ffffff",
            bd=0,
            padx=18,
            pady=5,
            relief="flat",
            cursor="hand2",
            command=self.xu_ly_luu_anh
        )
        btn_luu_anh.pack(side=tk.RIGHT, padx=6)

    # ========================== XỬ LÝ SỰ KIỆN QUẢN LÝ ẢNH ==========================
    def xu_ly_tai_anh(self):
        danh_sach_dinh_dang = [
            ("Tệp hình ảnh (*.png;*.jpg;*.jpeg;*.bmp)", "*.png;*.jpg;*.jpeg;*.bmp"),
            ("PNG Image (*.png)", "*.png"),
            ("JPEG Image (*.jpg;*.jpeg)", "*.jpg;*.jpeg"),
            ("Bitmap Image (*.bmp)", "*.bmp"),
            ("Tất cả tệp (*.*)", "*.*")
        ]

        thu_muc_mac_dinh = os.path.join(os.path.dirname(__file__), "..", "hinh_anh", "anh_goc")
        if not os.path.exists(thu_muc_mac_dinh):
            thu_muc_mac_dinh = os.getcwd()

        duong_dan = filedialog.askopenfilename(
            title="Chọn ảnh nguồn để xử lý",
            initialdir=thu_muc_mac_dinh,
            filetypes=danh_sach_dinh_dang
        )

        if not duong_dan:
            return

        try:
            img_arr, thong_tin = doc_hinh_anh(duong_dan)
            self.anh_goc = img_arr
            self.thong_tin_anh = thong_tin

            # Cập nhật thông tin kích thước ở Khu vực 1
            w = thong_tin['chieu_rong']
            h = thong_tin['chieu_cao']
            dung_luong = thong_tin['dung_luong_kb']
            dinh_dang = thong_tin['dinh_dang']
            self.lbl_size_info.config(
                text=f"📐 {w} × {h} px | {dinh_dang} | {dung_luong} KB | Tệp: {thong_tin['ten_file']}"
            )

            # Cập nhật khung hiển thị ảnh
            self.khung_hien_thi.cap_nhat_anh_goc(self.anh_goc, self.thong_tin_anh)

            # Đặt lại thanh trượt và tính toán
            self.bang_dieu_khien.dat_lai_tat_ca()
            self._thuc_thi_pipeline()

            self.thanh_trang_thai.config(
                text=f"Đã mở tệp: {thong_tin['ten_file']} ({w}x{h} px). Sẵn sàng điều chỉnh các thông số."
            )
        except Exception as e:
            messagebox.showerror("Lỗi mở ảnh", f"Không thể đọc file ảnh:\n{str(e)}")

    def xu_ly_luu_anh(self):
        if self.anh_sau_xu_ly is None:
            messagebox.showwarning("Cảnh báo", "Chưa có ảnh kết quả để lưu. Vui lòng tải ảnh trước!")
            return

        thu_muc_mac_dinh = os.path.join(os.path.dirname(__file__), "..", "hinh_anh", "anh_da_xu_ly")
        os.makedirs(thu_muc_mac_dinh, exist_ok=True)

        ten_mac_dinh = "ket_qua_" + self.thong_tin_anh.get('ten_file', 'anh_moi.png')
        danh_sach_dinh_dang = [
            ("PNG Image (*.png)", "*.png"),
            ("JPEG Image (*.jpg)", "*.jpg"),
            ("Bitmap Image (*.bmp)", "*.bmp")
        ]

        duong_dan_luu = filedialog.asksaveasfilename(
            title="Chọn vị trí lưu ảnh sau xử lý",
            initialdir=thu_muc_mac_dinh,
            initialfile=ten_mac_dinh,
            filetypes=danh_sach_dinh_dang,
            defaultextension=".png"
        )

        if not duong_dan_luu:
            return

        if os.path.abspath(duong_dan_luu) == os.path.abspath(self.thong_tin_anh.get('duong_dan', '')):
            xac_nhan = messagebox.askyesno(
                "Cảnh báo ghi đè",
                "Đường dẫn lưu trùng với ẢNH GỐC!\nBạn có chắc muốn ghi đè lên ảnh gốc không?"
            )
            if not xac_nhan:
                return

        thanh_cong, thong_diep = luu_hinh_anh(self.anh_sau_xu_ly, duong_dan_luu, ghi_de=True)
        if thanh_cong:
            messagebox.showinfo("Thành công", thong_diep)
            self.thanh_trang_thai.config(text=f"Đã lưu ảnh thành công: {os.path.basename(duong_dan_luu)}")
        else:
            messagebox.showerror("Lỗi lưu ảnh", thong_diep)

    def xu_ly_khoi_phuc(self):
        if self.anh_goc is None:
            return
        self.bang_dieu_khien.dat_lai_tat_ca()
        self._thuc_thi_pipeline()
        self.thanh_trang_thai.config(text="Đã khôi phục toàn bộ thông số về mặc định ban đầu.")

    # ========================== PIPELINE XỬ LÝ TOÁN HỌC ==========================
    def _yeu_cau_cap_nhat_anh(self):
        if self._timer_cap_nhat is not None:
            self.after_cancel(self._timer_cap_nhat)
        self._timer_cap_nhat = self.after(30, self._thuc_thi_pipeline)

    def _thuc_thi_pipeline(self):
        if self.anh_goc is None:
            return

        t_start = time.time()
        params = self.bang_dieu_khien.lay_tham_so()
        anh_hien_tai = self.anh_goc.copy()

        # Định nghĩa các phép biến đổi tự xây dựng
        def fn_rgb(img):
            if params['r'] != 0 or params['g'] != 0 or params['b'] != 0:
                return dieu_chinh_rgb(img, delta_r=params['r'], delta_g=params['g'], delta_b=params['b'])
            return img

        def fn_hsv(img):
            if abs(params['hue']) > 0.01 or abs(params['sat'] - 1.0) > 0.01 or abs(params['val'] - 1.0) > 0.01:
                return dieu_chinh_hsv(img, delta_h=params['hue'], ti_le_s=params['sat'], ti_le_v=params['val'])
            return img

        def fn_sang(img):
            if params['brightness'] != 0:
                return bien_doi_do_sang(img, beta=params['brightness'])
            return img

        def fn_tuong_phan(img):
            if abs(params['contrast'] - 1.0) > 0.001:
                return bien_doi_do_tuong_phan(img, alpha=params['contrast'])
            return img

        # Thứ tự áp dụng Pipeline
        thu_tu = params['thu_tu']
        if thu_tu == "RGB -> HSV -> BRIGHTNESS -> CONTRAST":
            anh_hien_tai = fn_rgb(anh_hien_tai)
            anh_hien_tai = fn_hsv(anh_hien_tai)
            anh_hien_tai = fn_sang(anh_hien_tai)
            anh_hien_tai = fn_tuong_phan(anh_hien_tai)
        elif thu_tu == "BRIGHTNESS -> CONTRAST -> RGB -> HSV":
            anh_hien_tai = fn_sang(anh_hien_tai)
            anh_hien_tai = fn_tuong_phan(anh_hien_tai)
            anh_hien_tai = fn_rgb(anh_hien_tai)
            anh_hien_tai = fn_hsv(anh_hien_tai)
        elif thu_tu == "HSV -> RGB -> BRIGHTNESS -> CONTRAST":
            anh_hien_tai = fn_hsv(anh_hien_tai)
            anh_hien_tai = fn_rgb(anh_hien_tai)
            anh_hien_tai = fn_sang(anh_hien_tai)
            anh_hien_tai = fn_tuong_phan(anh_hien_tai)
        elif thu_tu == "CONTRAST -> BRIGHTNESS -> RGB -> HSV":
            anh_hien_tai = fn_tuong_phan(anh_hien_tai)
            anh_hien_tai = fn_sang(anh_hien_tai)
            anh_hien_tai = fn_rgb(anh_hien_tai)
            anh_hien_tai = fn_hsv(anh_hien_tai)

        # Chế độ xem kênh đơn sắc nếu có
        che_do = params.get('che_do_kenh', 'FULL')
        if che_do != "FULL":
            r, g, b = tach_kenh_rgb(anh_hien_tai)
            if che_do == "R_ONLY":
                anh_hien_tai = tao_anh_don_sac(r, 'R')
            elif che_do == "G_ONLY":
                anh_hien_tai = tao_anh_don_sac(g, 'G')
            elif che_do == "B_ONLY":
                anh_hien_tai = tao_anh_don_sac(b, 'B')

        self.anh_sau_xu_ly = anh_hien_tai

        # Cập nhật Khu vực 2: Khung hiển thị ảnh
        self.khung_hien_thi.cap_nhat_anh_moi(self.anh_sau_xu_ly)

        # Cập nhật Khu vực 4: Histogram & Bảng thống kê so sánh
        self.bang_phan_tich.cap_nhat_phan_tich(self.anh_goc, self.anh_sau_xu_ly)

        thoi_gian_ms = (time.time() - t_start) * 1000
        self.thanh_trang_thai.config(
            text=f"Thời gian tính toán thuật toán tự lập trình: {thoi_gian_ms:.1f} ms | Kích thước: {self.anh_sau_xu_ly.shape[1]}x{self.anh_sau_xu_ly.shape[0]} px"
        )
