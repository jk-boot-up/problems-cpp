"""223. Rectangle Area"""

PROBLEM = dict(
    num=223,
    slug='rectangle-area',
    title='Rectangle Area',
    diff='Medium',
    topic='Math',
    spec=r"""
Two axis-aligned rectangles are given by their bottom-left `(ax1, ay1)`, `(bx1, by1)` and top-right `(ax2, ay2)`, `(bx2, by2)` corners.
Return the total area they cover.

**Example**
```
ax1=-3, ay1=0, ax2=3, ay2=4, bx1=0, by1=-1, bx2=9, by2=2 → 45
ax1=-2, ay1=-2, ax2=2, ay2=2, bx1=-2, by1=-2, bx2=2, by2=2 → 16
```

**Constraints**
* `-10^4 <= all coordinates <= 10^4`
""",
    test=r"""
static RectangleArea solution;

TEST(examples) {
    expectEqual(45, solution.computeArea(-3, 0, 3, 4, 0, -1, 9, 2));
    expectEqual(16, solution.computeArea(-2, -2, 2, 2, -2, -2, 2, 2));
    expectEqual(2, solution.computeArea(0, 0, 1, 1, 2, 2, 3, 3));
    expectEqual(2, solution.computeArea(0, 0, 1, 1, 1, 0, 2, 1));
}
""",
    versions=[
        dict(
            name='Cut the plane into stripes',
            idea='Sort all borders and add the area of each covered field.',
            approach=r"""
**Compressed coordinates.** The two rectangles have at most four different borders in each direction, which gives nine fields. Each field lies completely inside or outside of a rectangle, so testing its lower left corner is enough. With `n` rectangles, the same idea costs O(n³).

* Time: **O(1)** — nine fields.
* Space: **O(1)** — eight borders.
""",
            code=r"""
class RectangleArea {
public:
    int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        std::vector<int> xs = {ax1, ax2, bx1, bx2};
        std::vector<int> ys = {ay1, ay2, by1, by2};
        std::sort(xs.begin(), xs.end());
        std::sort(ys.begin(), ys.end());
        int area = 0;
        for (int i = 0; i < 3; ++i) {
            for (int j = 0; j < 3; ++j) {
                bool inA = ax1 <= xs[i] && xs[i] < ax2 && ay1 <= ys[j] && ys[j] < ay2;
                bool inB = bx1 <= xs[i] && xs[i] < bx2 && by1 <= ys[j] && ys[j] < by2;
                if (inA || inB) area += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j]);
            }
        }
        return area;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(a, b) {
  const X = [a[0], a[2], b[0], b[2]].sort((x, y) => x - y), Y = [a[1], a[3], b[1], b[3]].sort((x, y) => x - y), G = [0, 1, 2].map(() => ['', '', '']), H = {}; let s = 0; A.step('Sort all borders.', A.arr('x borders', X), A.arr('y borders', Y)); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const I = r => r[0] <= X[i] && X[i] < r[2] && r[1] <= Y[j] && Y[j] < r[3], p = I(a), q = I(b), f = (X[i + 1] - X[i]) * (Y[j + 1] - Y[j]), k = `${2 - j},${i}`; if (p || q) s += f; G[2 - j][i] = f; H[k] = p && q ? 'alt' : p ? 'ok' : q ? 'sel' : 'bad'; A.step(`x ${X[i]} to ${X[i + 1]}, y ${Y[j]} to ${Y[j + 1]}: area ${f}, ${!f ? 'no field' : p && q ? 'in both' : p ? 'only in A' : q ? 'only in B' : 'outside'}.`, A.grid('fields', G, { hl: H }), A.vars({ area: s })); } A.step(`Total area ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Partial overlap', 'A(-3,0,3,4), B(0,-1,9,2)', () => run([-3, 0, 3, 4], [0, -1, 9, 2]));
A.scenario('Separate', 'A(0,0,1,1), B(2,2,3,3)', () => run([0, 0, 1, 1], [2, 2, 3, 3]));
""",
        ),
        dict(
            name='Inclusion–exclusion',
            idea='Add both areas and subtract the overlap, whose sides are clamped at zero.',
            approach=r"""
**Inclusion–exclusion.** The overlap is a rectangle from `max` of the left/bottom edges to `min` of the right/top edges. Its width and
height are clamped at 0 when the rectangles do not meet. Answer: `areaA + areaB - overlap`.

* Time: **O(1)** — a fixed number of comparisons and multiplications.
* Space: **O(1)**.
""",
            code=r"""
class RectangleArea {
public:
    int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int a = (ax2 - ax1) * (ay2 - ay1);
        int b = (bx2 - bx1) * (by2 - by1);
        int w = std::max(0, std::min(ax2, bx2) - std::max(ax1, bx1));
        int h = std::max(0, std::min(ay2, by2) - std::max(ay1, by1));
        return a + b - w * h;
    }
};
""",
            trace=r"""
function run(ax1, ay1, ax2, ay2, bx1, by1, bx2, by2) {
  const a = (ax2 - ax1) * (ay2 - ay1), b = (bx2 - bx1) * (by2 - by1);
  A.step(`Rectangle A spans x ${ax1}..${ax2}, y ${ay1}..${ay2}. Rectangle B spans x ${bx1}..${bx2}, y ${by1}..${by2}.`, A.vars({ A: `(${ax1},${ay1})–(${ax2},${ay2})`, B: `(${bx1},${by1})–(${bx2},${by2})` }));
  A.step(`Area A = ${ax2 - ax1} × ${ay2 - ay1} = ${a}. Area B = ${bx2 - bx1} × ${by2 - by1} = ${b}.`, A.vars({ areaA: a, areaB: b }));
  const w = Math.max(0, Math.min(ax2, bx2) - Math.max(ax1, bx1)), h = Math.max(0, Math.min(ay2, by2) - Math.max(ay1, by1));
  A.step(`Overlap width = min(${ax2}, ${bx2}) − max(${ax1}, ${bx1}) → ${w}; height = min(${ay2}, ${by2}) − max(${ay1}, ${by1}) → ${h}. Overlap area ${w * h}.`, A.vars({ overlapW: w, overlapH: h, overlap: w * h }));
  A.step(`Counted twice, so subtract it once: ${a} + ${b} − ${w * h} = ${a + b - w * h}.`, A.text('Result', a + b - w * h, 'ok'));
}
A.scenario('Partial overlap', 'A(-3,0,3,4), B(0,-1,9,2)', () => run(-3, 0, 3, 4, 0, -1, 9, 2));
A.scenario('Disjoint', 'A(0,0,1,1), B(2,2,3,3)', () => run(0, 0, 1, 1, 2, 2, 3, 3));
""",
        ),
    ],
)
