// Lời giải mẫu js02 — Closure.

export function makeCounter(start = 0) {
  let value = start;              // biến này sống trong closure của 3 method
  return {
    inc: () => ++value,
    dec: () => --value,
    get: () => value,
  };
}

export function once(fn) {
  let called = false;
  let result;
  return (...args) => {
    if (!called) {
      called = true;
      result = fn(...args);
    }
    return result;
  };
}

export function memoize(fn) {
  const cache = {};
  return (...args) => {
    const key = JSON.stringify(args);
    if (key in cache) return cache[key];   // "in" chứ không phải if (cache[key])
    cache[key] = fn(...args);
    return cache[key];
  };
}
