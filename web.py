#!/usr/bin/env python3
"""llm-lab web IDE — học ngay trong trình duyệt, không cần cài thư viện.

    py web.py                      # mở http://127.0.0.1:5020
    py web.py --port 8080 --no-browser

Server chỉ lắng nghe trên 127.0.0.1 (máy của bạn) và dùng http.server của
thư viện chuẩn. Việc chấm bài chạy trong tiến trình con có timeout, nên code
lặp vô hạn cũng không treo server.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

import learn  # noqa: E402  (lõi chấm bài dùng chung với CLI)

WEB_DIR = os.path.join(ROOT, "web")
STUB_DIR = os.path.join(ROOT, ".stubs")
GRADE_TIMEOUT = 45  # giây (track JS + test hiệu năng cần dư địa)

STATIC = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
    "/app.js": ("app.js", "application/javascript; charset=utf-8"),
}


def backup_stubs():
    """Lưu bản gốc của mỗi bài (chỉ một lần) cho nút 'Khôi phục đề bài'."""
    os.makedirs(STUB_DIR, exist_ok=True)
    for ex in learn.discover():
        ext = os.path.splitext(ex["path"])[1]
        dest = os.path.join(STUB_DIR, f"{ex['id']}{ext}")
        if not os.path.exists(dest):
            shutil.copyfile(ex["path"], dest)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def state():
    """Danh sách bài + trạng thái, cho sidebar."""
    progress = learn.load_progress()
    exercises = [{
        "id": ex["id"],
        "module": ex["module"],
        "track": ex["track_name"],
        "lang": ex["lang"],
        "title": ex["title"],
        "status": progress.get(ex["id"], {}).get("status", "new"),
    } for ex in learn.discover()]
    done = sum(1 for e in exercises if e["status"] == "pass")
    nxt = next((e["id"] for e in exercises if e["status"] != "pass"), None)
    return {"exercises": exercises, "done": done, "total": len(exercises), "next": nxt}


def detail(ex_id):
    """Toàn bộ dữ liệu của một bài: code, bài giảng, gợi ý, lời giải."""
    ex = next((e for e in learn.discover() if e["id"] == ex_id), None)
    if ex is None:
        return None
    lesson_path = os.path.join(os.path.dirname(ex["path"]), "LESSON.md")
    sol_ext = "mjs" if ex["lang"] == "js" else "py"
    solution_path = os.path.join(ROOT, "solutions", f"{ex_id}.{sol_ext}")
    return {
        "id": ex["id"],
        "module": ex["module"],
        "track": ex["track_name"],
        "lang": ex["lang"],
        "title": ex["title"],
        "hints": ex["hints"],
        "file": os.path.relpath(ex["path"], ROOT).replace("\\", "/"),
        "code": read(ex["path"]),
        "lesson": read(lesson_path) if os.path.exists(lesson_path) else "",
        "solution": read(solution_path) if os.path.exists(solution_path) else "",
        "analysis": read(ex["analysis"]) if os.path.exists(ex["analysis"]) else "",
    }


def save_code(ex_id, code):
    """Ghi code vào đúng file bài tập (id được đối chiếu với danh sách bài)."""
    ex = next((e for e in learn.discover() if e["id"] == ex_id), None)
    if ex is None:
        raise KeyError(ex_id)
    with open(ex["path"], "w", encoding="utf-8", newline="\n") as f:
        f.write(code)


def grade(ex_id):
    """Chấm bài trong tiến trình con (có timeout) — trả về dict kết quả."""
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("LLMLAB_USE_SOLUTIONS", None)
    try:
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "learn.py"), "_json", ex_id],
            cwd=ROOT, env=env, capture_output=True, timeout=GRADE_TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return {"status": "fail", "results": [{
            "name": "(hết thời gian)", "status": "fail",
            "message": f"Code chạy quá {GRADE_TIMEOUT} giây — lặp vô hạn "
                       f"hoặc thuật toán quá chậm so với yêu cầu của đề."}]}

    out = proc.stdout.decode("utf-8", "replace").strip().splitlines()
    for line in reversed(out):  # dòng JSON là dòng cuối cùng
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                break
    err = proc.stderr.decode("utf-8", "replace").strip().splitlines()
    return {"status": "fail", "results": [{
        "name": "(lỗi khi chấm)", "status": "fail",
        "message": " / ".join(err[-3:]) or "không đọc được kết quả chấm bài"}]}


def restore_stub(ex_id):
    """Khôi phục đề bài gốc và xoá trạng thái của bài đó."""
    ex = next((e for e in learn.discover() if e["id"] == ex_id), None)
    if ex is None:
        return False
    src = os.path.join(STUB_DIR, f"{ex_id}{os.path.splitext(ex['path'])[1]}")
    if not os.path.exists(src):
        return False
    shutil.copyfile(src, ex["path"])
    progress = learn.load_progress()
    progress.pop(ex_id, None)
    learn.save_progress(progress)
    return True


class Handler(BaseHTTPRequestHandler):
    server_version = "llmlab"

    def log_message(self, fmt, *args):
        pass  # im lặng, không làm rác terminal

    # ------------------------------------------------------------- tiện ích

    def send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def body_json(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length).decode("utf-8")) if length else {}

    # -------------------------------------------------------------- routes

    def do_GET(self):
        path = self.path.split("?")[0]

        if path in STATIC:
            filename, ctype = STATIC[path]
            full = os.path.join(WEB_DIR, filename)
            if not os.path.exists(full):
                return self.send_error(404)
            body = read(full).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return self.wfile.write(body)

        if path == "/api/state":
            return self.send_json(state())

        if path.startswith("/api/exercise/"):
            data = detail(path.rsplit("/", 1)[-1])
            return self.send_json(data) if data else self.send_json(
                {"error": "không có bài này"}, 404)

        self.send_error(404)

    def do_POST(self):
        path = self.path.split("?")[0]
        try:
            data = self.body_json()
        except ValueError:
            return self.send_json({"error": "body không phải JSON"}, 400)

        if path == "/api/save":
            try:
                save_code(data["id"], data["code"])
            except KeyError:
                return self.send_json({"error": "không có bài này"}, 404)
            return self.send_json({"ok": True})

        if path == "/api/run":
            try:
                save_code(data["id"], data["code"])
            except KeyError:
                return self.send_json({"error": "không có bài này"}, 404)
            result = grade(data["id"])
            result["state"] = state()
            return self.send_json(result)

        if path == "/api/restore":
            if not restore_stub(data.get("id", "")):
                return self.send_json({"error": "không khôi phục được"}, 404)
            return self.send_json({"ok": True, "detail": detail(data["id"]),
                                   "state": state()})

        if path == "/api/reset":
            if os.path.exists(learn.PROGRESS_FILE):
                os.remove(learn.PROGRESS_FILE)
            return self.send_json({"ok": True, "state": state()})

        self.send_error(404)


def main():
    parser = argparse.ArgumentParser(description="llm-lab web IDE")
    parser.add_argument("--port", type=int, default=5020)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    backup_stubs()
    url = f"http://127.0.0.1:{args.port}"
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)

    print(f"llm-lab web IDE dang chay: {url}")
    print("Nhan Ctrl+C de dung.")
    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDa dung server.")
        server.server_close()


if __name__ == "__main__":
    main()
