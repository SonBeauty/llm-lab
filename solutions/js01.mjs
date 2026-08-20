// Lời giải mẫu js01 — Hàm bậc cao.

export function myMap(arr, fn) {
  const out = [];
  for (let i = 0; i < arr.length; i++) {
    out.push(fn(arr[i], i));
  }
  return out;
}

export function myFilter(arr, fn) {
  const out = [];
  for (let i = 0; i < arr.length; i++) {
    if (fn(arr[i], i)) out.push(arr[i]);
  }
  return out;
}

export function myReduce(arr, fn, initial) {
  let acc = initial;
  for (let i = 0; i < arr.length; i++) {
    acc = fn(acc, arr[i], i);
  }
  return acc;
}

export function groupBy(arr, keyFn) {
  const groups = {};
  for (const item of arr) {
    const key = keyFn(item);
    if (!(key in groups)) groups[key] = [];
    groups[key].push(item);
  }
  return groups;
}
