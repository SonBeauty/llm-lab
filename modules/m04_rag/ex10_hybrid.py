"""ex10 — Hybrid search: trộn BM25 + vector bằng Reciprocal Rank Fusion.

RRF: mỗi bảng xếp hạng đóng góp 1/(k + hạng) cho tài liệu (hạng đầu = 1).
Chỉ dùng THỨ HẠNG, không dùng điểm số — nên trộn được hai hệ có thang điểm
hoàn toàn khác nhau.

    py learn.py run ex10
"""

TITLE = "Hybrid search với RRF"
HINTS = [
    "Dùng dict cộng dồn: for ranking in rankings: for pos, doc_id in "
    "enumerate(ranking, start=1): scores[doc_id] += 1 / (k + pos).",
    "Sắp kết quả: sorted(scores.items(), key=lambda t: (-t[1], t[0])).",
    "hybrid_search chỉ là RRF của đúng 2 bảng rồi cắt top_n và bỏ điểm số.",
]


def reciprocal_rank_fusion(rankings: list, k: int = 60) -> list:
    """Trộn nhiều bảng xếp hạng (mỗi bảng là list doc_id, tốt nhất đứng đầu).

    Điểm doc = Σ 1/(k + hạng) qua các bảng nó xuất hiện. Trả về
    [(doc_id, điểm)] điểm giảm dần; hoà điểm thì doc_id nhỏ hơn đứng trước.
    """
    # TODO: cài hàm này
    raise NotImplementedError


def hybrid_search(vector_ids: list, bm25_ids: list, k: int = 60, top_n: int = None) -> list:
    """Trộn kết quả vector search và BM25 bằng RRF, trả về danh sách doc_id
    (không kèm điểm), cắt còn top_n phần tử nếu top_n khác None.
    """
    # TODO: cài hàm này (một dòng gọi reciprocal_rank_fusion cũng được)
    raise NotImplementedError
