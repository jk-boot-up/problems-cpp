"""1901. Find a Peak Element II"""

PROBLEM = dict(
    num=1901,
    slug='find-a-peak-element-ii',
    title='Find a Peak Element II',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
No two neighbouring cells are equal; outside the grid the value is -1. Return the position `[i, j]` of any element that is larger than its neighbours in all four directions.

**Example**
```
[[1,4],[3,2]]                      → [0,1] (or [1,0])
[[10,20,15],[21,30,14],[7,16,32]]  → [1,1] (or [2,2])
```

**Constraints**
* `1 <= m, n <= 500`
""",
    test=r"""
static PeakInGrid solution;

static void check(const std::vector<std::vector<int>>& m) {
    std::vector<int> p = solution.findPeakGrid(m);
    int r = p[0], c = p[1], x = m[r][c];
    expectTrue(r == 0 || m[r - 1][c] < x);
    expectTrue(c == 0 || m[r][c - 1] < x);
    expectTrue(r == std::ssize(m) - 1 || m[r + 1][c] < x);
    expectTrue(c == std::ssize(m[0]) - 1 || m[r][c + 1] < x);
}

TEST(examples) {
    check({{1, 4}, {3, 2}});
    check({{10, 20, 15}, {21, 30, 14}, {7, 16, 32}});
    check({{5}});
    check({{1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}});
    check({{9, 1, 2, 3}, {8, 7, 6, 4}, {1, 2, 5, 3}});
}
""",
    versions=[
        dict(
            name='Climb to a larger neighbour',
            idea='Start anywhere and always move to a larger neighbour.',
            approach=r"""
**Hill climbing.** The values rise with each step, so no cell is visited twice and the walk ends at a peak. In a winding grid it can pass almost half of all cells.

* Time: **O(m · n)** — in the worst case.
* Space: **O(1)**
""",
            code=r"""
class PeakInGrid {
public:
    std::vector<int> findPeakGrid(const std::vector<std::vector<int>>& mat) {
        int r = 0, c = 0, m = std::ssize(mat), n = std::ssize(mat[0]);
        while (true) {
            int x = mat[r][c];
            if (r > 0 && mat[r - 1][c] > x) --r;
            else if (r + 1 < m && mat[r + 1][c] > x) ++r;
            else if (c > 0 && mat[r][c - 1] > x) --c;
            else if (c + 1 < n && mat[r][c + 1] > x) ++c;
            else return {r, c};
        }
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M) {
  let r = 0, c = 0; const T = {}; A.step('Start at the top left.', A.grid('mat', M, { hl: { '0,0': 'cur' } })); for (;;) { T[`${r},${c}`] = 'sel'; const n = [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]].find(([a, b]) => M[a]?.[b] > M[r][c]); if (!n) break; A.step(`${M[n[0]][n[1]]} is larger than ${M[r][c]}: move there.`, A.grid('mat', M, { hl: { ...T, [n.join(',')]: 'cur' } })); [r, c] = n; } A.step(`No neighbour is larger than ${M[r][c]}.`, A.grid('mat', M, { hl: { ...T, [`${r},${c}`]: 'ok' } })); A.step(`Position (${r}, ${c}).`, A.arr('Result', [r, c]));
}
A.scenario('Climb', '3 × 5', () => run([[3, 5, 6, 9, 2], [4, 1, 8, 11, 7], [2, 7, 5, 10, 12]]));
""",
        ),
        dict(
            name='Binary search over the columns',
            idea='The largest element of the middle column shows on which side a peak must exist.',
            approach=r"""
**Follow the larger neighbour.** Take the maximum of the middle column. It already beats its neighbours above and below. If the right neighbour is larger, there is a peak on the right: the largest element of the right half is at least that neighbour and larger than everything in the middle column. The same holds on the left. Otherwise it is a peak itself.

* Time: **O(m log n)** — a column scan per halving.
* Space: **O(1)**
""",
            code=r"""
class PeakInGrid {
public:
    std::vector<int> findPeakGrid(const std::vector<std::vector<int>>& mat) {
        int lo = 0, hi = std::ssize(mat[0]) - 1;
        while (true) {
            int c = std::midpoint(lo, hi), r = 0;
            for (int i = 1; i < std::ssize(mat); ++i)
                if (mat[i][c] > mat[r][c]) r = i;
            if (c > lo && mat[r][c - 1] > mat[r][c]) hi = c - 1;
            else if (c < hi && mat[r][c + 1] > mat[r][c]) lo = c + 1;
            else return {r, c};
        }
    }
};
""",
            trace=r"""
function run(M) {
  let l = 0, h = M[0].length - 1; A.step('Look at the middle column.', A.grid('mat', M)); for (;;) { const c = (l + h) >> 1; let r = 0; M.forEach((q, i) => { if (q[c] > M[r][c]) r = i; }); const H = {}; M.forEach((q, i) => q.forEach((_, j) => { if (j < l || j > h) H[`${i},${j}`] = 'bad'; if (j === c) H[`${i},${j}`] = 'sel'; })); H[`${r},${c}`] = 'cur'; A.step(`Column ${c}: the largest value is ${M[r][c]}.`, A.grid('mat', M, { hl: H }), A.vars({ 'first column': l, 'last column': h })); if (c > l && M[r][c - 1] > M[r][c]) { A.step(`The left neighbour ${M[r][c - 1]} is larger: go left.`, A.grid('mat', M, { hl: { ...H, [`${r},${c - 1}`]: 'alt' } })); h = c - 1; } else if (c < h && M[r][c + 1] > M[r][c]) { A.step(`The right neighbour ${M[r][c + 1]} is larger: go right.`, A.grid('mat', M, { hl: { ...H, [`${r},${c + 1}`]: 'alt' } })); l = c + 1; } else { A.step(`No neighbour is larger than ${M[r][c]}: a peak.`, A.grid('mat', M, { hl: { [`${r},${c}`]: 'ok' } })); A.step(`Position (${r}, ${c}).`, A.arr('Result', [r, c])); return; } }
}
A.scenario('Peak in the middle', '3 × 3', () => run([[10, 20, 15], [21, 30, 14], [7, 16, 32]]));
A.scenario('Go to the right', '3 × 5', () => run([[3, 5, 6, 9, 2], [4, 1, 8, 11, 7], [2, 7, 5, 10, 12]]));
""",
        ),
    ],
)
