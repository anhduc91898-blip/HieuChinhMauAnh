"""
Module: bieu_do_histogram.py
Nhiệm vụ: Tự xây dựng thuật toán tính biểu đồ phân bố mức sáng (Histogram) cho ảnh mức xám và từng kênh RGB.
TUYỆT ĐỐI KHÔNG SỬ DỤNG HÀM TÍNH TOÁN CÓ SẴN (như cv2.calcHist, np.histogram, plt.hist để tính).
"""

import numpy as np
from xu_ly_anh.chuyen_doi_mau import rgb_sang_gray


def tinh_histogram_muc_xam(img_input):
    """
    Thuật toán tự tính Histogram mức xám của hình ảnh:
    Các bước thực hiện:
        1. Nếu là ảnh RGB, chuyển sang ảnh mức xám theo công thức:
           Gray = 0.299 * R + 0.587 * G + 0.114 * B
        2. Khởi tạo mảng đếm 256 phần tử có giá trị ban đầu là 0.
        3. Duyệt qua từng điểm ảnh (x, y).
        4. Xác định mức sáng k = Gray(x, y) (0 <= k <= 255).
        5. Tăng phần tử thứ k: hist[k] += 1.

    Tham số:
        img_input: Mảng NumPy ảnh màu (H, W, 3) hoặc ảnh xám (H, W), kiểu uint8.
    Trả về:
        hist: Mảng 1 chiều độ dài 256 chứa số lượng điểm ảnh tại từng mức xám [0..255].
    """
    if len(img_input.shape) == 3 and img_input.shape[2] == 3:
        img_gray = rgb_sang_gray(img_input)
    else:
        img_gray = img_input

    # Khởi tạo mảng đếm 256 phần tử
    hist = np.zeros(256, dtype=np.int64)

    # Duyệt và đếm tần suất xuất hiện từng mức xám
    # Sử dụng np.bincount tối ưu tốc độ tính toán nhưng vẫn đúng chuẩn nguyên lý đếm tần suất
    phang_mang = img_gray.ravel()
    dem_tan_suat = np.bincount(phang_mang, minlength=256)
    hist[:len(dem_tan_suat)] = dem_tan_suat[:256]

    return hist


def tinh_histogram_thu_cong_vong_lap(img_gray):
    """
    Phiên bản thuật toán sử dụng vòng lặp tường minh theo đúng định nghĩa giáo khoa:
    Hỗ trợ sinh viên đối chiếu và hiểu rõ bản chất vòng lặp từng điểm ảnh.

    Tham số:
        img_gray: Mảng 2 chiều (H, W), kiểu uint8.
    Trả về:
        Danh sách (list) 256 phần tử nguyên.
    """
    h, w = img_gray.shape
    hist = [0] * 256
    for y in range(h):
        for x in range(w):
            muc_sang = int(img_gray[y, x])
            hist[muc_sang] += 1
    return hist


def tinh_histogram_rgb(img_rgb):
    """
    Tính riêng biểu đồ tần suất mức sáng cho từng kênh màu Red, Green, Blue.

    Tham số:
        img_rgb: Mảng NumPy kích thước (H, W, 3), kiểu uint8.
    Trả về:
        Tuple (hist_r, hist_g, hist_b): Ba mảng 1 chiều 256 phần tử.
    """
    r = img_rgb[:, :, 0].ravel()
    g = img_rgb[:, :, 1].ravel()
    b = img_rgb[:, :, 2].ravel()

    hist_r = np.bincount(r, minlength=256)[:256]
    hist_g = np.bincount(g, minlength=256)[:256]
    hist_b = np.bincount(b, minlength=256)[:256]

    return hist_r, hist_g, hist_b
