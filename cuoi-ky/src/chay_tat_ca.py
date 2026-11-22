"""Chạy lại toàn bộ phân tích theo đúng thứ tự phụ thuộc."""
import runpy
from pathlib import Path

THU_TU = ["tien_do.py", "mo_phong_tien_do.py", "chi_phi.py", "rui_ro.py", "cac_ben.py", "ket_qua.py",
          "cay_quyet_dinh.py", "nguyen_nhan_goc.py", "kenh_truyen_thong.py", "nen_tien_do.py",
          "hoi_quy_dang_ky.py", "tong_hop_mien.py", "phan_tich_bo_sung.py", "excel_qlda.py"]

if __name__ == "__main__":
    goc = Path(__file__).resolve().parent
    for f in THU_TU:
        print(f"=== {f}")
        runpy.run_path(str(goc / f), run_name="__main__")
