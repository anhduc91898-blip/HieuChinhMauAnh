"""
Module: xu_ly_hsv.py
Nhiệm vụ: Hiệu chỉnh các thông số trong không gian màu HSV (Hue, Saturation, Value).
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM CÓ SẴN (như cv2.cvtColor).
Sử dụng module chuyen_doi_mau.py tự xây dựng.
"""

import numpy as np
from xu_ly_anh.chuyen_doi_mau import rgb_sang_hsv, hsv_sang_rgb


def dieu_chinh_hsv(img_rgb, delta_h=0.0, ti_le_s=1.0, ti_le_v=1.0, delta_s=0.0, delta_v=0.0):
    """
    Hiệu chỉnh các thành phần Sắc độ (H), Độ bão hòa (S), Độ sáng (V).
    Quy trình:
        1. Chuyển đổi RGB sang HSV bằng thuật toán tự xây dựng.
        2. Biến đổi H: H' = (H + delta_h) mod 360
        3. Biến đổi S: S' = clip(S * ti_le_s + delta_s, 0.0, 1.0)
        4. Biến đổi V: V' = clip(V * ti_le_v + delta_v, 0.0, 1.0)
        5. Chuyển đổi HSV ngược về RGB bằng thuật toán tự xây dựng.

    Tham số:
        img_rgb: Mảng NumPy (H, W, 3), uint8.
        delta_h: Độ dời góc Sắc độ trong khoảng [-180, 180] độ.
        ti_le_s: Hệ số nhân độ bão hòa (mặc định 1.0, >1 tăng bão hòa, <1 giảm bão hòa).
        ti_le_v: Hệ số nhân độ sáng Value (mặc định 1.0).
        delta_s: Độ dời bão hòa cộng thêm trong khoảng [-1.0, 1.0].
        delta_v: Độ dời độ sáng Value cộng thêm trong khoảng [-1.0, 1.0].
    Trả về:
        Mảng NumPy (H, W, 3), uint8 biểu diễn ảnh RGB sau khi xử lý.
    """
    # Bước 1: Chuyển RGB sang HSV
    hsv = rgb_sang_hsv(img_rgb)

    h = hsv[:, :, 0]
    s = hsv[:, :, 1]
    v = hsv[:, :, 2]

    # Bước 2: Hiệu chỉnh H (Hue xoay tròn trên vòng tròn màu 0 - 360 độ)
    h_moi = np.mod(h + float(delta_h), 360.0)

    # Bước 3: Hiệu chỉnh S (Saturation giới hạn [0.0, 1.0])
    s_moi = np.clip(s * float(ti_le_s) + float(delta_s), 0.0, 1.0)

    # Bước 4: Hiệu chỉnh V (Value giới hạn [0.0, 1.0])
    v_moi = np.clip(v * float(ti_le_v) + float(delta_v), 0.0, 1.0)

    # Ghép lại mảng HSV đã biến đổi
    hsv_bien_doi = np.stack([h_moi, s_moi, v_moi], axis=2)

    # Bước 5: Chuyển HSV ngược về RGB
    img_rgb_ket_qua = hsv_sang_rgb(hsv_bien_doi)
    return img_rgb_ket_qua
