"""
Module: dieu_chinh_do_tuong_phan.py
Nhiệm vụ: Biến đổi độ tương phản của ảnh quanh mức xám trung tâm 128.
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM TỰ ĐỘNG CÓ SẴN.
"""

import numpy as np


def bien_doi_do_tuong_phan(img_array, alpha=1.0):
    """
    Điều chỉnh độ tương phản của hình ảnh quanh mức xám trung tâm 128.
    Công thức toán học:
        I'(x, y) = clip(alpha * (I(x, y) - 128) + 128, 0, 255)

    Ý nghĩa:
        - alpha > 1: Giãn khoảng cách giữa các mức xám so với 128 (vùng sáng sáng hơn, vùng tối tối hơn -> tăng độ tương phản).
        - 0 < alpha < 1: Co cụm các mức xám về gần 128 (ảnh trở nên nhờ nhạt, mờ nhạt -> giảm độ tương phản).
        - alpha = 1: Độ tương phản được giữ nguyên.
        - alpha = 0: Toàn bộ ảnh trở thành màu xám đồng nhất mức 128.

    Tham số:
        img_array: Mảng NumPy kích thước (H, W, 3) hoặc (H, W), kiểu uint8.
        alpha: Hệ số tương phản (số thực, thông thường trong khoảng [0.0, 3.0]).
    Trả về:
        Mảng NumPy cùng kích thước, kiểu uint8 được giới hạn trong [0, 255].
    """
    # Ép kiểu float32 để tính toán chính xác số thực
    img_float = img_array.astype(np.float32)

    # Áp dụng công thức biến đổi độ tương phản tâm 128
    img_bien_doi = float(alpha) * (img_float - 128.0) + 128.0

    # Giới hạn giá trị trong đoạn [0, 255] và ép kiểu về uint8
    img_ket_qua = np.clip(np.round(img_bien_doi), 0, 255).astype(np.uint8)
    return img_ket_qua
