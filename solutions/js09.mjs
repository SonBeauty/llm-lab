// Lời giải mẫu js09 — Store kiểu Redux.

export function createStore(reducer, initialState) {
  let state = initialState;
  const listeners = [];

  return {
    getState: () => state,

    dispatch(action) {
      state = reducer(state, action);
      for (const fn of [...listeners]) fn();
      return action;
    },

    subscribe(fn) {
      listeners.push(fn);
      return function unsubscribe() {
        const i = listeners.indexOf(fn);
        if (i !== -1) listeners.splice(i, 1);   // -1 sẽ gỡ nhầm phần tử cuối
      };
    },
  };
}

export function combineReducers(reducersMap) {
  return (state = {}, action) => {
    const next = {};
    for (const key of Object.keys(reducersMap)) {
      next[key] = reducersMap[key](state[key], action);
    }
    return next;
  };
}
