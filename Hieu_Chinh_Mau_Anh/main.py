"""
Tên đề tài: HIỆU CHỈNH MÀU ẢNH BẰNG CÁC KÊNH RGB VÀ HSV KẾT HỢP BIẾN ĐỔI ĐỘ SÁNG, ĐỘ TƯƠNG PHẢN
Môn học: Xử lý ảnh (Image Processing)
Ngôn ngữ: Python 3
File thực thi chính: main.py
"""

import sys
import os

# Thêm thư mục gốc của đề tài vào sys.path để các module import thuận tiện
thu_muc_goc = os.path.dirname(os.path.abspath(__file__))
if thu_muc_goc not in sys.path:
    sys.path.insert(0, thu_muc_goc)

from giao_dien.cua_so_chinh import UngDungHieuChinhAnh


def kiem_tra_moi_truong():
    """Kiểm tra các thư viện tối thiểu trước khi khởi động giao diện."""
    try:
        import PIL
        import numpy
        import matplotlib
        import tkinter
    except ImportError as e:
        print(f"[LỖI CÀI ĐẶT]: Thiếu thư viện phụ thuộc: {e}")
        print("Vui lòng chạy lệnh sau trong Terminal để cài đặt:")
        print("pip install -r yeu_cau_thu_vien.txt")
        sys.exit(1)


def main():
    kiem_tra_moi_truong()
    app = UngDungHieuChinhAnh()
    app.mainloop()


if __name__ == "__main__":
    main()
