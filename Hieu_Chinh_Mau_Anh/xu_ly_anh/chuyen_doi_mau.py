"""
Module: chuyen_doi_mau.py
Nhiệm vụ: Chuyển đổi giữa các không gian màu (RGB sang Grayscale, RGB sang HSV, HSV sang RGB).
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM CÓ SẴN (như cv2.cvtColor, PIL convert, v.v.).
Mọi công thức toán học được lập trình tường minh bằng Python và NumPy.
"""

import numpy as np


def rgb_sang_gray(img_rgb):
    """
    Chuyển đổi ảnh màu RGB sang ảnh mức xám (Grayscale).
    Công thức chuẩn truyền hình (ITU-R BT.601):
        Gray = 0.299 * R + 0.587 * G + 0.114 * B

    Tham số:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu dữ liệu uint8.
    Trả về:
        Mảng NumPy kích thước (H, W), kiểu dữ liệu uint8 (giá trị 0 - 255).
    """
    if len(img_rgb.shape) == 2:
        # Nếu đã là ảnh xám thì trả về nguyên bản
        return img_rgb.copy()

    # Tách 3 kênh màu R, G, B ở dạng số thực float để tính toán không bị tràn số
    r = img_rgb[:, :, 0].astype(np.float32)
    g = img_rgb[:, :, 1].astype(np.float32)
    b = img_rgb[:, :, 2].astype(np.float32)

    # Áp dụng công thức trọng số theo độ nhạy thị giác người
    gray = 0.299 * r + 0.587 * g + 0.114 * b

    # Làm tròn và giới hạn trong khoảng [0, 255], chuyển về kiểu uint8
    gray_clamped = np.clip(np.round(gray), 0, 255).astype(np.uint8)
    return gray_clamped


def rgb_sang_hsv(img_rgb):
    """
    Chuyển đổi ảnh RGB sang không gian màu HSV.
    Công thức toán học tự xây dựng:
        1. Chuẩn hóa R, G, B về đoạn [0, 1]:
           r' = R / 255.0, g' = G / 255.0, b' = B / 255.0
        2. C_max = max(r', g', b')
           C_min = min(r', g', b')
           Delta = C_max - C_min
        3. Tính Sắc độ (Hue - H trong khoảng [0, 360)):
           - Nếu Delta == 0: H = 0
           - Nếu C_max == r': H = 60 * ((g' - b') / Delta mod 6)
           - Nếu C_max == g': H = 60 * ((b' - r') / Delta + 2)
           - Nếu C_max == b': H = 60 * ((r' - g') / Delta + 4)
        4. Tính Độ bão hòa (Saturation - S trong khoảng [0, 1]):
           - Nếu C_max == 0: S = 0
           - Ngược lại: S = Delta / C_max
        5. Tính Độ sáng (Value - V trong khoảng [0, 1]):
           - V = C_max

    Tham số:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu uint8.
    Trả về:
        hsv: Mảng NumPy kích thước (H, W, 3), kiểu float32:
             - Kênh 0 (H): [0, 360)
             - Kênh 1 (S): [0, 1]
             - Kênh 2 (V): [0, 1]
    """
    # Chuẩn hóa giá trị RGB về khoảng [0, 1]
    rgb_norm = img_rgb.astype(np.float32) / 255.0
    r = rgb_norm[:, :, 0]
    g = rgb_norm[:, :, 1]
    b = rgb_norm[:, :, 2]

    # Tính C_max, C_min và Delta = C_max - C_min
    c_max = np.maximum(np.maximum(r, g), b)
    c_min = np.minimum(np.minimum(r, g), b)
    delta = c_max - c_min

    # Khởi tạo mảng H, S, V cùng kích thước với ảnh
    h = np.zeros_like(c_max, dtype=np.float32)
    s = np.zeros_like(c_max, dtype=np.float32)
    v = c_max.copy()

    # Tránh chia cho 0 khi tính H và S
    # Mask cho các điểm ảnh có Delta > 0 (không phải màu xám/đen/trắng)
    mask_delta = delta > 1e-6
    # Mask cho các điểm ảnh có C_max > 0 (không phải màu đen tuyệt đối)
    mask_cmax = c_max > 1e-6

    # 1. Tính S (Saturation)
    s[mask_cmax] = delta[mask_cmax] / c_max[mask_cmax]

    # 2. Tính H (Hue)
    # Trường hợp C_max == r
    mask_r = mask_delta & (c_max == r)
    h[mask_r] = 60.0 * (((g[mask_r] - b[mask_r]) / delta[mask_r]) % 6.0)

    # Trường hợp C_max == g
    mask_g = mask_delta & (~mask_r) & (c_max == g)
    h[mask_g] = 60.0 * (((b[mask_g] - r[mask_g]) / delta[mask_g]) + 2.0)

    # Trường hợp C_max == b
    mask_b = mask_delta & (~mask_r) & (~mask_g)
    h[mask_b] = 60.0 * (((r[mask_b] - g[mask_b]) / delta[mask_b]) + 4.0)

    # Đảm bảo H nằm hoàn toàn trong [0, 360)
    h = np.mod(h, 360.0)

    # Ghép 3 kênh thành mảng HSV
    hsv = np.stack([h, s, v], axis=2)
    return hsv


def hsv_sang_rgb(img_hsv):
    """
    Chuyển đổi ảnh HSV sang không gian màu RGB.
    Công thức toán học tự xây dựng:
        H trong [0, 360), S trong [0, 1], V trong [0, 1]
        C = V * S               (Chroma)
        X = C * (1 - |(H / 60) mod 2 - 1|)
        m = V - C

        Dựa vào khoảng của góc H:
        - 0   <= H < 60 :  (r', g', b') = (C, X, 0)
        - 60  <= H < 120:  (r', g', b') = (X, C, 0)
        - 120 <= H < 180:  (r', g', b') = (0, C, X)
        - 180 <= H < 240:  (r', g', b') = (0, X, C)
        - 240 <= H < 300:  (r', g', b') = (X, 0, C)
        - 300 <= H < 360:  (r', g', b') = (C, 0, X)

        Cuối cùng:
        R = (r' + m) * 255
        G = (g' + m) * 255
        B = (b' + m) * 255
        Giới hạn giá trị trong đoạn [0, 255] và chuyển về uint8.

    Tham số:
        img_hsv: Mảng NumPy kích thước (H, W, 3), kiểu float32.
    Trả về:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu uint8.
    """
    h = np.mod(img_hsv[:, :, 0], 360.0)
    s = np.clip(img_hsv[:, :, 1], 0.0, 1.0)
    v = np.clip(img_hsv[:, :, 2], 0.0, 1.0)

    c = v * s
    h_prime = h / 60.0
    x = c * (1.0 - np.abs(np.mod(h_prime, 2.0) - 1.0))
    m = v - c

    r_prime = np.zeros_like(h, dtype=np.float32)
    g_prime = np.zeros_like(h, dtype=np.float32)
    b_prime = np.zeros_like(h, dtype=np.float32)

    # Phân 6 vùng theo góc H
    mask0 = (0.0 <= h_prime) & (h_prime < 1.0)
    mask1 = (1.0 <= h_prime) & (h_prime < 2.0)
    mask2 = (2.0 <= h_prime) & (h_prime < 3.0)
    mask3 = (3.0 <= h_prime) & (h_prime < 4.0)
    mask4 = (4.0 <= h_prime) & (h_prime < 5.0)
    mask5 = (5.0 <= h_prime) & (h_prime < 6.0)

    # Vùng 0: 0 <= H < 60
    r_prime[mask0] = c[mask0]
    g_prime[mask0] = x[mask0]

    # Vùng 1: 60 <= H < 120
    r_prime[mask1] = x[mask1]
    g_prime[mask1] = c[mask1]

    # Vùng 2: 120 <= H < 180
    g_prime[mask2] = c[mask2]
    b_prime[mask2] = x[mask2]

    # Vùng 3: 180 <= H < 240
    g_prime[mask3] = x[mask3]
    b_prime[mask3] = c[mask3]

    # Vùng 4: 240 <= H < 300
    r_prime[mask4] = x[mask4]
    b_prime[mask4] = c[mask4]

    # Vùng 5: 300 <= H < 360
    r_prime[mask5] = c[mask5]
    b_prime[mask5] = x[mask5]

    # Cộng bù giá trị m và nhân 255 để chuyển về dải 8-bit [0, 255]
    r = (r_prime + m) * 255.0
    g = (g_prime + m) * 255.0
    b = (b_prime + m) * 255.0

    # Giới hạn trong khoảng [0, 255] và ép kiểu sang uint8
    r_clamped = np.clip(np.round(r), 0, 255).astype(np.uint8)
    g_clamped = np.clip(np.round(g), 0, 255).astype(np.uint8)
    b_clamped = np.clip(np.round(b), 0, 255).astype(np.uint8)

    img_rgb = np.stack([r_clamped, g_clamped, b_clamped], axis=2)
    return img_rgb
