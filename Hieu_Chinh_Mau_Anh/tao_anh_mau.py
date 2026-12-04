"""
Tạo 5 ảnh mẫu kiểm thử theo đúng yêu cầu Mục 9 của đề tài:
1. anh_1_thieu_sang.png (Ảnh chụp ban đêm/thiếu sáng)
2. anh_2_qua_sang.png (Ảnh bị lóa sáng/dư sáng)
3. anh_3_tuong_phan_thap.png (Ảnh sương mù/độ tương phản thấp)
4. anh_4_nhieu_mau_sac.png (Ảnh nhiều mảng màu phong phú, vòng tròn màu)
5. anh_5_mau_dong_nhat.png (Ảnh có vùng màu nền đồng nhất)
"""

import os
import numpy as np
from PIL import Image

thu_muc_luu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hinh_anh", "anh_goc")
os.makedirs(thu_muc_luu, exist_ok=True)

H, W = 400, 600

# 1. Ảnh thiếu sáng (Underexposed: mean ~ 35)
img1 = np.zeros((H, W, 3), dtype=np.uint8)
# Nền trời tối
y, x = np.ogrid[:H, :W]
sky = np.clip(10 + 25 * (y / H), 0, 50).astype(np.uint8)
img1[:, :, 0] = sky + np.random.randint(0, 5, (H, W), dtype=np.uint8)
img1[:, :, 1] = sky + np.random.randint(0, 5, (H, W), dtype=np.uint8)
img1[:, :, 2] = sky + 10 + np.random.randint(0, 5, (H, W), dtype=np.uint8)
# Ánh đèn vàng mờ xa xa
img1[250:380, 100:150] = [60, 45, 10]
img1[200:380, 250:320] = [40, 55, 30]
img1[220:380, 420:500] = [70, 30, 20]
Image.fromarray(img1).save(os.path.join(thu_muc_luu, "anh_1_thieu_sang.png"))

# 2. Ảnh quá sáng (Overexposed: mean ~ 215)
img2 = np.full((H, W, 3), 220, dtype=np.uint8)
sun_y, sun_x = 120, 300
dist = np.sqrt((y - sun_y)**2 + (x - sun_x)**2)
halo = np.clip(255 - dist * 0.3, 200, 255).astype(np.uint8)
img2[:, :, 0] = np.clip(halo + 10, 210, 255)
img2[:, :, 1] = np.clip(halo + 5, 200, 255)
img2[:, :, 2] = np.clip(halo - 10, 180, 255)
# Một số bóng mờ mờ gần bị cháy sáng
img2[280:390, 80:200] = [190, 185, 175]
img2[260:390, 350:480] = [185, 180, 170]
Image.fromarray(img2).save(os.path.join(thu_muc_luu, "anh_2_qua_sang.png"))

# 3. Ảnh độ tương phản thấp (Low contrast: tụ quanh mức 125 - 145)
img3 = np.full((H, W, 3), 132, dtype=np.uint8)
pattern = (10 * np.sin(x / 30.0) + 8 * np.cos(y / 25.0)).astype(np.int32)
img3[:, :, 0] = np.clip(135 + pattern, 115, 150).astype(np.uint8)
img3[:, :, 1] = np.clip(132 + pattern, 115, 150).astype(np.uint8)
img3[:, :, 2] = np.clip(130 + pattern, 115, 150).astype(np.uint8)
Image.fromarray(img3).save(os.path.join(thu_muc_luu, "anh_3_tuong_phan_thap.png"))

# 4. Ảnh nhiều màu sắc (High color diversity: bánh xe màu và các khối màu rực rỡ)
img4 = np.zeros((H, W, 3), dtype=np.uint8)
# Dải màu biến thiên ngang dọc
img4[:, :, 0] = np.clip(255 * (x / W), 0, 255).astype(np.uint8)
img4[:, :, 1] = np.clip(255 * (y / H), 0, 255).astype(np.uint8)
img4[:, :, 2] = np.clip(255 * (1.0 - (x / W)), 0, 255).astype(np.uint8)
# Các ô màu đặc trưng: Đỏ, Xanh lá, Xanh dương, Vàng, Cyan, Magenta
img4[50:150, 50:180] = [230, 40, 40]     # Đỏ
img4[50:150, 230:360] = [40, 200, 40]    # Xanh lá
img4[50:150, 410:540] = [40, 80, 240]    # Xanh dương
img4[220:320, 50:180] = [240, 220, 30]   # Vàng
img4[220:320, 230:360] = [30, 220, 240]  # Cyan
img4[220:320, 410:540] = [230, 40, 220]  # Magenta
Image.fromarray(img4).save(os.path.join(thu_muc_luu, "anh_4_nhieu_mau_sac.png"))

# 5. Ảnh vùng màu tương đối đồng nhất (Uniform / solid blue sky with green lawn)
img5 = np.zeros((H, W, 3), dtype=np.uint8)
# Vùng trời xanh đồng nhất chiếm 70% trên
img5[:280, :] = [70, 130, 200]
# Thêm chút gradient rất nhẹ
img5[:280, :, 2] = np.clip(190 + 15 * (y[:280, :] / 280), 0, 255).astype(np.uint8)
# Vùng cỏ xanh đồng nhất chiếm 30% dưới
img5[280:, :] = [45, 140, 40]
# Một mái nhà đỏ đơn giản
img5[220:280, 240:360] = [180, 50, 45]
Image.fromarray(img5).save(os.path.join(thu_muc_luu, "anh_5_mau_dong_nhat.png"))

print("Đã tạo thành công 5 ảnh mẫu tại:", thu_muc_luu)
