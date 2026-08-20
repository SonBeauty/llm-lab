/* llm-lab web IDE — editor, chấm bài, bài giảng. Không phụ thuộc thư viện ngoài. */

const $ = (sel) => document.querySelector(sel);

const editor = $("#editor");
const highlight = $("#highlight").firstElementChild;
const gutter = $("#gutter");

let appState = null;      // {exercises, done, total, next}
let current = null;       // dữ liệu bài đang mở
let dirty = false;
let saveTimer = null;
let solutionShown = false;
let analysisShown = false;

/* ------------------------------------------------------------ tiện ích */

function escapeHtml(s) {
  return s.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
}

function toast(text) {
  const el = $("#toast");
  el.textContent = text;
  el.classList.add("is-on");
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove("is-on"), 1800);
}

async function api(path, options) {
  const res = await fetch(path, options);
  if (!res.ok) throw new Error(`${res.status}`);
  return res.json();
}

const post = (path, body) =>
  api(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

/* -------------------------------------------------- tô màu cú pháp Python */

const KEYWORDS =
  "False|None|True|and|as|assert|async|await|break|class|continue|def|del|elif|" +
  "else|except|finally|for|from|global|if|import|in|is|lambda|nonlocal|not|or|" +
  "pass|raise|return|self|try|while|with|yield";

const TOKEN = new RegExp(
  "(" +
  '"""[\\s\\S]*?"""' + "|" + "'''[\\s\\S]*?'''" + "|" +      // docstring
  '"(?:\\\\.|[^"\\\\\\n])*"' + "|" + "'(?:\\\\.|[^'\\\\\\n])*'" + "|" +  // chuỗi
  "#[^\\n]*" + "|" +                                          // chú thích
  "\\b(?:def|class)[ \\t]+\\w+" + "|" +                       // def/class + tên
  "\\b(?:" + KEYWORDS + ")\\b" + "|" +                        // từ khoá
  "\\b\\d[\\d_]*\\.?\\d*\\b" +                                // số
  ")",
  "g"
);

function highlightPython(code) {
  return escapeHtml(code).replace(TOKEN, (tok) => {
    const defMatch = tok.match(/^(def|class)([ \t]+)(\w+)$/);
    if (defMatch) {
      return `<span class="tok-kw">${defMatch[1]}</span>${defMatch[2]}` +
             `<span class="tok-def">${defMatch[3]}</span>`;
    }
    const c = tok[0];
    if (c === "#") return `<span class="tok-com">${tok}</span>`;
    if (c === '"' || c === "'") return `<span class="tok-str">${tok}</span>`;
    if (c >= "0" && c <= "9") return `<span class="tok-num">${tok}</span>`;
    return `<span class="tok-kw">${tok}</span>`;
  });
}

const JS_KEYWORDS =
  "async|await|break|case|catch|class|const|continue|default|delete|do|else|" +
  "export|extends|finally|for|from|function|if|import|in|instanceof|let|new|" +
  "of|return|static|super|switch|this|throw|try|typeof|var|void|while|yield|" +
  "true|false|null|undefined";

const JS_TOKEN = new RegExp(
  "(" +
  "`(?:\\\\.|[^`\\\\])*`" + "|" +                          // template literal
  '"(?:\\\\.|[^"\\\\\\n])*"' + "|" + "'(?:\\\\.|[^'\\\\\\n])*'" + "|" +
  "/\\*[\\s\\S]*?\\*/" + "|" + "//[^\\n]*" + "|" +          // chú thích
  "\\b(?:function|class)[ \\t]+\\w+" + "|" +
  "\\b(?:" + JS_KEYWORDS + ")\\b" + "|" +
  "\\b\\d[\\d_]*\\.?\\d*\\b" +
  ")",
  "g"
);

function highlightJs(code) {
  return escapeHtml(code).replace(JS_TOKEN, (tok) => {
    const defMatch = tok.match(/^(function|class)([ \t]+)(\w+)$/);
    if (defMatch) {
      return `<span class="tok-kw">${defMatch[1]}</span>${defMatch[2]}` +
             `<span class="tok-def">${defMatch[3]}</span>`;
    }
    const c = tok[0];
    if (c === "/" ) return `<span class="tok-com">${tok}</span>`;
    if (c === '"' || c === "'" || c === "`") return `<span class="tok-str">${tok}</span>`;
    if (c >= "0" && c <= "9") return `<span class="tok-num">${tok}</span>`;
    return `<span class="tok-kw">${tok}</span>`;
  });
}

function highlightCode(code) {
  return current && current.lang === "js" ? highlightJs(code) : highlightPython(code);
}

function paint() {
  const code = editor.value;
  highlight.innerHTML = highlightCode(code) + "\n";
  const lines = code.split("\n").length;
  if (paint._lines !== lines) {
    paint._lines = lines;
    gutter.textContent = Array.from({ length: lines }, (_, i) => i + 1).join("\n");
  }
  syncScroll();
}

function syncScroll() {
  const pre = highlight.parentElement;
  pre.scrollTop = editor.scrollTop;
  pre.scrollLeft = editor.scrollLeft;
  gutter.scrollTop = editor.scrollTop;
}

/* --------------------------------------------------- phím tắt trong editor */

/** Chèn text tại con trỏ, vẫn giữ được Ctrl+Z của trình duyệt. */
function insertText(text) {
  let ok = false;
  try { ok = document.execCommand("insertText", false, text); } catch (e) { ok = false; }
  if (!ok) {
    const { selectionStart: a, selectionEnd: b, value } = editor;
    editor.value = value.slice(0, a) + text + value.slice(b);
    editor.selectionStart = editor.selectionEnd = a + text.length;
  }
  markDirty();
}

function indentSelection(dedent) {
  const { value } = editor;
  const start = value.lastIndexOf("\n", editor.selectionStart - 1) + 1;
  const end = editor.selectionEnd;
  const block = value.slice(start, end);
  const changed = dedent
    ? block.replace(/^ {1,4}/gm, "")
    : block.replace(/^/gm, "    ");
  editor.selectionStart = start;
  editor.selectionEnd = end;
  insertText(changed);
  editor.selectionStart = start;
  editor.selectionEnd = start + changed.length;
}

editor.addEventListener("keydown", (e) => {
  const ctrl = e.ctrlKey || e.metaKey;

  if (ctrl && e.key === "Enter") { e.preventDefault(); runTests(); return; }
  if (ctrl && e.key.toLowerCase() === "s") { e.preventDefault(); saveCode(true); return; }

  if (e.key === "Tab") {
    e.preventDefault();
    const multiline = editor.value
      .slice(editor.selectionStart, editor.selectionEnd).includes("\n");
    if (multiline || e.shiftKey) indentSelection(e.shiftKey);
    else insertText("    ");
    paint();
    return;
  }

  if (e.key === "Enter") {
    e.preventDefault();
    const upto = editor.value.slice(0, editor.selectionStart);
    const line = upto.slice(upto.lastIndexOf("\n") + 1);
    const indent = (line.match(/^[ \t]*/) || [""])[0];
    const opener = current && current.lang === "js" ? /[{([]\s*$/ : /:\s*$/;
    const extra = opener.test(line) ? "    " : "";
    insertText("\n" + indent + extra);
    paint();
    return;
  }
});

editor.addEventListener("input", () => { markDirty(); paint(); });
editor.addEventListener("scroll", syncScroll);

/* ------------------------------------------------------------ lưu & chấm */

function markDirty() {
  dirty = true;
  $("#save-state").textContent = "chưa lưu";
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => saveCode(false), 900);
}

async function saveCode(showToast) {
  if (!current || !dirty) return;
  clearTimeout(saveTimer);
  await post("/api/save", { id: current.id, code: editor.value });
  dirty = false;
  $("#save-state").textContent = "đã lưu";
  if (showToast) toast("Đã lưu " + current.file);
}

async function runTests() {
  if (!current) return;
  const btn = $("#btn-run");
  btn.disabled = true;
  btn.textContent = "⏳ Đang chấm…";
  clearTimeout(saveTimer);
  try {
    const res = await post("/api/run", { id: current.id, code: editor.value });
    dirty = false;
    $("#save-state").textContent = "đã lưu";
    renderResults(res);
    appState = res.state;
    renderSidebar();
  } catch (err) {
    toast("Lỗi khi chấm bài: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "▶ Chấm bài";
  }
}

function renderResults(res) {
  const summary = $("#results-summary");
  const passed = res.results.filter((r) => r.status === "pass").length;
  summary.className = "results-summary s-" + res.status;
  summary.textContent = `${passed}/${res.results.length} test đạt`;

  const banner = {
    pass: ['ok', 'Đạt! Bấm bài kế tiếp trong danh sách bên trái để học tiếp.'],
    todo: ['todo', 'Vẫn còn hàm chưa làm — tìm các dòng TODO và thay chỗ báo chưa làm (raise NotImplementedError / throw new Error(\"TODO\")) bằng code của bạn.'],
    fail: ['fail', 'Chưa đạt. Đọc dòng lỗi bên dưới, hoặc mở tab Gợi ý ở panel bên phải.'],
  }[res.status];

  const mark = { pass: "✓", fail: "✗", todo: "…" };
  $("#results-list").innerHTML =
    `<li class="banner ${banner[0]}">${banner[1]}</li>` +
    res.results.map((r) => `
      <li class="r-${r.status}">
        <span class="mark">${mark[r.status]}</span>
        <span><span class="name">${escapeHtml(r.name)}</span>${
          r.message ? ` <span class="msg">— ${escapeHtml(r.message)}</span>` : ""
        }</span>
      </li>`).join("");
}

/* ------------------------------------------------------------- markdown */

function inlineMd(text) {
  return escapeHtml(text)
    .split(/(`[^`]+`)/g)
    .map((part) => {
      if (part.length > 1 && part.startsWith("`") && part.endsWith("`")) {
        return `<code>${part.slice(1, -1)}</code>`;
      }
      return part
        .replace(/\[([^\]]+)\]\(([^)]+)\)/g,
                 '<a href="$2" target="_blank" rel="noopener">$1</a>')
        .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<em>$2</em>");
    })
    .join("");
}

function renderMarkdown(src) {
  const fences = [];
  src = src.replace(/```(\w*)\n([\s\S]*?)```/g, (m, lang, code) => {
    fences.push(`<pre><code>${escapeHtml(code.replace(/\n+$/, ""))}</code></pre>`);
    return `@@FENCE${fences.length - 1}@@`;
  });

  const lines = src.split("\n");
  const out = [];
  let i = 0;

  const isTableSep = (s) => /^\s*\|?[\s:-]*-[\s:|-]*\|?\s*$/.test(s) && s.includes("-");
  const cells = (row) => row.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim());

  while (i < lines.length) {
    const line = lines[i];
    const fence = line.trim().match(/^@@FENCE(\d+)@@$/);

    if (fence) { out.push(fences[+fence[1]]); i++; }
    else if (!line.trim()) { i++; }
    else if (/^#{1,6}\s/.test(line)) {
      const level = line.match(/^#+/)[0].length;
      out.push(`<h${level}>${inlineMd(line.replace(/^#+\s*/, ""))}</h${level}>`);
      i++;
    }
    else if (/^\s*(-{3,}|\*{3,})\s*$/.test(line)) { out.push("<hr>"); i++; }
    else if (line.includes("|") && i + 1 < lines.length && isTableSep(lines[i + 1])) {
      const head = cells(line);
      i += 2;
      const body = [];
      while (i < lines.length && lines[i].includes("|") && lines[i].trim()) {
        body.push(cells(lines[i])); i++;
      }
      out.push(
        "<table><thead><tr>" +
        head.map((c) => `<th>${inlineMd(c)}</th>`).join("") +
        "</tr></thead><tbody>" +
        body.map((r) => "<tr>" + r.map((c) => `<td>${inlineMd(c)}</td>`).join("") + "</tr>").join("") +
        "</tbody></table>"
      );
    }
    else if (/^\s*[-*]\s+/.test(line) || /^\s*\d+\.\s+/.test(line)) {
      const ordered = /^\s*\d+\.\s+/.test(line);
      const items = [];
      const re = ordered ? /^\s*\d+\.\s+/ : /^\s*[-*]\s+/;
      while (i < lines.length && re.test(lines[i])) {
        items.push(inlineMd(lines[i].replace(re, ""))); i++;
      }
      const tag = ordered ? "ol" : "ul";
      out.push(`<${tag}>` + items.map((t) => `<li>${t}</li>`).join("") + `</${tag}>`);
    }
    else {
      const para = [];
      while (i < lines.length && lines[i].trim() &&
             !/^#{1,6}\s/.test(lines[i]) && !/^\s*[-*]\s+/.test(lines[i]) &&
             !/^@@FENCE\d+@@$/.test(lines[i].trim())) {
        para.push(lines[i]); i++;
      }
      out.push(`<p>${inlineMd(para.join(" "))}</p>`);
    }
  }
  return out.join("\n");
}

/* ----------------------------------------------------------- giao diện */

function renderSidebar() {
  const { exercises, done, total } = appState;
  $("#progress-fill").style.width = total ? `${(done / total) * 100}%` : "0";
  $("#progress-count").textContent = `${done}/${total}`;

  let html = "";
  let track = null;
  let module = null;
  for (const ex of exercises) {
    if (ex.track !== track) {
      track = ex.track;
      module = null;
      const tDone = exercises.filter((e) => e.track === track && e.status === "pass").length;
      const tTotal = exercises.filter((e) => e.track === track).length;
      html += `<div class="track-label">${escapeHtml(track)}<span>${tDone}/${tTotal}</span></div>`;
    }
    if (ex.module !== module) {
      module = ex.module;
      html += `<div class="module-label">${escapeHtml(module)}</div>`;
    }
    const active = current && current.id === ex.id ? " is-active" : "";
    html += `
      <button class="ex-item s-${ex.status}${active}" data-id="${ex.id}">
        <span class="dot"></span>
        <span class="num">${ex.id}</span>
        <span class="name">${escapeHtml(ex.title)}</span>
      </button>`;
  }
  $("#ex-list").innerHTML = html;
  $("#ex-list").querySelectorAll(".ex-item").forEach((btn) => {
    btn.addEventListener("click", () => openExercise(btn.dataset.id));
  });
}

function renderPanel() {
  $("#tab-lesson").innerHTML = current.lesson
    ? `<div class="md">${renderMarkdown(current.lesson)}</div>`
    : '<p class="md">Module này chưa có bài giảng.</p>';

  $("#tab-hints").innerHTML = current.hints.length
    ? `<ul class="hint-list">` +
      current.hints.map((h, n) =>
        `<li><span class="n">GỢI Ý ${n + 1}</span><div>${inlineMd(h)}</div></li>`
      ).join("") + `</ul>`
    : '<p class="md">Bài này không có gợi ý riêng — đọc kỹ docstring trong đề bài.</p>';

  solutionShown = false;
  renderSolutionTab();
  analysisShown = false;
  renderAnalysisTab();
}

function renderAnalysisTab() {
  const box = $("#tab-analysis");
  if (!current.analysis) {
    box.innerHTML = '<p class="md">Bài này chưa có bài phân tích.</p>';
    return;
  }
  if (!analysisShown) {
    box.innerHTML = `
      <button class="reveal" id="btn-reveal-analysis">
        <strong>Phân tích cách giải đang được ẩn</strong>
        Bài phân tích bàn thẳng vào lời giải (độ phức tạp, bẫy, ứng dụng thật).
        Hãy tự làm trước — làm xong quay lại đọc sẽ thấm hơn nhiều.
      </button>`;
    $("#btn-reveal-analysis").addEventListener("click", () => {
      analysisShown = true;
      renderAnalysisTab();
    });
    return;
  }
  box.innerHTML = `<div class="md">${renderMarkdown(current.analysis)}</div>`;
}

function renderSolutionTab() {
  const box = $("#tab-solution");
  if (!current.solution) {
    box.innerHTML = '<p class="md">Bài này chưa có lời giải mẫu.</p>';
    return;
  }
  if (!solutionShown) {
    box.innerHTML = `
      <button class="reveal" id="btn-reveal">
        <strong>Lời giải mẫu đang được ẩn</strong>
        Hãy tự thử ít nhất 30 phút trước đã — tự nghĩ ra mới là lúc bạn thật sự học.
        Bấm vào đây nếu bạn đã bí thật sự.
      </button>`;
    $("#btn-reveal").addEventListener("click", () => {
      solutionShown = true;
      renderSolutionTab();
    });
    return;
  }
  box.innerHTML = `<div class="md"><pre><code>${highlightCode(current.solution)}</code></pre></div>`;
}

async function openExercise(id) {
  await saveCode(false);
  current = await api(`/api/exercise/${id}`);
  localStorage.setItem("llmlab:last", id);

  $("#ex-id").textContent = current.id;
  $("#ex-title").textContent = current.title;
  $("#ex-file").textContent = current.file;
  $("#save-state").textContent = "";

  editor.value = current.code;
  dirty = false;
  paint._lines = -1;
  paint();
  editor.scrollTop = 0;
  syncScroll();

  $("#results-summary").className = "results-summary";
  $("#results-summary").textContent = "Chưa chấm lần nào";
  $("#results-list").innerHTML =
    '<li class="results-empty">Viết code rồi bấm <strong>▶ Chấm bài</strong> (hoặc Ctrl+Enter) để chạy test.</li>';

  renderPanel();
  renderSidebar();
  showTab("lesson");
}

function showTab(name) {
  document.querySelectorAll(".tab").forEach((t) =>
    t.classList.toggle("is-active", t.dataset.tab === name));
  document.querySelectorAll(".tab-body").forEach((b) =>
    b.classList.toggle("is-hidden", b.id !== `tab-${name}`));
}

/* ------------------------------------------------------------- sự kiện */

document.querySelectorAll(".tab").forEach((tab) =>
  tab.addEventListener("click", () => showTab(tab.dataset.tab)));

$("#btn-panel").addEventListener("click", () =>
  document.body.classList.toggle("panel-open"));

$("#btn-run").addEventListener("click", runTests);
$("#btn-save").addEventListener("click", () => saveCode(true));

$("#btn-restore").addEventListener("click", async () => {
  if (!current) return;
  if (!confirm(`Khôi phục ${current.file} về đề bài gốc? Code bạn đã viết trong bài này sẽ mất.`)) return;
  const res = await post("/api/restore", { id: current.id });
  current = res.detail;
  appState = res.state;
  editor.value = current.code;
  dirty = false;
  paint();
  renderSidebar();
  toast("Đã khôi phục đề bài gốc");
});

$("#btn-reset").addEventListener("click", async () => {
  if (!confirm("Xoá toàn bộ tiến độ học? (code bạn đã viết vẫn giữ nguyên)")) return;
  const res = await post("/api/reset", {});
  appState = res.state;
  renderSidebar();
  toast("Đã xoá tiến độ");
});

$("#theme-toggle").addEventListener("click", () => {
  const now = document.documentElement.getAttribute("data-theme");
  const next = now === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("llmlab:theme", next);
});

document.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); runTests(); }
});

window.addEventListener("beforeunload", () => {
  if (dirty && current) {
    navigator.sendBeacon("/api/save",
      new Blob([JSON.stringify({ id: current.id, code: editor.value })],
               { type: "application/json" }));
  }
});

/* ------------------------------------------------------------ khởi động */

(async function init() {
  const theme = localStorage.getItem("llmlab:theme");
  if (theme) document.documentElement.setAttribute("data-theme", theme);

  appState = await api("/api/state");
  renderSidebar();

  const last = localStorage.getItem("llmlab:last");
  const known = appState.exercises.some((e) => e.id === last);
  await openExercise(known ? last : (appState.next || appState.exercises[0].id));
})();
