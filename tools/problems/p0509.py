"""509. Fibonacci Number"""

PROBLEM = dict(
    num=509,
    slug='fibonacci-number',
    title='Fibonacci Number',
    diff='Easy',
    topic='1D DP',
    spec=r"""
`F(0) = 0`, `F(1) = 1`, `F(n) = F(n-1) + F(n-2)`. Return `F(n)`.

**Example**
```
n = 2 → 1,   n = 3 → 2,   n = 4 → 3
```

**Constraints**
* `0 <= n <= 30`
""",
    test=r"""
static FibonacciNumber solution;

static void values(int n, int expected) { expectEqual(expected, solution.fib(n)); }

TEST(valuesTable) {
    values(0, 0);
    values(1, 1);
    values(2, 1);
    values(3, 2);
    values(4, 3);
    values(30, 832040);
}
""",
    versions=[
        dict(
            name='Naive recursion',
            idea='F(n) = F(n−1) + F(n−2) computed directly, re-solving the same subproblems many times.',
            approach=r"""
**Plain recursion.** Mirrors the definition but recomputes overlapping subproblems.

* Time: **O(2ⁿ)** — the call tree roughly doubles at each level.
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class FibonacciNumber {
public:
    int fib(int n) { return n < 2 ? n : fib(n - 1) + fib(n - 2); }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let calls = 0; const counts = new Array(n + 1).fill(0);
  const f = k => { calls++; counts[k]++; return k < 2 ? k : f(k - 1) + f(k - 2); };
  const r = f(n);
  A.step(`Computing F(${n}) this way made ${calls} calls. The count of calls for each k shows the repeated work.`, A.arr('times F(k) was computed', counts, { hl: Object.fromEntries(counts.map((c, i) => [i, c > 1 ? 'bad' : 'ok'])) }), A.vars({ calls }));
  A.step(`F(${n}) = ${r}, but the call count grows exponentially with n.`, A.text('Result', r, 'ok'));
}
A.scenario('n = 8', 'F(8)', () => run(8));
""",
        ),
        dict(
            name='Two rolling values',
            idea='Each Fibonacci number is the sum of the previous two; keep two rolling values.',
            approach=r"""
**Bottom-up.** Shift `(a, b)` forward `n` times.

* Time: **O(n)** — one loop.
* Space: **O(1)** — two ints.
""",
            code=r"""
class FibonacciNumber {
public:
    int fib(int n) {
        int a = 0, b = 1;
        for (int i = 0; i < n; ++i) {
            int c = a + b;
            a = b;
            b = c;
        }
        return a;
    }
};
""",
            trace=r"""
function run(n) {
  const f = [0, 1];
  for (let i = 2; i <= n; i++) { f.push(f[i - 1] + f[i - 2]); A.step(`F(${i}) = ${f[i - 1]} + ${f[i - 2]} = ${f[i]}.`, A.arr('F', f, { hl: { [i]: 'ok', [i - 1]: 'sel', [i - 2]: 'sel' } })); }
  A.step(`F(${n}) = ${f[n]}.`, A.text('Result', f[n], 'ok'));
}
A.scenario('n = 8', 'F(8)', () => run(8));
""",
        ),
    ],
)
