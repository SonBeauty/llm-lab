// Lời giải mẫu js03 — Clone sâu và EventEmitter.

export function deepClone(value) {
  if (Array.isArray(value)) return value.map((item) => deepClone(item));
  if (value !== null && typeof value === "object") {
    const out = {};
    for (const key of Object.keys(value)) out[key] = deepClone(value[key]);
    return out;
  }
  return value;
}

export class EventEmitter {
  constructor() {
    this.listeners = {};
  }

  on(event, fn) {
    if (!this.listeners[event]) this.listeners[event] = [];
    this.listeners[event].push(fn);
  }

  off(event, fn) {
    if (!this.listeners[event]) return;
    this.listeners[event] = this.listeners[event].filter((f) => f !== fn);
  }

  emit(event, ...args) {
    const fns = this.listeners[event];
    if (!fns) return 0;
    // chạy trên bản sao: listener tự gỡ mình giữa chừng cũng không lệch vòng lặp
    for (const fn of [...fns]) fn(...args);
    return fns.length;
  }
}
