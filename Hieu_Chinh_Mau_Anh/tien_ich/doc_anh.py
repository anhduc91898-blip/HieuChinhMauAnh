"""
Module: doc_anh.py
Nhiệm vụ: Đọc hình ảnh từ đĩa cứng bằng Pillow và chuyển đổi thành mảng NumPy uint8 chuẩn RGB.
Hỗ trợ các định dạng: .jpg, .jpeg, .png, .bmp.
"""

import os
from PIL import Image
import numpy as np


def doc_hinh_anh(duong_dan_file):
    """
    Đọc file ảnh từ đường dẫn, chuẩn hóa về hệ màu RGB 3 kênh.

    Tham số:
        duong_dan_file: Đường dẫn tuyệt đối hoặc tương đối tới file ảnh.
    Trả về:
        Tuple (img_array, thong_tin_anh):
            - img_array: Mảng NumPy kích thước (H, W, 3), dtype uint8.
            - thong_tin_anh: Dictionary chứa thông số tệp (tên, kích thước, định dạng, dung lượng).
    """
    if not os.path.exists(duong_dan_file):
        raise FileNotFoundError(f"Không tìm thấy file ảnh: {duong_dan_file}")

    # Đọc ảnh bằng Pillow
    with Image.open(duong_dan_file) as img:
        # Nếu là ảnh RGBA (PNG có kênh trong suốt), chuyển về RGB
        if img.mode != 'RGB':
            img_rgb = img.convert('RGB')
        else:
            img_rgb = img.copy()

        # Chuyển đổi thành mảng NumPy
        img_array = np.array(img_rgb, dtype=np.uint8)

        # Lấy thông số kích thước và dung lượng
        chieu_cao, chieu_rong = img_array.shape[0], img_array.shape[1]
        so_kenh = img_array.shape[2] if len(img_array.shape) == 3 else 1
        dung_luong_bytes = os.path.getsize(duong_dan_file)
        dung_luong_kb = round(dung_luong_bytes / 1024, 2)

        thong_tin = {
            'duong_dan': duong_dan_file,
            'ten_file': os.path.basename(duong_dan_file),
            'chieu_rong': chieu_rong,
            'chieu_cao': chieu_cao,
            'so_kenh': so_kenh,
            'dinh_dang': img.format if img.format else os.path.splitext(duong_dan_file)[1].upper().replace('.', ''),
            'dung_luong_kb': dung_luong_kb
        }

    return img_array, thong_tin
