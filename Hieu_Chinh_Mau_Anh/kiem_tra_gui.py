"""
Kiểm tra tính tương thích và vận hành của giao diện Tkinter UngDungHieuChinhAnh trong môi trường không tương tác.
"""

import os
import sys

thu_muc_goc = os.path.dirname(os.path.abspath(__file__))
if thu_muc_goc not in sys.path:
    sys.path.insert(0, thu_muc_goc)

from giao_dien.cua_so_chinh import UngDungHieuChinhAnh
from tien_ich.doc_anh import doc_hinh_anh

print("Khởi tạo UngDungHieuChinhAnh...")
app = UngDungHieuChinhAnh()

# Giả lập nạp ảnh mẫu
duong_dan_anh = os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_4_nhieu_mau_sac.png")
img_arr, thong_tin = doc_hinh_anh(duong_dan_anh)
app.anh_goc = img_arr
app.thong_tin_anh = thong_tin
app.khung_hien_thi.cap_nhat_anh_goc(app.anh_goc, app.thong_tin_anh)

# Thử nghiệm thực thi pipeline
app._thuc_thi_pipeline()

# Cập nhật GUI 1 frame
app.update_idletasks()
app.update()

print("Kiểm tra GUI thành công! Tiêu đề:", app.title())
app.destroy()
print("Đã giải phóng tài nguyên GUI an toàn.")
