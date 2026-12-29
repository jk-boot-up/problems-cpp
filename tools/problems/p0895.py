"""895. Maximum Frequency Stack"""

PROBLEM = dict(
    num=895,
    slug='maximum-frequency-stack',
    title='Maximum Frequency Stack',
    diff='Hard',
    topic='Design',
    spec=r"""
Design a stack with `push(val)` and `pop()`, which removes and returns the most frequent value; among equally frequent ones, the one closest to the top.

**Example**
```
push 5, 7, 5, 7, 4, 5; pop → 5, pop → 7, pop → 5, pop → 4
```

**Constraints**
* up to `2 * 10^4` calls; `pop` is never called on an empty stack
""",
    test=r"""
TEST(examples) {
    FreqStack s;
    for (int x : std::vector<int>{5, 7, 5, 7, 4, 5}) s.push(x);
    expectEqual(5, s.pop());
    expectEqual(7, s.pop());
    expectEqual(5, s.pop());
    expectEqual(4, s.pop());
    s.push(7);
    expectEqual(7, s.pop());
    expectEqual(7, s.pop());
    expectEqual(5, s.pop());
}
""",
    versions=[
        dict(
            name='Heap of (frequency, time)',
            idea='Order all copies by frequency, then by time of insertion.',
            approach=r"""
**Priority queue.** Every push adds `(copy number, time, value)` to a max-heap. The largest entry is what must be popped.

* Time: **O(log n)** — per call.
* Space: **O(n)** — the heap.
""",
            code=r"""
class FreqStack {
    MyHashMap<int, int> count;
    struct HeapOrder {
        bool operator()(const std::vector<int>& a, const std::vector<int>& b) const {
            return a[0] != b[0] ? b[0] > a[0] : b[1] > a[1];
        }
    };
    std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, HeapOrder> heap;
    int time = 0;

public:
    FreqStack() {}

    void push(int val) { heap.push({++count[val], time++, val}); }

    int pop() {
        int val = heap.top()[2];
        heap.pop();
        --count[val];
        return val;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(ops) {
  const c = {}; let h = [], t = 0; const V = () => A.grid('heap in order: copy number, time, value', h.length ? h.map(x => x.slice()) : [['empty']], { hl: h.length ? { '0,2': 'cur' } : {} }); A.step('Entries are ordered by copy number, then by time.', V()); for (const x of ops) { if (x !== 'pop') { c[x] = (c[x] || 0) + 1; h.push([c[x], t++, x]); h.sort((a, b) => b[0] - a[0] || b[1] - a[1]); A.step(`push(${x}) as copy ${c[x]}.`, V()); } else { const v = h.shift()[2]; c[v]--; A.step(`pop(): ${v}.`, V(), A.text('Returned', v, 'ok')); } }
}
A.scenario('LeetCode example', '6 pushes, 4 pops', () => run([5, 7, 5, 7, 4, 5, 'pop', 'pop', 'pop', 'pop']));
""",
        ),
        dict(
            name='A stack for every frequency',
            idea='The n-th copy of a value goes on stack n; pop from the highest stack that is not empty.',
            approach=r"""
**Layers of copies.** Count each value. The first copy of a value goes on stack 1, the second on stack 2, and so on. Every value stays on all lower stacks too. The top of the highest stack is the most frequent and, among those, the latest value. When that stack becomes empty the
highest frequency drops by exactly one.

* Time: **O(1)** — per call.
* Space: **O(n)** — one entry per pushed value.
""",
            code=r"""
class FreqStack {
    MyHashMap<int, int> count;
    std::vector<std::deque<int>> layers;

public:
    FreqStack() {}

    void push(int val) {
        int f = ++count[val];
        if (f > std::ssize(layers)) layers.emplace_back();
        layers[f - 1].push_front(val);
    }

    int pop() {
        const int front = layers.back().front();
        layers.back().pop_front();
        int val = front;
        if (layers.back().empty()) layers.pop_back();
        --count[val];
        return val;
    }
};
""",
            trace=r"""
function run(ops) {
  const c = {}, L = []; const V = h => [A.grid('stacks by frequency (top on the right)', L.length ? L.map((l, i) => [`×${i + 1}`, ...l]) : [['×1']], { hl: h ? { [h]: 'ok' } : {} }), A.map('count', c)]; A.step('One stack for each number of copies.', V()); for (const x of ops) { if (x !== 'pop') { c[x] = (c[x] || 0) + 1; (L[c[x] - 1] ||= []).push(x); A.step(`push(${x}): copy number ${c[x]} goes on stack ×${c[x]}.`, V(`${c[x] - 1},${L[c[x] - 1].length}`)); } else { const f = L.length, v = L.at(-1).pop(); if (!L.at(-1).length) L.pop(); c[v]--; A.step(`pop(): the highest stack, ×${f}, gives ${v}.`, V(), A.text('Returned', v, 'ok')); } }
}
A.scenario('LeetCode example', '6 pushes, 4 pops', () => run([5, 7, 5, 7, 4, 5, 'pop', 'pop', 'pop', 'pop']));
A.scenario('Push after pop', 'two values', () => run([1, 1, 2, 'pop', 2, 'pop', 'pop']));
""",
        ),
    ],
)
