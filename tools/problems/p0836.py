"""836. Rectangle Overlap"""

PROBLEM = dict(
    num=836,
    slug='rectangle-overlap',
    title='Rectangle Overlap',
    diff='Easy',
    topic='Math',
    spec=r"""
A rectangle is `[x1, y1, x2, y2]` with the lower left and the upper right corner. Return whether the two rectangles share a positive area.

**Example**
```
[0,0,2,2], [1,1,3,3] → true
[0,0,1,1], [1,0,2,1] → false   (only an edge)
[0,0,1,1], [2,2,3,3] → false
```

**Constraints**
* coordinates from `-10^9` to `10^9`
""",
    test=r"""
static RectangleOverlap solution;

TEST(examples) {
    expectTrue(solution.isRectangleOverlap({0, 0, 2, 2}, {1, 1, 3, 3}));
    expectFalse(solution.isRectangleOverlap({0, 0, 1, 1}, {1, 0, 2, 1}));
    expectFalse(solution.isRectangleOverlap({0, 0, 1, 1}, {2, 2, 3, 3}));
    expectTrue(solution.isRectangleOverlap({-1000000000, -1000000000, 1000000000, 1000000000}, {0, 0, 1, 1}));
    expectFalse(solution.isRectangleOverlap({0, 0, 5, 1}, {1, 2, 3, 4}));
}
""",
    versions=[
        dict(
            name='Compute the common rectangle',
            idea='The intersection goes from the larger start to the smaller end.',
            approach=r"""
**Width and height.** The common part has the width `min(x2) - max(x1)` and the height `min(y2) - max(y1)`. Both must be positive. This version also delivers the overlapping area if it is needed.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**
""",
            code=r"""
class RectangleOverlap {
public:
    bool isRectangleOverlap(const std::vector<int>& rec1, const std::vector<int>& rec2) {
        int left = std::max(rec1[0], rec2[0]), right = std::min(rec1[2], rec2[2]);
        int bottom = std::max(rec1[1], rec2[1]), top = std::min(rec1[3], rec2[3]);
        return left < right && bottom < top;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(a, b) {
  const N = 6, I = (R, c, y) => c >= R[0] && c < R[2] && y >= R[1] && y < R[3], V = X => A.grid('unit squares (a, b, both)', [...Array(N)].map((_, r) => [...Array(N)].map((_, c) => (I(a, c, N - 1 - r) ? 'a' : '') + (I(b, c, N - 1 - r) ? 'b' : ''))), { hl: X ? Object.fromEntries([...Array(N * N).keys()].map(i => [`${Math.floor(i / N)},${i % N}`, I(X, i % N, N - 1 - Math.floor(i / N)) ? 'ok' : ''])) : {} }); const l = Math.max(a[0], b[0]), r = Math.min(a[2], b[2]), d = Math.max(a[1], b[1]), t = Math.min(a[3], b[3]); A.step('Compute the common part.', V()); A.step(`Left border max(${a[0]}, ${b[0]}) = ${l}, right border min(${a[2]}, ${b[2]}) = ${r}.`, V([l, 0, r, N])); A.step(`Lower border max(${a[1]}, ${b[1]}) = ${d}, upper border min(${a[3]}, ${b[3]}) = ${t}.`, V([0, d, N, t])); A.step(`Width ${r - l}, height ${t - d}.`, V([l, d, r, t])); const o = l < r && d < t; A.step(o ? `Common area ${(r - l) * (t - d)}.` : 'There is no common area.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Common corner area', '3 × 3 and 3 × 3', () => run([0, 0, 3, 3], [2, 1, 5, 4]));
A.scenario('Common edge only', 'side by side', () => run([0, 1, 2, 4], [2, 1, 5, 3]));
""",
        ),
        dict(
            name='Overlap in both directions',
            idea='Rectangles overlap exactly if their projections on both axes overlap.',
            approach=r"""
**Two intervals.** On the x axis, `[a1, a2]` and `[b1, b2]` overlap if each begins before the other ends: `a1 < b2` and `b1 < a2`. The same must hold for y. The comparison is strict, since touching is not enough.

* Time: **O(1)** — four comparisons.
* Space: **O(1)**
""",
            code=r"""
class RectangleOverlap {
public:
    bool isRectangleOverlap(const std::vector<int>& rec1, const std::vector<int>& rec2) {
        return rec1[0] < rec2[2] && rec2[0] < rec1[2] && rec1[1] < rec2[3] && rec2[1] < rec1[3];
    }
};
""",
            trace=r"""
function run(a, b) {
  const N = 6, V = h => A.grid('unit squares (a, b, both)', [...Array(N)].map((_, r) => [...Array(N)].map((_, c) => { const y = N - 1 - r, p = c >= a[0] && c < a[2] && y >= a[1] && y < a[3], q = c >= b[0] && c < b[2] && y >= b[1] && y < b[3]; return p && q ? 'ab' : p ? 'a' : q ? 'b' : ''; })), { hl: Object.fromEntries([...Array(N * N).keys()].map(i => { const r = Math.floor(i / N), c = i % N, y = N - 1 - r, p = c >= a[0] && c < a[2] && y >= a[1] && y < a[3], q = c >= b[0] && c < b[2] && y >= b[1] && y < b[3]; return [`${r},${c}`, p && q ? 'ok' : p ? 'sel' : q ? 'alt' : '']; })) }); A.step('Compare the two rectangles.', V(), A.vars({ a: `[${a}]`, b: `[${b}]` })); const T = [['x: a begins before b ends', a[0], b[2]], ['x: b begins before a ends', b[0], a[2]], ['y: a begins before b ends', a[1], b[3]], ['y: b begins before a ends', b[1], a[3]]]; let o = true; for (const [t, p, q] of T) { const k = p < q; A.step(`${t}: ${p} < ${q} is ${k}.`, V(), A.text('Check', k ? 'yes' : 'no', k ? 'ok' : 'bad')); o &&= k; } A.step(o ? 'All four hold: they overlap.' : 'Not all four hold: no common area.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Common corner area', '3 × 3 and 3 × 3', () => run([0, 0, 3, 3], [2, 1, 5, 4]));
A.scenario('Common edge only', 'side by side', () => run([0, 1, 2, 4], [2, 1, 5, 3]));
""",
        ),
    ],
)
