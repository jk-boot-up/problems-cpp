"""1351. Count Negative Numbers in a Sorted Matrix"""

PROBLEM = dict(
    num=1351,
    slug='count-negative-numbers-in-a-sorted-matrix',
    title='Count Negative Numbers in a Sorted Matrix',
    diff='Easy',
    topic='Matrix',
    spec=r"""
A matrix is sorted in **non-increasing** order along every row and every column. Count its negative numbers.

**Example**
```
[[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]] → 8
[[3,2],[1,0]] → 0
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static CountNegatives solution;

TEST(examples) {
    expectEqual(8, solution.countNegatives({{4, 3, 2, -1}, {3, 2, 1, -1}, {1, 1, -1, -2}, {-1, -1, -2, -3}}));
    expectEqual(0, solution.countNegatives({{3, 2}, {1, 0}}));
    expectEqual(1, solution.countNegatives({{-1}}));
    expectEqual(3, solution.countNegatives({{5, 1, 0}, {-5, -5, -5}}));
}
""",
    versions=[
        dict(
            name='Binary search in each row',
            idea='Find the first negative number of every row.',
            approach=r"""
**Sorted rows.** Every row decreases, so all numbers behind the first negative one are negative, too. This does not use that the columns are sorted as well.

* Time: **O(m · log n)** — one search per row; the chart shows the next larger class.
* Space: **O(1)**
""",
            code=r"""
class CountNegatives {
public:
    int countNegatives(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (const std::vector<int>& row : grid) {
            int low = 0, high = std::ssize(row);
            while (low < high) {
                int mid = std::midpoint(low, high);
                if (row[mid] < 0) high = mid;
                else low = mid + 1;
            }
            count += std::ssize(row) - low;
        }
        return count;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(G) {
  const D = {}; let k = 0; A.step('Search the first negative number of each row.', A.grid('grid', G)); G.forEach((q, r) => { let l = 0, h = q.length; while (l < h) { const m = (l + h) >> 1, g = q[m] < 0; A.step(`Row ${r}, column ${m}: ${q[m]} is ${g ? 'negative, look on the left' : 'not negative, look on the right'}.`, A.grid('grid', G, { hl: { ...D, ...Object.fromEntries([...Array(h - l).keys()].map(i => [`${r},${l + i}`, 'sel'])), [`${r},${m}`]: 'cur' } }), A.vars({ count: k })); if (g) h = m; else l = m + 1; } for (let c = l; c < q.length; c++) D[`${r},${c}`] = 'ok'; k += q.length - l; A.step(`Row ${r} contains ${q.length - l} negative number${q.length - l === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...D } }), A.vars({ count: k })); }); A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Four rows', '4 × 4 grid', () => run([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]));
A.scenario('Two rows', '2 × 3 grid', () => run([[5, 1, 0], [-5, -5, -5]]));
""",
        ),
        dict(
            name='Staircase walk',
            idea='Rows and columns are non-increasing, so the boundary of the negatives is a staircase you can walk in m + n steps.',
            approach=r"""
**Staircase.** Start at the bottom-left. If the value is negative, everything to its right in that row is too: add `n - col` and move up.
Otherwise move right. Each step leaves a row or a column for good.

* Time: **O(m + n)** — each step leaves a row or a column.
* Space: **O(1)**.
""",
            code=r"""
class CountNegatives {
public:
    int countNegatives(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), r = m - 1, c = 0, count = 0;
        while (r >= 0 && c < n) {
            if (grid[r][c] < 0) {
                count += n - c;
                --r;
            } else ++c;
        }
        return count;
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, hl = {}; let r = m - 1, c = 0, count = 0;
  A.step('Start at the bottom-left corner.', A.grid('grid', g, { hl: { [`${r},${c}`]: 'cur' } }));
  while (r >= 0 && c < n) {
    if (g[r][c] < 0) { for (let k = c; k < n; k++) hl[`${r},${k}`] = 'bad'; count += n - c; A.step(`${g[r][c]} is negative, so the rest of row ${r} is too: +${n - c}. Move up.`, A.grid('grid', g, { hl: { ...hl, [`${r},${c}`]: 'cur' } }), A.vars({ count })); r--; }
    else { hl[`${r},${c}`] = 'dim'; A.step(`${g[r][c]} is not negative: move right.`, A.grid('grid', g, { hl: { ...hl, [`${r},${c}`]: 'cur' } }), A.vars({ count })); c++; }
  }
  A.step(`${count} negative numbers.`, A.grid('grid', g, { hl }), A.text('Result', count, 'ok'));
}
A.scenario('Example', '4 × 4', () => run([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]));
""",
        ),
    ],
)
