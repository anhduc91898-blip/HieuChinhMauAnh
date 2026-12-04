"""
Module: xu_ly_rgb.py
Nhiệm vụ: Tách các kênh màu R, G, B và hiệu chỉnh giá trị từng kênh màu.
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM CÓ SẴN (như cv2.split, cv2.merge).
"""

import numpy as np


def tach_kenh_rgb(img_rgb):
    """
    Tách 3 kênh màu Red, Green, Blue từ ảnh RGB ban đầu.
    Không sử dụng cv2.split(). Sử dụng chỉ số mảng NumPy tự nhiên:
        R = img[:, :, 0]
        G = img[:, :, 1]
        B = img[:, :, 2]

    Tham số:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu uint8.
    Trả về:
        Tuple (r, g, b): Ba mảng 2 chiều kích thước (H, W), kiểu uint8.
    """
    r = img_rgb[:, :, 0].copy()
    g = img_rgb[:, :, 1].copy()
    b = img_rgb[:, :, 2].copy()
    return r, g, b


def ghep_kenh_rgb(r, g, b):
    """
    Ghép 3 kênh màu đơn R, G, B thành ảnh màu RGB hoàn chỉnh.
    Không dùng cv2.merge().

    Tham số:
        r, g, b: Các mảng 2 chiều kích thước (H, W), kiểu uint8.
    Trả về:
        Mảng NumPy kích thước (H, W, 3), kiểu uint8.
    """
    # Ghép theo trục thứ 3 (axis=2)
    return np.stack([r, g, b], axis=2)


def tao_anh_don_sac(kenh, ten_kenh='R'):
    """
    Tạo ảnh màu hiển thị riêng biệt từng kênh để quan sát trực quan:
        Kênh Red:   [R, 0, 0]
        Kênh Green: [0, G, 0]
        Kênh Blue:  [0, 0, B]

    Tham số:
        kenh: Mảng 2 chiều (H, W) của kênh cần hiển thị.
        ten_kenh: 'R', 'G', hoặc 'B'.
    Trả về:
        Mảng NumPy (H, W, 3) có màu sắc tương ứng.
    """
    zeros = np.zeros_like(kenh)
    if ten_kenh.upper() == 'R':
        return np.stack([kenh, zeros, zeros], axis=2)
    elif ten_kenh.upper() == 'G':
        return np.stack([zeros, kenh, zeros], axis=2)
    elif ten_kenh.upper() == 'B':
        return np.stack([zeros, zeros, kenh], axis=2)
    else:
        raise ValueError("ten_kenh phải là 'R', 'G', hoặc 'B'")


def dieu_chinh_rgb(img_rgb, delta_r=0, delta_g=0, delta_b=0):
    """
    Hiệu chỉnh tăng/giảm giá trị của từng kênh màu R, G, B.
    Công thức toán học:
        R'(x, y) = clip(R(x, y) + delta_r, 0, 255)
        G'(x, y) = clip(G(x, y) + delta_g, 0, 255)
        B'(x, y) = clip(B(x, y) + delta_b, 0, 255)

    Tham số:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu uint8.
        delta_r: Độ dời kênh Đỏ (số nguyên trong khoảng [-255, 255]).
        delta_g: Độ dời kênh Xanh lá (số nguyên trong khoảng [-255, 255]).
        delta_b: Độ dời kênh Xanh dương (số nguyên trong khoảng [-255, 255]).
    Trả về:
        Mảng NumPy (H, W, 3), kiểu uint8 sau khi đã điều chỉnh.
    """
    # Ép kiểu float32 hoặc int32 để không bị tràn số khi cộng/trừ
    r, g, b = tach_kenh_rgb(img_rgb)

    r_moi = r.astype(np.int32) + int(delta_r)
    g_moi = g.astype(np.int32) + int(delta_g)
    b_moi = b.astype(np.int32) + int(delta_b)

    # Giới hạn giá trị trong khoảng hợp lệ [0, 255]
    r_clamped = np.clip(r_moi, 0, 255).astype(np.uint8)
    g_clamped = np.clip(g_moi, 0, 255).astype(np.uint8)
    b_clamped = np.clip(b_moi, 0, 255).astype(np.uint8)

    return ghep_kenh_rgb(r_clamped, g_clamped, b_clamped)
