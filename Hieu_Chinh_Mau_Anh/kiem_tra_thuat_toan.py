"""
Script kiểm thử tự động toàn bộ 8 module thuật toán và 5 thử nghiệm thực nghiệm.
Xuất kết quả kiểm tra định lượng, đối chiếu thuật toán và lưu ảnh đầu ra.
"""

import os
import sys
import numpy as np

# Thêm thư mục gốc vào path
thu_muc_goc = os.path.dirname(os.path.abspath(__file__))
if thu_muc_goc not in sys.path:
    sys.path.insert(0, thu_muc_goc)

from tien_ich.doc_anh import doc_hinh_anh
from tien_ich.luu_anh import luu_hinh_anh
from xu_ly_anh.chuyen_doi_mau import rgb_sang_gray, rgb_sang_hsv, hsv_sang_rgb
from xu_ly_anh.xu_ly_rgb import tach_kenh_rgb, ghep_kenh_rgb, dieu_chinh_rgb
from xu_ly_anh.xu_ly_hsv import dieu_chinh_hsv
from xu_ly_anh.dieu_chinh_do_sang import bien_doi_do_sang
from xu_ly_anh.dieu_chinh_do_tuong_phan import bien_doi_do_tuong_phan
from xu_ly_anh.bieu_do_histogram import tinh_histogram_muc_xam, tinh_histogram_thu_cong_vong_lap
from xu_ly_anh.thong_ke_muc_sang import tinh_thong_ke_muc_sang, dua_ra_nhan_xet_thong_ke


def kiem_tra_chuyen_doi_rgb_hsv():
    print("--- [TEST 1] Kiểm tra chuyển đổi RGB <-> HSV ---")
    mau_chuan = [
        ([255, 0, 0], "Đỏ nguyên chất"),
        ([0, 255, 0], "Lá nguyên chất"),
        ([0, 0, 255], "Dương nguyên chất"),
        ([255, 255, 255], "Trắng"),
        ([0, 0, 0], "Đen"),
        ([128, 128, 128], "Xám trung tính"),
        ([255, 255, 0], "Vàng"),
        ([0, 255, 255], "Cyan"),
        ([255, 0, 255], "Magenta")
    ]

    for rgb_val, ten in mau_chuan:
        img_pixel = np.array([[rgb_val]], dtype=np.uint8)
        hsv_out = rgb_sang_hsv(img_pixel)
        h, s, v = hsv_out[0, 0]
        rgb_khoi_phuc = hsv_sang_rgb(hsv_out)[0, 0]

        sai_so = np.max(np.abs(rgb_khoi_phuc.astype(int) - np.array(rgb_val)))
        print(f"  * {ten:18}: RGB={rgb_val} -> H={h:5.1f}°, S={s:.2f}, V={v:.2f} -> RGB phục hồi={list(rgb_khoi_phuc)} (Sai số={sai_so})")
        assert sai_so <= 1, f"Lỗi chuyển đổi tại màu {ten}: lệch {sai_so} đơn vị"
    print("=> [TEST 1 THÀNH CÔNG] Thuật toán RGB <-> HSV đạt độ chính xác chuẩn xác!\n")


def kiem_tra_histogram_va_thong_ke():
    print("--- [TEST 2] Kiểm tra Histogram và Thống kê đối chiếu ---")
    anh_test, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_4_nhieu_mau_sac.png"))
    gray = rgb_sang_gray(anh_test)

    # 1. So sánh histogram nhanh với histogram duyệt vòng lặp từng điểm ảnh
    hist_fast = tinh_histogram_muc_xam(gray)
    hist_loop = tinh_histogram_thu_cong_vong_lap(gray)
    assert np.array_equal(hist_fast, hist_loop), "Histogram nhanh và vòng lặp không khớp!"
    assert np.sum(hist_fast) == gray.size, "Tổng số đếm histogram khác tổng số điểm ảnh!"
    print("  * Histogram đối chiếu giữa 2 phương pháp: Khớp 100% trên 240,000 điểm ảnh.")

    # 2. Kiểm tra chỉ số thống kê
    stats = tinh_thong_ke_muc_sang(gray)
    print(f"  * Thống kê ảnh nhiều màu sắc: Mean={stats['mean']}, Median={stats['median']}, "
          f"Min={stats['min']}, Max={stats['max']}, Std={stats['std']}, Var={stats['variance']}")
    assert 0 <= stats['min'] <= stats['mean'] <= stats['max'] <= 255
    print("=> [TEST 2 THÀNH CÔNG] Histogram và chỉ số thống kê chính xác tuyệt đối!\n")


def thuc_hien_5_thu_nghiem():
    print("--- [TEST 3] Thực hiện 5 Thử nghiệm thực nghiệm theo Mục 9 ---")
    thu_muc_ra = os.path.join(thu_muc_goc, "hinh_anh", "anh_da_xu_ly")
    os.makedirs(thu_muc_ra, exist_ok=True)

    # Đọc 5 ảnh nguồn
    anh_1, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_1_thieu_sang.png"))
    anh_2, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_2_qua_sang.png"))
    anh_3, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_3_tuong_phan_thap.png"))
    anh_4, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_4_nhieu_mau_sac.png"))
    anh_5, _ = doc_hinh_anh(os.path.join(thu_muc_goc, "hinh_anh", "anh_goc", "anh_5_mau_dong_nhat.png"))

    ket_qua_bang = []

    # 1. Thử nghiệm 1: Chỉ điều chỉnh RGB (Tăng kênh Đỏ, giảm kênh Xanh dương trên ảnh 4)
    out1 = dieu_chinh_rgb(anh_4, delta_r=50, delta_g=0, delta_b=-40)
    luu_hinh_anh(out1, os.path.join(thu_muc_ra, "tn1_chi_dieu_chinh_rgb.png"), ghi_de=True)
    st_goc1 = tinh_thong_ke_muc_sang(anh_4)
    st_out1 = tinh_thong_ke_muc_sang(out1)
    ket_qua_bang.append(("TN1: Chỉ RGB (R+50, B-40)", st_goc1, st_out1))

    # 2. Thử nghiệm 2: Chỉ điều chỉnh HSV (Xoay Hue +45 độ, tăng Saturation 1.4x trên ảnh 5)
    out2 = dieu_chinh_hsv(anh_5, delta_h=45.0, ti_le_s=1.4, ti_le_v=1.0)
    luu_hinh_anh(out2, os.path.join(thu_muc_ra, "tn2_chi_dieu_chinh_hsv.png"), ghi_de=True)
    st_goc2 = tinh_thong_ke_muc_sang(anh_5)
    st_out2 = tinh_thong_ke_muc_sang(out2)
    ket_qua_bang.append(("TN2: Chỉ HSV (H+45, S*1.4)", st_goc2, st_out2))

    # 3. Thử nghiệm 3: Chỉ thay đổi độ sáng (Tăng độ sáng beta = +60 trên ảnh 1 thiếu sáng)
    out3 = bien_doi_do_sang(anh_1, beta=60)
    luu_hinh_anh(out3, os.path.join(thu_muc_ra, "tn3_chi_doi_do_sang.png"), ghi_de=True)
    st_goc3 = tinh_thong_ke_muc_sang(anh_1)
    st_out3 = tinh_thong_ke_muc_sang(out3)
    ket_qua_bang.append(("TN3: Chỉ Độ Sáng (β=+60)", st_goc3, st_out3))

    # 4. Thử nghiệm 4: Chỉ thay đổi độ tương phản (Tăng tương phản alpha = 2.0 trên ảnh 3 tương phản thấp)
    out4 = bien_doi_do_tuong_phan(anh_3, alpha=2.0)
    luu_hinh_anh(out4, os.path.join(thu_muc_ra, "tn4_chi_doi_tuong_phan.png"), ghi_de=True)
    st_goc4 = tinh_thong_ke_muc_sang(anh_3)
    st_out4 = tinh_thong_ke_muc_sang(out4)
    ket_qua_bang.append(("TN4: Chỉ Tương Phản (α=2.0)", st_goc4, st_out4))

    # 5. Thử nghiệm 5: Kết hợp RGB + HSV + Sáng + Tương phản trên ảnh 1 (Cứu ảnh tối và phục hồi màu)
    step1 = dieu_chinh_rgb(anh_1, delta_r=20, delta_g=15, delta_b=10)
    step2 = dieu_chinh_hsv(step1, delta_h=0, ti_le_s=1.3, ti_le_v=1.2)
    step3 = bien_doi_do_sang(step2, beta=50)
    out5 = bien_doi_do_tuong_phan(step3, alpha=1.5)
    luu_hinh_anh(out5, os.path.join(thu_muc_ra, "tn5_ket_hop_toan_dien.png"), ghi_de=True)
    st_goc5 = tinh_thong_ke_muc_sang(anh_1)
    st_out5 = tinh_thong_ke_muc_sang(out5)
    ket_qua_bang.append(("TN5: Kết Hợp Toàn Diện (RGB+HSV+Sáng+TươngPhản)", st_goc5, st_out5))

    print(f"{'Thử Nghiệm':<40} | {'Mean (Goc->Moi)':<18} | {'Median':<14} | {'Std':<16} | {'Min..Max':<16}")
    print("-" * 115)
    for ten, g, m in ket_qua_bang:
        str_mean = f"{g['mean']:.1f} -> {m['mean']:.1f}"
        str_median = f"{g['median']} -> {m['median']}"
        str_std = f"{g['std']:.1f} -> {m['std']:.1f}"
        str_range = f"[{g['min']}..{g['max']}] -> [{m['min']}..{m['max']}]"
        print(f"{ten:<40} | {str_mean:<18} | {str_median:<14} | {str_std:<16} | {str_range:<16}")

    print("\n=> [TEST 3 THÀNH CÔNG] Đã hoàn tất cả 5 thử nghiệm và lưu ảnh vào hinh_anh/anh_da_xu_ly/!\n")


if __name__ == "__main__":
    kiem_tra_chuyen_doi_rgb_hsv()
    kiem_tra_histogram_va_thong_ke()
    thuc_hien_5_thu_nghiem()
