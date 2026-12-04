# BÁO CÁO ĐỀ TÀI: HIỆU CHỈNH MÀU ẢNH BẰNG CÁC KÊNH RGB VÀ HSV KẾT HỢP BIẾN ĐỔI ĐỘ SÁNG, ĐỘ TƯƠNG PHẢN

**Môn học:** Xử lý ảnh (Image Processing)  
**Sinh viên thực hiện:** Nguyễn Hữu Đức - MSSV: 20232134  
**Ngôn ngữ:** Python 3 | **Giao diện:** Tkinter | **Môi trường:** Visual Studio Code  
**Cam kết thuật toán:** 100% tự lập trình toán học, không sử dụng các hàm xử lý màu/histogram có sẵn (`cv2.cvtColor`, `cv2.split`, `cv2.merge`, `cv2.calcHist`, v.v.).

---

## 1. PHÂN TÍCH YÊU CẦU ĐỀ TÀI
Đề tài tập trung vào việc nghiên cứu và hiện thực hóa các thuật toán nền tảng trong xử lý ảnh số:
1. **Quản lý không gian màu:** Phân tách và tổng hợp 3 kênh màu Red, Green, Blue (RGB).
2. **Chuyển đổi không gian màu:** Lập trình chuyển đổi 2 chiều giữa RGB và HSV (Hue, Saturation, Value), xử lý triệt để các trường hợp đặc biệt (đen, trắng, xám trung tính).
3. **Biến đổi cường độ sáng:** Tăng/giảm độ sáng tuyến tính theo tham số $\beta$.
4. **Biến đổi độ tương phản:** Biến đổi phi tuyến/tuyến tính quanh mức xám trung tâm 128 theo tham số $\alpha$.
5. **Đường ống (Pipeline) kết hợp:** Cho phép thay đổi linh hoạt thứ tự xử lý giữa các phép toán.
6. **Thống kê và Histogram:** Tự đếm tần suất 256 mức xám, tính 6 chỉ số: Mean, Median, Min, Max, Variance, Standard Deviation.
7. **Giao diện đồ họa (GUI):** Xây dựng trên Tkinter, tích hợp Matplotlib nhúng.

---

## 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG THỨC TOÁN HỌC

### 2.1. Ảnh số và biểu diễn điểm ảnh
Ảnh số màu kích thước $H \times W$ được biểu diễn dưới dạng ma trận 3 chiều:
$$I \in \{0, 1, \dots, 255\}^{H \times W \times 3}$$
Mỗi điểm ảnh tại tọa độ $(x, y)$ là một vector 3 thành phần:
$$I(x, y) = [R(x, y), G(x, y), B(x, y)]$$

### 2.2. Không gian màu RGB và Grayscale
Chuyển đổi ảnh màu RGB sang ảnh mức xám (Grayscale) theo tiêu chuẩn ITU-R BT.601:
$$\text{Gray}(x, y) = 0.299 \times R(x, y) + 0.587 \times G(x, y) + 0.114 \times B(x, y)$$

### 2.3. Không gian màu HSV và thuật toán chuyển đổi
Chuẩn hóa $r = R/255, g = G/255, b = B/255$.
$$C_{\max} = \max(r, g, b), \quad C_{\min} = \min(r, g, b), \quad \Delta = C_{\max} - C_{\min}$$

1. **Sắc độ (Hue - $H \in [0, 360)$):**
   - Nếu $\Delta = 0$: $H = 0^\circ$ (Màu đơn sắc xám/đen/trắng)
   - Nếu $C_{\max} = r$: $H = 60^\circ \times \left(\frac{g - b}{\Delta} \pmod 6\right)$
   - Nếu $C_{\max} = g$: $H = 60^\circ \times \left(\frac{b - r}{\Delta} + 2\right)$
   - Nếu $C_{\max} = b$: $H = 60^\circ \times \left(\frac{r - g}{\Delta} + 4\right)$

2. **Độ bão hòa (Saturation - $S \in [0, 1]$):**
   $$S = \begin{cases} 0 & \text{nếu } C_{\max} = 0 \\ \frac{\Delta}{C_{\max}} & \text{nếu } C_{\max} > 0 \end{cases}$$

3. **Độ sáng (Value - $V \in [0, 1]$):**
   $$V = C_{\max}$$

**Chuyển đổi ngược HSV sang RGB:**
Với $C = V \times S$, $H' = H / 60^\circ$, $X = C \times (1 - |H' \pmod 2 - 1|)$, $m = V - C$:
$$(r', g', b') = \begin{cases} 
(C, X, 0) & 0 \le H' < 1 \\
(X, C, 0) & 1 \le H' < 2 \\
(0, C, X) & 2 \le H' < 3 \\
(0, X, C) & 3 \le H' < 4 \\
(X, 0, C) & 4 \le H' < 5 \\
(C, 0, X) & 5 \le H' < 6 
\end{cases}$$
$$R = \text{clip}((r' + m) \times 255, 0, 255), \quad G = \text{clip}((g' + m) \times 255, 0, 255), \quad B = \text{clip}((b' + m) \times 255, 0, 255)$$

### 2.4. Biến đổi độ sáng
$$I'(x, y) = \text{clip}(I(x, y) + \beta, 0, 255)$$
- $\beta > 0$: Đồ thị Histogram tịnh tiến sang phải (ảnh sáng hơn).
- $\beta < 0$: Đồ thị Histogram tịnh tiến sang trái (ảnh tối hơn).

### 2.5. Biến đổi độ tương phản
$$I'(x, y) = \text{clip}(\alpha \times (I(x, y) - 128) + 128, 0, 255)$$
- $\alpha > 1$: Giãn rộng phân bố mức xám ra xa 128 (tăng tương phản).
- $0 < \alpha < 1$: Co cụm phân bố mức xám về gần 128 (giảm tương phản).

### 2.6. Biểu đồ Histogram và các chỉ số thống kê
Biểu đồ phân bố tần suất 256 mức xám:
$$h(k) = \sum_{y=0}^{H-1} \sum_{x=0}^{W-1} \delta(\text{Gray}(x, y) - k), \quad k \in [0, 255]$$

Các chỉ số thống kê:
1. **Mean ($\mu$):** $\mu = \frac{1}{N} \sum_{i=1}^N I_i$
2. **Min:** $I_{\min} = \min_{i} I_i$
3. **Max:** $I_{\max} = \max_{i} I_i$
4. **Variance ($\sigma^2$):** $\sigma^2 = \frac{1}{N} \sum_{i=1}^N (I_i - \mu)^2$
5. **Standard Deviation ($\sigma$):** $\sigma = \sqrt{\sigma^2}$
6. **Median:** Giá trị tại điểm chia đôi tích lũy: $\sum_{k=0}^{\text{Median}} h(k) \ge \frac{N}{2}$

---

## 3. KẾT QUẢ THỬ NGHIỆM VÀ ĐỐI CHIẾU THỰC NGHIỆM

| Thử Nghiệm | Mục Đích | Mean (Gốc $\to$ Mới) | Median | Std ($\sigma$) | Dải Sáng [Min..Max] | Nhận Xét Đánh Giá |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **TN1: Chỉ RGB** | Tăng Đỏ (+50), Giảm Lam (-40) | $131.0 \to 139.2$ | $129 \to 138$ | $46.5 \to 45.9$ | $[29..225] \to [39..226]$ | Tone màu chuyển ấm rõ rệt, cân bằng sáng tổng thể tăng nhẹ do tỉ trọng kênh R (0.299) > B (0.114). |
| **TN2: Chỉ HSV** | Xoay Hue ($+45^\circ$), Tăng Sat ($1.4\times$) | $112.8 \to 68.3$ | $119 \to 54$ | $9.9 \to 21.4$ | $[88..120] \to [54..137]$ | Màu sắc biến đổi sang tone lục - lam, độ bão hòa tăng làm dải tương phản màu tách bạch hơn ($\sigma$ tăng gấp đôi). |
| **TN3: Chỉ Độ Sáng** | Cứu ảnh tối: $\beta = +60$ | $26.9 \to 86.9$ | $25 \to 85$ | $9.8 \to 9.8$ | $[11..48] \to [71..108]$ | Tịnh tiến nguyên khối Histogram sang phải đúng 60 mức. $\sigma$ giữ nguyên 9.8 chứng minh tương phản không đổi. |
| **TN4: Chỉ Tương Phản** | Cải thiện ảnh mù: $\alpha = 2.0$ | $133.1 \to 137.3$ | $133 \to 137$ | $8.6 \to 17.1$ | $[116..149] \to [104..170]$ | Độ lệch chuẩn tăng từ 8.6 lên 17.1 (gấp đôi). Dải động mở rộng từ 33 mức lên 66 mức, ảnh trong trẻo rõ nét. |
| **TN5: Kết Hợp Toàn Diện** | RGB + HSV + Sáng + Tương phản | $26.9 \to 84.9$ | $25 \to 83$ | $9.8 \to 16.1$ | $[11..48] \to [57..122]$ | Cứu hoàn toàn ảnh tối: Chi tiết vật thể hiển thị rõ, màu sắc tươi tắn, độ tương phản tăng vượt bậc. |

---

## 4. HƯỚNG DẪN KHỞI CHẠY ỨNG DỤNG TRÊN VS CODE

1. Mở thư mục dự án trong Visual Studio Code.
2. Chạy ứng dụng bằng một trong hai cách:
   - Cách 1: Chạy file `run.py` ở thư mục gốc:
     ```powershell
     python run.py
     ```
   - Cách 2: Chạy trực tiếp từ thư mục mã nguồn:
     ```powershell
     cd Hieu_Chinh_Mau_Anh
     python main.py
     ```
3. Chạy script kiểm thử tự động:
   ```powershell
   python kiem_tra_thuat_toan.py
   ```
