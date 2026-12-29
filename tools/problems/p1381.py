"""1381. Design a Stack With Increment Operation"""

PROBLEM = dict(
    num=1381,
    slug='design-a-stack-with-increment-operation',
    title='Design a Stack With Increment Operation',
    diff='Medium',
    topic='Design',
    spec=r"""
Implement `CustomStack`:

* `CustomStack(int maxSize)` — pushes beyond `maxSize` elements are ignored.
* `void push(int x)`, `int pop()` (returns `-1` when empty).
* `void increment(int k, int val)` — add `val` to the bottom `k` elements (all of them if fewer).

**Example**
```
CustomStack(3); push(1); push(2); pop() → 2; push(2); push(3); push(4) (ignored);
increment(5,100); increment(2,100); pop() → 103; pop() → 202; pop() → 201; pop() → -1
```

**Constraints**
* `1 <= maxSize, x, k <= 1000`; up to 1000 calls of each method
""",
    test=r"""
TEST(example) {
    CustomStack s(3);
    s.push(1);
    s.push(2);
    expectEqual(2, s.pop());
    s.push(2);
    s.push(3);
    s.push(4);
    s.increment(5, 100);
    s.increment(2, 100);
    expectEqual(103, s.pop());
    expectEqual(202, s.pop());
    expectEqual(201, s.pop());
    expectEqual(-1, s.pop());
}

TEST(incrementOnEmptyAndReuse) {
    CustomStack s(2);
    s.increment(3, 5);
    s.push(1);
    s.increment(1, 10);
    expectEqual(11, s.pop());
    s.push(7);
    expectEqual(7, s.pop());
}
""",
    versions=[
        dict(
            name='Change the values directly',
            idea='Add the amount to each of the lowest k elements.',
            approach=r"""
**Direct translation.** The stack is an array with a counter. `push` and `pop` are fast, but `increment` touches up to `k` values.

* Time: **O(k)** — for `increment`; O(1) for `push` and `pop`.
* Space: **O(maxSize)** — the array.
""",
            code=r"""
class CustomStack {
    std::vector<int> values;
    int size = 0;

public:
    explicit CustomStack(int maxSize) { values = std::vector<int>(maxSize); }

    void push(int x) {
        if (size < std::ssize(values)) values[size++] = x;
    }

    int pop() { return size == 0 ? -1 : values[--size]; }

    void increment(int k, int val) {
        for (int i = 0; i < std::min(k, size); ++i) values[i] += val;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(m, O) {
  const V = Array(m).fill(''); let s = 0; A.step(`Room for ${m} numbers.`, A.arr('values', V), A.vars({ size: s })); for (const [o, a, b] of O) { if (o === 'push') { const f = s < m; if (f) V[s++] = a; A.step(f ? `push(${a}).` : `push(${a}): the stack is full, ignore it.`, A.arr('values', V, { hl: f ? { [s - 1]: 'ok' } : {} }), A.vars({ size: s })); } else if (o === 'pop') { const r = s ? V[--s] : -1; if (r !== -1) V[s] = ''; A.step(`pop() returns ${r}.`, A.arr('values', V, { hl: r !== -1 ? { [s]: 'bad' } : {} }), A.vars({ size: s })); } else { const n = Math.min(a, s); for (let i = 0; i < n; i++) V[i] += b; A.step(`increment(${a}, ${b}) changes ${n} value${n === 1 ? '' : 's'}.`, A.arr('values', V, { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, 'cur'])) }), A.vars({ size: s })); } }
}
A.scenario('Room for three', 'maxSize 3', () => run(3, [['push', 1], ['push', 2], ['pop'], ['push', 2], ['push', 3], ['push', 4], ['inc', 5, 100], ['inc', 2, 100], ['pop'], ['pop'], ['pop'], ['pop']]));
""",
        ),
        dict(
            name='Lazy increments',
            idea='Store pending increments lazily at the top affected index and pass them down when that element is popped.',
            approach=r"""
**Lazy tags.** Keep `inc[i]`: an amount to be added to elements `0..i`. `increment(k, val)` adds `val` to `inc[min(k, size) - 1]` only.
When popping index `i`, return `stack[i] + inc[i]` and move `inc[i]` down to `inc[i - 1]`, since it also applies below.

* Time: **O(1)** — every operation.
* Space: **O(maxSize)** — one value and one pending increment per place.
""",
            code=r"""
class CustomStack {
    std::vector<int> stack;
    std::vector<int> inc;
    int size = 0;

public:
    explicit CustomStack(int maxSize) {
        stack = std::vector<int>(maxSize);
        inc = std::vector<int>(maxSize);
    }

    void push(int x) {
        if (size < std::ssize(stack)) stack[size++] = x;
    }

    int pop() {
        if (size == 0) return -1;
        int i = --size, v = stack[i] + inc[i];
        if (i > 0) inc[i - 1] += inc[i];
        inc[i] = 0;
        return v;
    }

    void increment(int k, int val) {
        int top = std::min(k, size) - 1;
        if (top >= 0) inc[top] += val;
    }
};
""",
            trace=r"""
function run(max, ops) {
  const st = [], inc = new Array(max).fill(0);
  const view = () => [A.arr('stack', st.length ? st : ['·']), A.arr('lazy inc', inc, { hl: Object.fromEntries(inc.map((v, i) => [i, v ? 'cur' : ''])) })];
  A.step(`A stack of at most ${max}. inc[i] is an amount owed to elements 0..i.`, ...view());
  ops.forEach(([op, a, b]) => {
    if (op === 'push') { const ok = st.length < max; if (ok) st.push(a); A.step(ok ? `push(${a}).` : `push(${a}) ignored: the stack is full.`, ...view()); }
    else if (op === 'inc') { const top = Math.min(a, st.length) - 1; if (top >= 0) inc[top] += b; A.step(`increment(${a}, ${b}): record +${b} at index ${top} only, O(1).`, ...view()); }
    else { if (!st.length) { A.step('pop() on an empty stack → −1.', ...view()); return; } const i = st.length - 1, v = st.pop() + inc[i]; if (i > 0) inc[i - 1] += inc[i]; const pass = inc[i]; inc[i] = 0; A.step(`pop() → ${v - pass} + ${pass} = ${v}.${i > 0 && pass ? ` Pass the +${pass} down to index ${i - 1}.` : ''}`, ...view(), A.text('Returned', v, 'ok')); }
  });
}
A.scenario('Example', 'maxSize 3', () => run(3, [['push', 1], ['push', 2], ['pop'], ['push', 2], ['push', 3], ['push', 4], ['inc', 5, 100], ['inc', 2, 100], ['pop'], ['pop'], ['pop'], ['pop']]));
""",
        ),
    ],
)
