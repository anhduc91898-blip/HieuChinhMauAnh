"""
Module: dieu_chinh_do_sang.py
Nhiệm vụ: Biến đổi độ sáng của ảnh theo công thức toán học tự lập trình.
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM TỰ ĐỘNG CÓ SẴN.
"""

import numpy as np


def bien_doi_do_sang(img_array, beta=0):
    """
    Điều chỉnh độ sáng của hình ảnh theo phép toán cộng tuyến tính.
    Công thức toán học:
        I'(x, y) = clip(I(x, y) + beta, 0, 255)

    Ý nghĩa:
        - beta > 0: Toàn bộ mức sáng dịch chuyển sang phải (ảnh sáng hơn).
        - beta < 0: Toàn bộ mức sáng dịch chuyển sang trái (ảnh tối hơn).
        - beta = 0: Ảnh không thay đổi.

    Tham số:
        img_array: Mảng NumPy kích thước (H, W, 3) hoặc (H, W), kiểu uint8.
        beta: Giá trị độ sáng điều chỉnh (số nguyên hoặc số thực trong khoảng [-255, 255]).
    Trả về:
        Mảng NumPy cùng kích thước, kiểu uint8 với giá trị được giới hạn trong [0, 255].
    """
    # Chuyển đổi sang float32 hoặc int32 để tránh hiện tượng tràn số nguyên 8-bit (overflow)
    img_float = img_array.astype(np.float32)

    # Thực hiện phép cộng độ sáng từng điểm ảnh theo công thức
    img_sang = img_float + float(beta)

    # Giới hạn giá trị trong khoảng hợp lệ [0, 255] và chuyển về uint8
    img_ket_qua = np.clip(np.round(img_sang), 0, 255).astype(np.uint8)
    return img_ket_qua
