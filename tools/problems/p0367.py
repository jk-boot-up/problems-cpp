"""367. Valid Perfect Square"""

PROBLEM = dict(
    num=367,
    slug='valid-perfect-square',
    title='Valid Perfect Square',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Return `true` if `num` is a perfect square, without using a built-in square root.

**Example**
```
16 → true
14 → false
```

**Constraints**
* `1 <= num <= 2^31 - 1`
""",
    test=r"""
static ValidPerfectSquare solution;

static void check(int num, bool expected) { expectEqual(expected, solution.isPerfectSquare(num)); }

TEST(checkTable) {
    check(1, true);
    check(4, true);
    check(16, true);
    check(2147395600, true);
    check(2, false);
    check(14, false);
    check(2147483647, false);
    check(808201, true);
}
""",
    versions=[
        dict(
            name='Subtract odd numbers',
            idea='Squares are sums of consecutive odd numbers: 1, 1 + 3, 1 + 3 + 5, …',
            approach=r"""
**Growing steps.** The difference between `r²` and `(r+1)²` is `2r + 1`. Subtract 1, 3, 5, … until nothing or less than nothing is left. No multiplication is needed, so nothing overflows.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**
""",
            code=r"""
class ValidPerfectSquare {
public:
    bool isPerfectSquare(int num) {
        for (int odd = 1; num > 0; odd += 2) num -= odd;
        return num == 0;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const S = []; A.step(`Subtract odd numbers from ${n}.`, A.vars({ rest: n })); let r = n; for (let o = 1; r > 0; o += 2) { r -= o; S.push(o); A.step(`Subtract ${o}: ${r} ${r < 0 ? 'is negative' : 'is left'}.`, A.arr('subtracted', S, { noIdx: true, hl: { [S.length - 1]: r < 0 ? 'bad' : 'cur' } }), A.vars({ rest: r, squares: S.length })); } A.step(r === 0 ? `Exactly 0: ${n} = ${S.length}².` : `0 was skipped: ${n} is no square.`, A.text('Result', r === 0, r === 0 ? 'ok' : 'bad'));
}
A.scenario('Square', 'num = 49', () => run(49));
A.scenario('No square', 'num = 14', () => run(14));
""",
        ),
        dict(
            name='Binary search on the root',
            idea='Binary search for an integer whose square is exactly num.',
            approach=r"""
**Search the root.** The root, if any, is between 1 and 46340 (`46341² > 2^31`). Binary search on that range, squaring `mid` as a
`long long` and comparing with `num`.

* Time: **O(log n)** — every step halves the range.
* Space: **O(1)**.
""",
            code=r"""
class ValidPerfectSquare {
public:
    bool isPerfectSquare(int num) {
        long long lo = 1, hi = std::min(num, 46340);
        while (lo <= hi) {
            long long mid = std::midpoint(lo, hi), sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
""",
            trace=r"""
function run(num) {
  let lo = 1, hi = Math.min(num, 46340);
  A.step(`Look for an integer whose square is ${num}, between ${lo} and ${hi}.`, A.vars({ num, lo, hi }));
  while (lo <= hi) {
    const mid = Math.floor((lo + hi) / 2), sq = mid * mid;
    if (sq === num) { A.step(`${mid}² = ${sq}: found it.`, A.vars({ lo, hi, mid, 'mid²': sq }), A.text('Result', 'true', 'ok')); return; }
    A.step(`${mid}² = ${sq} is ${sq < num ? 'too small: search above' : 'too big: search below'} ${mid}.`, A.vars({ lo, hi, mid, 'mid²': sq }));
    if (sq < num) lo = mid + 1; else hi = mid - 1;
  }
  A.step(`The range is empty: no integer squares to ${num}.`, A.text('Result', 'false', 'bad'));
}
A.scenario('Square', 'num = 144', () => run(144));
A.scenario('Not a square', 'num = 14', () => run(14));
""",
        ),
    ],
)
