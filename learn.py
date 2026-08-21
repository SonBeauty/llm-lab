#!/usr/bin/env python3
"""llm-lab — tự học Python, LLM & RAG, Thuật toán và JavaScript qua bài tập tự chấm.

Cách dùng:
    py learn.py                  # bảng tiến độ
    py learn.py next             # chấm bài chưa xong đầu tiên
    py learn.py run ex05         # chấm một bài (ex05 / al03 / js07 đều được)
    py learn.py hint ex05        # xem gợi ý cho một bài
    py learn.py analyze ex05     # xem phân tích: cách giải, độ phức tạp, bẫy
    py learn.py check            # chấm toàn bộ
    py learn.py reset            # xoá tiến độ

Cờ --solutions: chấm trên lời giải mẫu trong solutions/ (kiểm tra hệ thống,
không tính vào tiến độ).

Bốn track: p* = Python cơ bản · ex* = LLM & RAG (Python) · al* = Thuật toán
(Python) · js* = JavaScript (cần Node.js 18+ cho track js).
"""

import ast
import glob
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import traceback

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
PROGRESS_FILE = os.path.join(ROOT, "progress.json")
JS_TIMEOUT = 30  # giây cho một lượt chấm track JavaScript

os.system("")  # bật mã màu ANSI trên console Windows
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

GREEN, RED, YELLOW, GREY, CYAN, BOLD, END = (
    "\033[92m", "\033[91m", "\033[93m", "\033[90m", "\033[96m", "\033[1m", "\033[0m"
)

# thứ tự hiển thị các track: (tiền tố thư mục module, khoá, tên hiển thị)
TRACKS = [("p", "python", "Python cơ bản"), ("m", "llm", "LLM & RAG"),
          ("a", "algo", "Thuật toán"), ("j", "js", "JavaScript")]
TRACK_BY_PREFIX = {p: (i, key, name) for i, (p, key, name) in enumerate(TRACKS)}

EX_FILE_RE = re.compile(r"^(ex|al|js|p)\d+_.+\.(py|mjs)$")


# ---------------------------------------------------------------- khám phá bài

def _parse_meta_py(path):
    """Đọc TITLE và HINTS từ file bài tập Python bằng ast (không thực thi code)."""
    meta = {"TITLE": os.path.basename(path), "HINTS": []}
    try:
        with open(path, encoding="utf-8") as f:
            tree = ast.parse(f.read())
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in ("TITLE", "HINTS"):
                        try:
                            meta[target.id] = ast.literal_eval(node.value)
                        except ValueError:
                            pass
    except SyntaxError:
        pass  # file đang sửa dở vẫn hiện trong danh sách
    return meta


def _parse_meta_js(path):
    """Đọc export const TITLE / HINTS từ file .mjs bằng regex (không chạy Node)."""
    meta = {"TITLE": os.path.basename(path), "HINTS": []}
    try:
        with open(path, encoding="utf-8") as f:
            src = f.read()
    except OSError:
        return meta
    m = re.search(r'export const TITLE = "((?:[^"\\]|\\.)*)"', src)
    if m:
        meta["TITLE"] = m.group(1).replace('\\"', '"')
    m = re.search(r"export const HINTS = \[(.*?)\];", src, re.S)
    if m:
        meta["HINTS"] = [h.replace('\\"', '"')
                         for h in re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))]
    return meta


def discover():
    """Quét modules/*/  tìm bài tập .py và .mjs, sắp theo track -> module -> bài."""
    files = []
    for pattern in ("*.py", "*.mjs"):
        files += glob.glob(os.path.join(ROOT, "modules", "*", pattern))

    exercises = []
    for path in files:
        base = os.path.basename(path)
        if not EX_FILE_RE.match(base):
            continue
        ex_id = base.split("_")[0]
        lang = "js" if base.endswith(".mjs") else "py"
        module_dir = os.path.basename(os.path.dirname(path))
        order, track, track_name = TRACK_BY_PREFIX.get(module_dir[0], (99, "khac", "Khác"))
        meta = _parse_meta_js(path) if lang == "js" else _parse_meta_py(path)
        test_ext = "mjs" if lang == "js" else "py"
        exercises.append({
            "id": ex_id,
            "lang": lang,
            "track": track,
            "track_name": track_name,
            "module": module_dir,
            "path": path,
            "title": meta["TITLE"],
            "hints": meta["HINTS"],
            "test": os.path.join(ROOT, "tests", f"test_{ex_id}.{test_ext}"),
            "analysis": os.path.join(ROOT, "solutions", f"{ex_id}.md"),
            "_order": (order, module_dir, base),
        })
    exercises.sort(key=lambda e: e["_order"])
    return exercises


def find_exercise(exercises, raw_id):
    raw_id = raw_id.lower()
    if raw_id.isdigit():                       # "5" -> ex05 (track LLM mặc định)
        raw_id = f"ex{int(raw_id):02d}"
    m = re.match(r"^(ex|al|js|p)(\d+)$", raw_id)  # "al3" -> al03
    if m:
        raw_id = f"{m.group(1)}{int(m.group(2)):02d}"
    for ex in exercises:
        if ex["id"] == raw_id:
            return ex
    print(f"{RED}Không có bài '{raw_id}'. Xem danh sách: py learn.py{END}")
    sys.exit(1)


# ---------------------------------------------------------------- chấm bài

_counter = [0]


def _run_py_tests(ex):
    """Chấm bài Python: nạp file test và chạy các hàm test_* ngay trong tiến trình."""
    _counter[0] += 1
    name = f"_llmlab_test_{ex['id']}_{_counter[0]}"
    spec = importlib.util.spec_from_file_location(name, ex["test"])
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception:
        detail = " / ".join(traceback.format_exc().splitlines()[-3:])
        return "fail", [{"name": "(nạp bài tập)", "status": "fail",
                         "message": f"Lỗi khi nạp bài tập hoặc test: {detail}"}]

    tests = [(n, f) for n, f in vars(mod).items()
             if n.startswith("test_") and callable(f)]
    results = []
    for tname, func in tests:
        try:
            func()
            results.append({"name": tname, "status": "pass", "message": ""})
        except NotImplementedError:
            results.append({"name": tname, "status": "todo",
                            "message": "chưa làm (còn NotImplementedError)"})
        except AssertionError as e:
            tb = traceback.extract_tb(sys.exc_info()[2])
            frame = tb[-1] if tb else None
            loc = f" ({os.path.basename(frame.filename)}:{frame.lineno})" if frame else ""
            # assert không kèm thông điệp -> hiện luôn dòng code đã assert
            detail = str(e) or (frame.line.strip() if frame and frame.line
                                else "assert thất bại")
            results.append({"name": tname, "status": "fail",
                            "message": f"{detail}{loc}"})
        except Exception as e:
            results.append({"name": tname, "status": "fail",
                            "message": f"{type(e).__name__}: {e}"})
    return None, results  # status tổng hợp tính ở run_tests_raw


def _run_js_tests(ex):
    """Chấm bài JavaScript: chạy file test .mjs bằng Node, đọc JSON từ stdout."""
    node = shutil.which("node")
    if node is None:
        return "fail", [{"name": "(thiếu Node.js)", "status": "fail",
                         "message": "Track JavaScript cần Node.js 18+ — tải tại "
                                    "nodejs.org, cài xong mở terminal mới."}]
    try:
        proc = subprocess.run([node, ex["test"]], cwd=ROOT,
                              capture_output=True, timeout=JS_TIMEOUT)
    except subprocess.TimeoutExpired:
        return "fail", [{"name": "(hết thời gian)", "status": "fail",
                         "message": f"Code chạy quá {JS_TIMEOUT} giây — lặp vô hạn, "
                                    f"quên resolve promise, hoặc thuật toán quá chậm."}]

    for line in reversed(proc.stdout.decode("utf-8", "replace").strip().splitlines()):
        line = line.strip()
        if line.startswith("{"):
            try:
                data = json.loads(line)
                return data["status"], data["results"]
            except (ValueError, KeyError):
                break
    err = proc.stderr.decode("utf-8", "replace").strip().splitlines()
    return "fail", [{"name": "(lỗi khi chạy Node)", "status": "fail",
                     "message": " / ".join(err[-3:])[:400] or "không đọc được kết quả test"}]


def run_tests_raw(ex):
    """Chạy file test của một bài. Trả về (status, [{name, status, message}]).

    Lõi chấm bài dùng chung cho CLI (learn.py) và web IDE (web.py).
    """
    if not os.path.exists(ex["test"]):
        return "fail", [{"name": "(thiếu file test)", "status": "fail",
                         "message": f"Không tìm thấy {ex['test']}"}]

    if ex["lang"] == "js":
        status, results = _run_js_tests(ex)
    else:
        status, results = _run_py_tests(ex)

    if status is None:  # tổng hợp từ kết quả từng test
        statuses = [r["status"] for r in results]
        if "fail" in statuses:
            status = "fail"
        elif "todo" in statuses:
            status = "todo"
        else:
            status = "pass" if statuses else "fail"
    return status, results


def run_tests(ex):
    """Bản định dạng cho terminal: trả về (status, các dòng có màu)."""
    status, results = run_tests_raw(ex)
    icon = {"pass": f"  {GREEN}✓{END} ", "fail": f"  {RED}✗{END} ",
            "todo": f"  {YELLOW}…{END} "}
    lines = [icon[r["status"]] + r["name"] + (f" — {r['message']}" if r["message"] else "")
             for r in results]
    return status, lines


# ---------------------------------------------------------------- tiến độ

def load_progress():
    try:
        with open(PROGRESS_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_progress(progress):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, indent=2)


def record(ex, status):
    if os.environ.get("LLMLAB_USE_SOLUTIONS") == "1":
        return  # chấm lời giải mẫu thì không tính tiến độ
    progress = load_progress()
    progress[ex["id"]] = {"status": status}
    save_progress(progress)


# ---------------------------------------------------------------- các lệnh

def cmd_status(exercises):
    progress = load_progress()
    done = sum(1 for e in exercises if progress.get(e["id"], {}).get("status") == "pass")
    total = len(exercises)
    filled = round(30 * done / total) if total else 0

    print(f"\n{BOLD}llm-lab — Python · LLM & RAG · Thuật toán · JavaScript{END}")
    print(f"  [{'#' * filled}{'.' * (30 - filled)}] {done}/{total} bài hoàn thành\n")

    current_track, current_module = None, None
    for e in exercises:
        if e["track_name"] != current_track:
            current_track = e["track_name"]
            current_module = None
            t_done = sum(1 for x in exercises if x["track_name"] == current_track
                         and progress.get(x["id"], {}).get("status") == "pass")
            t_total = sum(1 for x in exercises if x["track_name"] == current_track)
            print(f"{BOLD}━━ {current_track} ({t_done}/{t_total}) ━━{END}")
        if e["module"] != current_module:
            current_module = e["module"]
            print(f"{CYAN}{current_module}{END}")
        st = progress.get(e["id"], {}).get("status")
        icon = {"pass": f"{GREEN}[ OK ]{END}", "fail": f"{RED}[SAI!]{END}",
                "todo": f"{YELLOW}[TODO]{END}"}.get(st, f"{GREY}[    ]{END}")
        print(f"  {icon} {e['id']}  {e['title']}")

    nxt = next((e for e in exercises if progress.get(e["id"], {}).get("status") != "pass"), None)
    print()
    if nxt:
        print(f"Bài tiếp theo: {BOLD}{nxt['id']}{END} — mở file {os.path.relpath(nxt['path'], ROOT)}")
        print(f"Chấm bài:      py learn.py run {nxt['id']}    Gợi ý: py learn.py hint {nxt['id']}")
    else:
        print(f"{GREEN}{BOLD}Bạn đã hoàn thành toàn bộ llm-lab! Chuyển sang playground/ để gọi API thật.{END}")
    print()


def cmd_run(ex):
    print(f"\n{BOLD}{ex['id']} — {ex['title']}{END}  ({os.path.relpath(ex['path'], ROOT)})")
    status, lines = run_tests(ex)
    for line in lines:
        print(line)
    record(ex, status)
    if status == "pass":
        print(f"\n{GREEN}{BOLD}Đạt!{END} Xem phân tích cách giải: py learn.py analyze {ex['id']}"
              f"    Bài kế: py learn.py next\n")
    elif status == "todo":
        todo_marker = "TODO" if ex["lang"] == "js" else "NotImplementedError"
        print(f"\n{YELLOW}Mở file bài tập, tìm các dòng TODO và thay chỗ ném "
              f"{todo_marker} bằng code của bạn.{END}\n")
    else:
        print(f"\n{RED}Chưa đạt.{END} Xem gợi ý: py learn.py hint {ex['id']}\n")
    return status


def cmd_next(exercises):
    progress = load_progress()
    nxt = next((e for e in exercises if progress.get(e["id"], {}).get("status") != "pass"), None)
    if nxt is None:
        print(f"{GREEN}Không còn bài nào — bạn đã hoàn thành tất cả!{END}")
        return
    cmd_run(nxt)


def cmd_check(exercises):
    print(f"\n{BOLD}Chấm toàn bộ {len(exercises)} bài…{END}\n")
    results = {}
    current_track = None
    for ex in exercises:
        if ex["track_name"] != current_track:
            current_track = ex["track_name"]
            print(f"{BOLD}━━ {current_track} ━━{END}")
        status, lines = run_tests(ex)
        results[ex["id"]] = status
        record(ex, status)
        icon = {"pass": f"{GREEN}[ OK ]{END}", "fail": f"{RED}[SAI!]{END}",
                "todo": f"{YELLOW}[TODO]{END}"}[status]
        print(f"{icon} {ex['id']}  {ex['title']}")
        if status == "fail":
            for line in lines:
                if "✗" in line:
                    print(f"    {line.strip()}")
    passed = sum(1 for s in results.values() if s == "pass")
    print(f"\n{BOLD}Kết quả: {passed}/{len(exercises)} bài đạt.{END}\n")
    return results


def cmd_hint(ex):
    print(f"\n{BOLD}Gợi ý cho {ex['id']} — {ex['title']}{END}\n")
    if not ex["hints"]:
        print("  (bài này không có gợi ý riêng — đọc kỹ đề trong file bài tập)")
    for i, hint in enumerate(ex["hints"], 1):
        print(f"  {i}. {hint}")
    sol_ext = "mjs" if ex["lang"] == "js" else "py"
    print(f"\n  Bí quá? So sánh với lời giải mẫu: solutions\\{ex['id']}.{sol_ext}")
    print(f"  Nhưng hãy tự thử ít nhất 30 phút trước khi mở nó ra.\n")


def cmd_analyze(ex):
    if not os.path.exists(ex["analysis"]):
        print(f"{YELLOW}Bài {ex['id']} chưa có bài phân tích.{END}")
        return
    with open(ex["analysis"], encoding="utf-8") as f:
        print("\n" + f.read().strip() + "\n")


def cmd_reset():
    if os.path.exists(PROGRESS_FILE):
        os.remove(PROGRESS_FILE)
    print("Đã xoá tiến độ. Bắt đầu lại từ đầu: py learn.py")


def main():
    args = list(sys.argv[1:])
    if "--solutions" in args:
        args.remove("--solutions")
        os.environ["LLMLAB_USE_SOLUTIONS"] = "1"
        print(f"{YELLOW}(chế độ kiểm tra: chấm trên lời giải mẫu trong solutions/){END}")

    exercises = discover()
    if not exercises:
        print(f"{RED}Không tìm thấy bài tập nào trong modules/.{END}")
        sys.exit(1)

    cmd = args[0] if args else "status"
    if cmd in ("status", "list"):
        cmd_status(exercises)
    elif cmd == "run" and len(args) >= 2:
        cmd_run(find_exercise(exercises, args[1]))
    elif cmd == "next":
        cmd_next(exercises)
    elif cmd == "check":
        cmd_check(exercises)
    elif cmd == "hint" and len(args) >= 2:
        cmd_hint(find_exercise(exercises, args[1]))
    elif cmd in ("analyze", "phantich") and len(args) >= 2:
        cmd_analyze(find_exercise(exercises, args[1]))
    elif cmd == "reset":
        cmd_reset()
    elif cmd == "_json" and len(args) >= 2:
        # lệnh nội bộ: web.py gọi qua subprocess để chấm bài an toàn (có timeout)
        ex = find_exercise(exercises, args[1])
        status, results = run_tests_raw(ex)
        record(ex, status)
        print(json.dumps({"status": status, "results": results}, ensure_ascii=False))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
