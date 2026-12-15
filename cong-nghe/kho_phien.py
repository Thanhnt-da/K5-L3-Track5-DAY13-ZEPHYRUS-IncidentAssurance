"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter

from quet_pii import MAU_GOC, MAU_MA_KH

MAU_THE = re.compile(r"<[A-Z_]+_[0-9]+>")
MAU_DU_LIEU = {**MAU_GOC, "MA_KH": MAU_MA_KH}


class KhoPhien:
    def __init__(self) -> None:
        self.the_theo_gia_tri: dict[str, dict[tuple[str, str], str]] = {}
        self.gia_tri_theo_the: dict[str, dict[str, str]] = {}
        # Không tái cấp cùng một thẻ cho hai phiên, kể cả sau khi đóng phiên cũ.
        self.so_the: Counter[str] = Counter()

    def che(self, phien: str, van_ban: str) -> str:
        """Che các đoạn gốc, giữ nguyên chính tả để mở lại đúng văn bản."""
        vi_tri = [
            (m.start(), m.end(), loai)
            for loai, mau in MAU_DU_LIEU.items()
            for m in mau.finditer(van_ban)
        ]
        if not vi_tri:
            return van_ban

        # Gộp các đoạn chồng nhau, ví dụ mã khách xuất hiện bên trong email.
        doan = []
        for dau, cuoi, loai in sorted(vi_tri, key=lambda x: (x[0], -x[1])):
            if doan and dau < doan[-1][1]:
                dau_cu, cuoi_cu, loai_cu = doan[-1]
                doan[-1] = (dau_cu, max(cuoi, cuoi_cu), loai_cu)
            else:
                doan.append((dau, cuoi, loai))

        cac_the = self.the_theo_gia_tri.setdefault(phien, {})
        cac_gia_tri = self.gia_tri_theo_the.setdefault(phien, {})
        the_co_san = set(MAU_THE.findall(van_ban))
        phan = []
        vi_tri_cuoi = 0
        for dau, cuoi, loai in doan:
            gia_tri = van_ban[dau:cuoi]
            khoa = (loai, gia_tri)
            if khoa not in cac_the:
                self.so_the[loai] += 1
                the = f"<{loai}_{self.so_the[loai]}>"
                while the in the_co_san:
                    self.so_the[loai] += 1
                    the = f"<{loai}_{self.so_the[loai]}>"
                cac_the[khoa] = the
                cac_gia_tri[the] = gia_tri
            phan.extend((van_ban[vi_tri_cuoi:dau], cac_the[khoa]))
            vi_tri_cuoi = cuoi
        phan.append(van_ban[vi_tri_cuoi:])
        return "".join(phan)

    def mo(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        cac_gia_tri = self.gia_tri_theo_the.get(phien, {})
        return MAU_THE.sub(lambda m: cac_gia_tri.get(m.group(), m.group()), van_ban)

    def dong(self, phien: str) -> None:
        """TODO T5. Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self.the_theo_gia_tri.pop(phien, None)
        self.gia_tri_theo_the.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
