"""
File chạy nhanh từ thư mục gốc của bài thi.
Chuyển hướng gọi trực tiếp Hieu_Chinh_Mau_Anh/main.py.
"""
import sys
import os

thu_muc_du_an = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Hieu_Chinh_Mau_Anh")
if thu_muc_du_an not in sys.path:
    sys.path.insert(0, thu_muc_du_an)

from main import main

if __name__ == "__main__":
    main()
