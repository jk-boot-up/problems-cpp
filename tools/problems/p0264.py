"""264. Ugly Number II"""

PROBLEM = dict(
    num=264,
    slug='ugly-number-ii',
    title='Ugly Number II',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the `n`-th ugly number (prime factors only 2, 3 and 5; the sequence starts `1, 2, 3, 4, 5, 6, 8, 9, 10, 12, …`).

**Example**
```
n = 10 → 12
n = 1  → 1
```

**Constraints**
* `1 <= n <= 1690`
""",
    test=r"""
static UglyNumberII solution;

static void nth(int n, int expected) { expectEqual(expected, solution.nthUglyNumber(n)); }

TEST(nthTable) {
    nth(1, 1);
    nth(2, 2);
    nth(7, 8);
    nth(10, 12);
    nth(11, 15);
    nth(1690, 2123366400);
}
""",
    versions=[
        dict(
            name='Min-heap with a seen set',
            idea='Pop the smallest ugly number and push its ×2, ×3, ×5 multiples, skipping ones already queued.',
            approach=r"""
**Heap.** Start the heap with 1. Pop `n` times; after each pop push `x·2`, `x·3`, `x·5` unless they are already in a `MyHashSet`. The
`n`-th pop is the answer. Use `long long`, since multiples can pass `2^31`.

* Time: **O(n log n)** — `3n` pushes into a heap of size `O(n)`.
* Space: **O(n)** — the heap and the set.
""",
            code=r"""
class UglyNumberII {
public:
    int nthUglyNumber(int n) {
        std::priority_queue<long long, std::vector<long long>, std::greater<>> heap;
        MyHashSet<long long> queued;
        heap.push(1LL);
        queued.insert(1LL);
        long long x = 1;
        for (int k = 0; k < n; ++k) {
            x = heap.top();
            heap.pop();
            for (long long f : std::vector<long long>{2, 3, 5})
                if (queued.insert(x * f)) heap.push(x * f);
        }
        return static_cast<int>(x);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(n) {
  const heap = [1], seen = new Set([1]), out = [];
  A.step('The heap starts with 1.', A.arr('heap (sorted view)', heap));
  for (let k = 0; k < n; k++) {
    const x = heap.shift(); out.push(x);
    const added = [2, 3, 5].map(f => x * f).filter(v => !seen.has(v));
    added.forEach(v => { seen.add(v); heap.push(v); }); heap.sort((a, b) => a - b);
    A.step(`Pop ${x} (ugly #${k + 1}). Push ${added.length ? added.join(', ') : 'nothing new'}.`, A.arr('ugly so far', out, { hl: { [k]: 'ok' } }), A.arr('heap (sorted view)', heap));
  }
  A.step(`The ${n}th pop is ${out[n - 1]}.`, A.text('Result', out[n - 1], 'ok'));
}
A.scenario('Tenth', 'n = 10', () => run(10));
""",
        ),
        dict(
            name='Three pointers',
            idea='Every ugly number is a smaller ugly number times 2, 3 or 5; merge those three sequences with three pointers.',
            approach=r"""
**Merge three streams.** The sequence times 2, times 3 and times 5 are each sorted. Keep a pointer into the sequence for each factor. The
next ugly number is the smallest of the three candidates; advance **every** pointer that produced it, so duplicates such as `6 = 2·3 =
3·2` appear once.

* Time: **O(n)** — one step per number.
* Space: **O(n)** — the sequence.
""",
            code=r"""
class UglyNumberII {
public:
    int nthUglyNumber(int n) {
        std::vector<int> ugly(n);
        ugly[0] = 1;
        int i2 = 0, i3 = 0, i5 = 0;
        for (int k = 1; k < n; ++k) {
            int a = ugly[i2] * 2, b = ugly[i3] * 3, c = ugly[i5] * 5;
            int next = std::min(a, std::min(b, c));
            ugly[k] = next;
            if (next == a) ++i2;
            if (next == b) ++i3;
            if (next == c) ++i5;
        }
        return ugly[n - 1];
    }
};
""",
            trace=r"""
function run(n) {
  const u = [1]; let i2 = 0, i3 = 0, i5 = 0;
  A.step('Start with 1. Each pointer marks the smallest number not yet multiplied by its factor.', A.arr('ugly', u, { ptr: { 0: '2,3,5' } }));
  for (let k = 1; k < n; k++) {
    const a = u[i2] * 2, b = u[i3] * 3, c = u[i5] * 5, next = Math.min(a, b, c);
    u.push(next);
    const moved = []; if (next === a) { i2++; moved.push('×2'); } if (next === b) { i3++; moved.push('×3'); } if (next === c) { i5++; moved.push('×5'); }
    const ptr = {}; [[i2, '×2'], [i3, '×3'], [i5, '×5']].forEach(([i, l]) => (ptr[i] = ptr[i] ? ptr[i] + ' ' + l : l));
    A.step(`Candidates ${a}, ${b}, ${c}. Take ${next}; advance ${moved.join(' and ')}.`, A.arr('ugly', u, { hl: { [k]: 'ok' }, ptr }), A.vars({ '×2': a, '×3': b, '×5': c }));
  }
  A.step(`The ${n}th ugly number is ${u[n - 1]}.`, A.text('Result', u[n - 1], 'ok'));
}
A.scenario('Tenth', 'n = 10', () => run(10));
""",
        ),
    ],
)
