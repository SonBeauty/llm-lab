// Bộ khung test cho track JavaScript của llm-lab.
//
// File test dùng thế này:
//
//   import { loadTarget, runTests, assert, assertEq } from "./_jsharness.mjs";
//   let ex, loadError = null;
//   try { ex = await loadTarget("js01"); } catch (e) { loadError = e; }
//   await runTests(loadError ? { "(nạp bài tập)": () => { throw loadError; } } : {
//     test_abc() { assertEq(ex.myMap([1], x => x + 1), [2]); },
//   });
//
// Quy ước "chưa làm": hàm trong đề ném  throw new Error("TODO")  — harness
// coi mọi lỗi có message bắt đầu bằng "TODO" là trạng thái todo.

import { readdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));

/** Nạp module bài tập (hoặc lời giải mẫu nếu LLMLAB_USE_SOLUTIONS=1). */
export async function loadTarget(exId) {
  let file = null;
  if (process.env.LLMLAB_USE_SOLUTIONS === "1") {
    file = join(ROOT, "solutions", exId + ".mjs");
  } else {
    const modulesDir = join(ROOT, "modules");
    outer:
    for (const dir of readdirSync(modulesDir)) {
      let entries;
      try { entries = readdirSync(join(modulesDir, dir)); } catch { continue; }
      for (const f of entries) {
        if (f.startsWith(exId + "_") && f.endsWith(".mjs")) {
          file = join(modulesDir, dir, f);
          break outer;
        }
      }
    }
  }
  if (!file) throw new Error("Không tìm thấy bài " + exId);
  return await import(pathToFileURL(file).href);
}

export function assert(cond, msg) {
  if (!cond) throw new Error(msg || "assert thất bại");
}

/** So sánh sâu qua JSON.stringify — đủ dùng cho mảng/object thuần. */
export function assertEq(actual, expected, msg) {
  const a = JSON.stringify(actual);
  const b = JSON.stringify(expected);
  if (a !== b) {
    throw new Error((msg ? msg + " — " : "") + `nhận ${a}, kỳ vọng ${b}`);
  }
}

/** Đo thời gian một hàm (sync hoặc async), trả về mili-giây. */
export async function timeIt(fn) {
  const start = process.hrtime.bigint();
  await fn();
  return Number(process.hrtime.bigint() - start) / 1e6;
}

/** Chạy {tên: hàm test}, in JSON {status, results} ra stdout cho learn.py đọc. */
export async function runTests(tests) {
  const results = [];
  for (const [name, fn] of Object.entries(tests)) {
    try {
      await fn();
      results.push({ name, status: "pass", message: "" });
    } catch (err) {
      const msg = String((err && err.message) || err);
      if (/^TODO/.test(msg)) {
        results.push({ name, status: "todo", message: "chưa làm (còn TODO)" });
      } else {
        results.push({ name, status: "fail", message: msg.slice(0, 300) });
      }
    }
  }
  const status = results.some((r) => r.status === "fail") ? "fail"
    : results.some((r) => r.status === "todo") ? "todo"
    : results.length ? "pass" : "fail";
  console.log(JSON.stringify({ status, results }));
}
