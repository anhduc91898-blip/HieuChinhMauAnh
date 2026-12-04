"""
Chụp ảnh màn hình thực tế của giao diện ứng dụng với ảnh mẫu đã tải.
"""
import os
import sys
import time

thu_muc_goc = os.path.dirname(os.path.abspath(__file__))
if thu_muc_goc not in sys.path:
    sys.path.insert(0, thu_muc_goc)

from giao_dien.cua_so_chinh import UngDungHieuChinhAnh
from tien_ich.doc_anh import doc_hinh_anh
from PIL import ImageGrab

app = UngDungHieuChinhAnh()

# Nạp ảnh mẫu
duong_dan = os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_4_nhieu_mau_sac.png")
img_arr, info = doc_hinh_anh(duong_dan)
app.anh_goc = img_arr
app.thong_tin_anh = info
app.lbl_size_info.config(
    text=f"📐 {info['chieu_rong']} × {info['chieu_cao']} px | {info['dinh_dang']} | Tệp: {info['ten_file']}"
)
app.khung_hien_thi.cap_nhat_anh_goc(app.anh_goc, app.thong_tin_anh)

# Thiết lập một số thông số điều chỉnh thực tế
app.bang_dieu_khien.var_r.set(45)
app.bang_dieu_khien.var_b.set(-35)
app.bang_dieu_khien.var_hue.set(25.0)
app.bang_dieu_khien.var_sat.set(1.3)
app.bang_dieu_khien.var_brightness.set(20)
app.bang_dieu_khien.var_contrast.set(1.35)
app._thuc_thi_pipeline()

app.update_idletasks()
app.update()
time.sleep(0.5)

x = app.winfo_rootx()
y = app.winfo_rooty()
w = app.winfo_width()
h = app.winfo_height()

bbox = (x, y, x + w, y + h)
try:
    shot = ImageGrab.grab(bbox)
    file_ra = os.path.join(thu_muc_goc, "hinh_anh", "anh_giao_dien_thuc_te.png")
    shot.save(file_ra)
    print("Đã chụp và lưu ảnh giao diện thực tế tại:", file_ra)
except Exception as e:
    print("Lỗi chụp ảnh:", e)

app.destroy()
