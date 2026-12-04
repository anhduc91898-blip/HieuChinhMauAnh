"""
Module: luu_anh.py
Nhiệm vụ: Lưu hình ảnh sau xử lý ra đĩa cứng dưới định dạng JPG, JPEG hoặc PNG.
Kiểm tra an toàn ghi đè tệp tin và thông báo trạng thái.
"""

import os
from PIL import Image
import numpy as np


def luu_hinh_anh(img_array, duong_dan_luu, ghi_de=False):
    """
    Lưu mảng NumPy thành file ảnh trên máy tính.

    Tham số:
        img_array: Mảng NumPy (H, W, 3) kiểu uint8.
        duong_dan_luu: Đường dẫn file đích (ví dụ: 'anh_da_xu_ly/ket_qua.png').
        ghi_de: True nếu cho phép ghi đè lên file đã tồn tại.
    Trả về:
        Tuple (thanh_cong, thong_diep):
            - thanh_cong: True nếu lưu thành công, False nếu có lỗi hoặc bị hủy.
            - thong_diep: Chuỗi văn bản mô tả kết quả.
    """
    try:
        if os.path.exists(duong_dan_luu) and not ghi_de:
            return False, f"Tệp đã tồn tại: {duong_dan_luu}. Vui lòng chọn tên khác hoặc xác nhận ghi đè!"

        # Tạo thư mục chứa nếu chưa có
        thu_muc_cha = os.path.dirname(duong_dan_luu)
        if thu_muc_cha and not os.path.exists(thu_muc_cha):
            os.makedirs(thu_muc_cha, exist_ok=True)

        # Chuyển mảng NumPy sang đối tượng PIL Image
        img_pil = Image.fromarray(img_array.astype(np.uint8))

        # Lưu ảnh với chất lượng tốt nhất
        duoi_mo_rong = os.path.splitext(duong_dan_luu)[1].lower()
        if duoi_mo_rong in ['.jpg', '.jpeg']:
            img_pil.save(duong_dan_luu, format='JPEG', quality=95)
        elif duoi_mo_rong == '.png':
            img_pil.save(duong_dan_luu, format='PNG', optimize=True)
        elif duoi_mo_rong == '.bmp':
            img_pil.save(duong_dan_luu, format='BMP')
        else:
            img_pil.save(duong_dan_luu)

        return True, f"Lưu ảnh thành công tại: {duong_dan_luu}"

    except Exception as e:
        return False, f"Lỗi khi lưu ảnh: {str(e)}"
