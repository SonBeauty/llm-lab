"""al13 — Đồ thị: danh sách kề, thành phần liên thông, phát hiện chu trình.

Đồ thị ở khắp nơi: bạn bè trên mạng xã hội, package phụ thuộc package,
bước này của pipeline chờ bước kia. Bài này dựng bộ ba nền tảng: biểu diễn
đồ thị bằng danh sách kề, đếm "cụm" bằng DFS/BFS, và bài course-schedule
kinh điển — kiểm tra một tập ràng buộc "học B trước A" có mâu thuẫn không.

    py learn.py run al13
"""

TITLE = "Đồ thị: DFS, liên thông, chu trình"
HINTS = [
    "build_adj: tạo {i: [] for i in range(n)} TRƯỚC để đỉnh cô lập cũng có "
    "mặt; rồi với mỗi cạnh (u, v) thêm v vào adj[u], vô hướng thì thêm cả "
    "chiều ngược u vào adj[v].",
    "count_components: mảng visited; duyệt mọi đỉnh, gặp đỉnh CHƯA thăm thì "
    "+1 thành phần rồi loang hết vùng đó bằng stack tường minh (list + "
    "append/pop) — đừng đệ quy, đồ thị 30.000 đỉnh sẽ tràn stack Python. "
    "Đánh dấu visited ngay KHI ĐẨY vào stack.",
    "can_finish: Kahn topo sort — mỗi (a, b) là cạnh b -> a; đếm indeg (bậc "
    "vào) từng đỉnh; đưa các đỉnh indeg 0 vào deque; lấy dần ra (đếm số đỉnh "
    "lấy được), giảm indeg các đỉnh kề, đỉnh nào tụt về 0 thì đẩy vào deque. "
    "Lấy ra đủ n đỉnh <=> không có chu trình.",
]


def build_adj(n, edges, directed=False):
    """Dựng danh sách kề: dict {đỉnh: list đỉnh kề} đủ CẢ n đỉnh 0..n-1.

    Đỉnh cô lập (không có cạnh nào) vẫn phải có mặt với list rỗng.
    Vô hướng (mặc định): mỗi cạnh (u, v) thêm cả hai chiều.

    build_adj(3, [(0, 1)])                 -> {0: [1], 1: [0], 2: []}
    build_adj(3, [(0, 1)], directed=True)  -> {0: [1], 1: [], 2: []}
    """
    # TODO: cài hàm này
    raise NotImplementedError


def count_components(n, edges):
    """Đếm số thành phần liên thông của đồ thị VÔ HƯỚNG n đỉnh.

    Mỗi thành phần là một "cụm" đỉnh đi được tới nhau. Dùng DFS hoặc BFS
    loang từ từng đỉnh chưa thăm.

    count_components(5, [(0, 1), (1, 2), (3, 4)])  -> 2
    count_components(3, [])                        -> 3
    """
    # TODO: cài hàm này
    raise NotImplementedError


def can_finish(n, prerequisites):
    """Course schedule: có học xong được cả n môn 0..n-1 không?

    prerequisites là list cặp (a, b) nghĩa là PHẢI học b trước a.
    Trả về True nếu tồn tại thứ tự học hợp lệ — tức đồ thị ràng buộc
    KHÔNG có chu trình (Kahn topo sort hoặc DFS 3 màu).

    can_finish(2, [(1, 0)])          -> True   (học 0 rồi học 1)
    can_finish(2, [(1, 0), (0, 1)])  -> False  (0 chờ 1, 1 chờ 0: bế tắc)
    """
    # TODO: cài hàm này
    raise NotImplementedError
