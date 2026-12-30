"""278. First Bad Version"""

PROBLEM = dict(
    num=278,
    slug='first-bad-version',
    title='First Bad Version',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Versions `1..n` were released in order. Once a version is bad, every later version is bad too. Given an API `isBadVersion(v)`, find the
first bad version while calling the API as few times as possible.

In this project the API is passed to the constructor as an `IntPredicate`.

**Example**
```
n = 5, first bad = 4 → 4   (isBad(3) = false, isBad(5) = true, isBad(4) = true)
n = 1, first bad = 1 → 1
```

**Constraints**
* `1 <= bad <= n <= 2^31 - 1`
""",
    test=r"""
static int calls = 0;

static int solve(int n, int bad) {
    calls = 0;
    return FirstBadVersion([bad](int version) {
               ++calls;
               return version >= bad;
           })
        .firstBadVersion(n);
}

TEST(examples) {
    expectEqual(4, solve(5, 4));
    expectEqual(1, solve(1, 1));
    expectEqual(1, solve(10, 1));
    expectEqual(10, solve(10, 10));
}

TEST(hugeRangeUsesFewCalls) {
    expectEqual(1702766719, solve(2126753390, 1702766719));
    expectTrue(calls <= 32);
    expectEqual(INT_MAX, solve(INT_MAX, INT_MAX));
}
""",
    versions=[
        dict(
            name='Binary search for the boundary',
            idea='Bad versions form a suffix; binary search for where the suffix starts.',
            approach=r"""
**Lower bound.** Keep `lo..hi` containing the answer. Test the middle: if it is bad, the answer is at `mid` or to its left (`hi = mid`);
otherwise it is to the right (`lo = mid + 1`). Compute `mid = lo + (hi - lo) / 2` so `lo + hi` cannot overflow.

* Time: **O(log n)** — about 31 API calls at most.
* Space: **O(1)**.
""",
            code=r"""
class FirstBadVersion {
    std::function<bool(int)> isBadVersion;

public:
    explicit FirstBadVersion(std::function<bool(int)> isBadVersion) : isBadVersion(std::move(isBadVersion)) {}

    int firstBadVersion(int n) {
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (isBadVersion(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(n, bad) {
  const vs = Array.from({ length: n }, (_, i) => i + 1);
  let lo = 1, hi = n, calls = 0;
  A.step(`Versions 1..${n}. Some suffix is bad; find where it starts with as few checks as possible.`, A.arr('versions', vs, { noIdx: true }));
  const hl = {};
  while (lo < hi) {
    const mid = lo + Math.floor((hi - lo) / 2), b = mid >= bad; calls++;
    hl[mid - 1] = b ? 'bad' : 'ok';
    A.step(`Check version ${mid}: ${b ? 'bad, so the first bad one is here or earlier' : 'good, so the first bad one is later'}.`, A.arr('versions', vs, { noIdx: true, hl, range: [lo - 1, hi - 1], ptr: { [mid - 1]: 'mid' } }), A.vars({ lo, hi, calls }));
    if (b) hi = mid; else lo = mid + 1;
  }
  A.step(`lo = hi = ${lo}: version ${lo} is the first bad one, found with ${calls} check${calls === 1 ? '' : 's'}.`, A.arr('versions', vs, { noIdx: true, hl: { ...hl, [lo - 1]: 'bad' }, ptr: { [lo - 1]: 'first bad' } }), A.text('Result', lo, 'ok'));
}
A.scenario('Near the end', 'n = 5, bad = 4', () => run(5, 4));
A.scenario('Longer run', 'n = 16, bad = 11', () => run(16, 11));
""",
        ),
        dict(
            name='Jumps by powers of two',
            idea='Collect the largest number of good versions bit by bit.',
            approach=r"""
**Binary lifting.** Begin at 0, which counts as good. Try jumps of 2³⁰, 2²⁹, … 1 and keep a jump if the version there exists and is good. Afterwards, the position is the last good version, and the next one is the first bad one.

* Time: **O(log n)** — at most 31 questions, independent of `n`.
* Space: **O(1)**
""",
            code=r"""
class FirstBadVersion {
    std::function<bool(int)> isBadVersion;

public:
    explicit FirstBadVersion(std::function<bool(int)> isBadVersion) : isBadVersion(std::move(isBadVersion)) {}

    int firstBadVersion(int n) {
        int good = 0;
        for (int jump = 1 << 30; jump > 0; jump /= 2)
            if (jump <= n - good && !isBadVersion(good + jump)) good += jump;
        return good + 1;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n, b) {
  const V = [...Array(n + 1).keys()]; let g = 0, q = 0; A.step('Version 0 counts as good.', A.arr('versions', V, { noIdx: true, hl: { 0: 'ok' } })); let j = 1; while (j * 2 <= n) j *= 2; A.step(`Jumps above ${j} would leave the range.`, A.arr('versions', V, { noIdx: true, hl: { 0: 'ok' } }), A.vars({ jump: j })); for (; j > 0; j >>= 1) { const x = g + j; if (x > n) { A.step(`Jump ${j}: version ${x} does not exist.`, A.arr('versions', V, { noIdx: true, hl: { [g]: 'ok' } }), A.vars({ jump: j, questions: q })); continue; } q++; const o = x < b; A.step(`Jump ${j} to version ${x}: ${o ? 'good, stay there' : 'bad, go back'}.`, A.arr('versions', V, { noIdx: true, hl: { [g]: 'sel', [x]: o ? 'ok' : 'bad' } }), A.vars({ jump: j, questions: q })); if (o) g = x; } A.step(`The last good version is ${g}, so ${g + 1} is the first bad one.`, A.text('Result', g + 1, 'ok'));
}
A.scenario('Five versions', 'version 4 is bad', () => run(5, 4));
A.scenario('Sixteen versions', 'version 11 is bad', () => run(16, 11));
""",
        ),
    ],
)
