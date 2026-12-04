"""
Module: thong_ke_muc_sang.py
Nhiệm vụ: Tự lập trình tính toán các chỉ số thống kê mức sáng của hình ảnh trên ảnh mức xám:
          1. Giá trị trung bình (Mean)
          2. Giá trị nhỏ nhất (Minimum)
          3. Giá trị lớn nhất (Maximum)
          4. Độ lệch chuẩn (Standard Deviation)
          5. Phương sai (Variance)
          6. Trung vị (Median)
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM TỰ ĐỘNG THỐNG KÊ CỦA THƯ VIỆN ĐỒ HỌA.
"""

import math
import numpy as np
from xu_ly_anh.chuyen_doi_mau import rgb_sang_gray
from xu_ly_anh.bieu_do_histogram import tinh_histogram_muc_xam


def tinh_thong_ke_muc_sang(img_input):
    """
    Tính toán toàn bộ 6 chỉ số thống kê mức sáng dựa trên thuật toán và công thức toán học:
    Công thức:
        - Tổng số điểm ảnh N = H * W
        - Trung bình (Mean):
            mu = (1 / N) * sum(I(x, y))
        - Nhỏ nhất (Min):
            min_val = min(I(x, y))
        - Lớn nhất (Max):
            max_val = max(I(x, y))
        - Phương sai (Variance):
            sigma^2 = (1 / N) * sum((I(x, y) - mu)^2)
        - Độ lệch chuẩn (Standard Deviation):
            sigma = sqrt(sigma^2)
        - Trung vị (Median):
            Điểm ảnh ở vị trí N / 2 khi sắp xếp các mức sáng từ 0 đến 255.
            Tính trực tiếp từ Histogram tích lũy (Cumulative Histogram) để đạt tốc độ O(256).

    Tham số:
        img_input: Mảng NumPy ảnh màu (H, W, 3) hoặc ảnh xám (H, W), kiểu uint8.
    Trả về:
        dict chứa các khóa: 'mean', 'min', 'max', 'variance', 'std', 'median', 'tong_so_diem_anh'
    """
    # Bước 1: Đảm bảo chuyển về ảnh mức xám
    if len(img_input.shape) == 3 and img_input.shape[2] == 3:
        img_gray = rgb_sang_gray(img_input)
    else:
        img_gray = img_input

    mang_phang = img_gray.ravel().astype(np.float64)
    n = len(mang_phang)

    if n == 0:
        return {
            'mean': 0.0,
            'min': 0,
            'max': 0,
            'variance': 0.0,
            'std': 0.0,
            'median': 0.0,
            'tong_so_diem_anh': 0
        }

    # 1. Tính Mean (Giá trị trung bình)
    tong_muc_sang = np.sum(mang_phang)
    mean_val = float(tong_muc_sang / n)

    # 2 & 3. Tính Min và Max
    min_val = int(np.min(mang_phang))
    max_val = int(np.max(mang_phang))

    # 4 & 5. Tính Phương sai (Variance) và Độ lệch chuẩn (Std)
    do_lech = mang_phang - mean_val
    variance_val = float(np.sum(do_lech ** 2) / n)
    std_val = float(math.sqrt(variance_val))

    # 6. Tính Trung vị (Median) dựa trên biểu đồ Histogram tích lũy
    hist = tinh_histogram_muc_xam(img_gray)
    nua_so_diem_anh = n / 2.0
    tich_luy = 0
    median_val = 0
    for muc_sang in range(256):
        tich_luy += hist[muc_sang]
        if tich_luy >= nua_so_diem_anh:
            median_val = muc_sang
            break

    return {
        'mean': round(mean_val, 2),
        'min': min_val,
        'max': max_val,
        'variance': round(variance_val, 2),
        'std': round(std_val, 2),
        'median': median_val,
        'tong_so_diem_anh': n
    }


def dua_ra_nhan_xet_thong_ke(stats_goc, stats_moi):
    """
    Tự động phân tích sự thay đổi các chỉ số thống kê giữa ảnh gốc và ảnh sau xử lý,
    đưa ra nhận xét khoa học về độ sáng và độ tương phản.
    """
    nhan_xet = []

    # Nhận xét độ sáng qua Mean
    delta_mean = stats_moi['mean'] - stats_goc['mean']
    if abs(delta_mean) < 1.0:
        nhan_xet.append("- Độ sáng trung bình (Mean) hầu như không đổi.")
    elif delta_mean > 0:
        nhan_xet.append(f"- Độ sáng trung bình (Mean) tăng {delta_mean:.1f} mức (ảnh sáng hơn rõ rệt).")
    else:
        nhan_xet.append(f"- Độ sáng trung bình (Mean) giảm {abs(delta_mean):.1f} mức (ảnh trở nên tối hơn).")

    # Nhận xét độ tương phản qua Độ lệch chuẩn (Std)
    delta_std = stats_moi['std'] - stats_goc['std']
    if abs(delta_std) < 1.0:
        nhan_xet.append("- Độ tương phản (Độ lệch chuẩn Std) xấp xỉ mức ban đầu.")
    elif delta_std > 0:
        nhan_xet.append(f"- Độ lệch chuẩn (Std) tăng {delta_std:.1f} (độ tương phản tăng, dải mức xám mở rộng).")
    else:
        nhan_xet.append(f"- Độ lệch chuẩn (Std) giảm {abs(delta_std):.1f} (độ tương phản giảm, dải mức xám co cụm).")

    # Nhận xét về dải động (Dynamic Range = Max - Min)
    dai_dong_goc = stats_goc['max'] - stats_goc['min']
    dai_dong_moi = stats_moi['max'] - stats_moi['min']
    nhan_xet.append(f"- Dải mức sáng động: Từ [{stats_goc['min']}..{stats_goc['max']}] (biên độ {dai_dong_goc}) "
                    f"chuyển thành [{stats_moi['min']}..{stats_moi['max']}] (biên độ {dai_dong_moi}).")

    return "\n".join(nhan_xet)
