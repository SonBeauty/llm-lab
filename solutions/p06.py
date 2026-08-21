"""Lời giải mẫu p06 — Class: sổ tay tra cứu."""


class SoTay:
    def __init__(self):
        self.ghi_chu = []

    def them(self, tieu_de, noi_dung):
        ghi_chu_id = len(self.ghi_chu)
        self.ghi_chu.append({"tieu_de": tieu_de, "noi_dung": noi_dung})
        return ghi_chu_id

    def lay(self, ghi_chu_id):
        if 0 <= ghi_chu_id < len(self.ghi_chu):
            return self.ghi_chu[ghi_chu_id]
        return None

    def tim(self, tu_khoa):
        tu_khoa = tu_khoa.lower()
        return [i for i, g in enumerate(self.ghi_chu)
                if tu_khoa in g["noi_dung"].lower()]

    def __len__(self):
        return len(self.ghi_chu)
