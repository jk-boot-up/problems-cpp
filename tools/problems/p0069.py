"""69. Sqrt(x)"""

PROBLEM = dict(
    num=69,
    slug='sqrtx',
    title='Sqrt(x)',
    diff='Easy',
    topic='Math',
    spec=r"""
Given a non-negative integer `x`, return the square root of `x` rounded **down** to an integer, without using built-in power or square
root functions.

**Example**
```
4 → 2,   8 → 2 (2.828…)
```

**Constraints**
* `0 <= x <= 2^31 - 1`
""",
    test=r"""
static SqrtX solution;

static void roots(int x, int expected) { expectEqual(expected, solution.mySqrt(x)); }

TEST(rootsTable) {
    roots(0, 0);
    roots(1, 1);
    roots(4, 2);
    roots(8, 2);
    roots(15, 3);
    roots(16, 4);
    roots(2147395599, 46339);
    roots(2147483647, 46340);
}
""",
    versions=[
        dict(
            name='Binary search',
            idea='Search for the largest m with m × m ≤ x.',
            approach=r"""
**Binary search on the answer.** Search `[0, x]`; if `mid * mid <= x` (as `long long`), the answer is at least `mid`.

* Time: **O(log x)** — the range halves each step.
* Space: **O(1)** — a few longs.
""",
            code=r"""
class SqrtX {
public:
    int mySqrt(int x) {
        long long lo = 0, hi = x;
        while (lo < hi) {
            long long mid = lo + (hi - lo + 1) / 2;
            if (mid * mid <= x) lo = mid;
            else hi = mid - 1;
        }
        return static_cast<int>(lo);
    }
};
""",
            tc='log',
            trace=r"""
function run(x) {
  let lo = 0, hi = x;
  while (lo < hi) { const mid = Math.floor((lo + hi + 1) / 2), ok = mid * mid <= x; A.step(`mid = ${mid}: ${mid}² = ${mid * mid} ${ok ? '≤' : '>'} ${x}, so ${ok ? 'the answer is at least ' + mid : 'the answer is below ' + mid}.`, A.vars({ lo, hi, mid })); if (ok) lo = mid; else hi = mid - 1; }
  A.step(`The answer is ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('x = 200', '√200 ≈ 14.14', () => run(200));
""",
        ),
        dict(
            name="Newton's method",
            idea="Newton's method: repeatedly average r with x / r; it converges quickly to the integer square root.",
            approach=r"""
**Integer Newton iteration.** Start with `r = x` and repeat `r = (r + x / r) / 2` while `r * r > x` (using `long long`). The sequence only
decreases and stops at the floor of √x.

* Time: **O(log x)** — Newton's method roughly doubles the number of correct digits per step.
* Space: **O(1)** — one `long long`.
""",
            code=r"""
class SqrtX {
public:
    int mySqrt(int x) {
        long long r = x;
        while (r * r > x) {
            r = (r + x / r) / 2;
        }
        return static_cast<int>(r);
    }
};
""",
            trace=r"""
function run(x) {
  let r = x, step = 0;
  A.step(`Start with r = ${x}. Each step averages r and x / r, which pulls r toward √${x}.`, A.vars({ x, r, 'r²': r * r }));
  while (r * r > x) { const nr = Math.floor((r + Math.floor(x / r)) / 2); step++; A.step(`Step ${step}: (${r} + ${x} ÷ ${r}) / 2 = ${nr}. Then r² = ${nr * nr}.`, A.vars({ x, r: nr, 'r²': nr * nr })); r = nr; }
  A.step(`r² = ${r * r} ≤ ${x} < (r + 1)² = ${(r + 1) * (r + 1)}, so the answer is ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('x = 200', '√200 ≈ 14.14', () => run(200));
A.scenario('x = 8', '√8 ≈ 2.83', () => run(8));
""",
        ),
    ],
)
