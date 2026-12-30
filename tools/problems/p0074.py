"""74. Search a 2D Matrix"""

PROBLEM = dict(
    num=74,
    slug='search-a-2d-matrix',
    title='Search a 2D Matrix',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
In an `m × n` matrix, each row is sorted ascending and the first value of each row is greater than the last value of the previous row.
Return `true` if `target` is in the matrix. Run in O(log(m·n)).

**Example**
```
matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]:  target 3 → true,  target 13 → false
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static Search2DMatrix solution;
static std::vector<std::vector<int>> matrix = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};

static void searches(int target, bool expected) { expectEqual(expected, solution.searchMatrix(matrix, target)); }

TEST(searchesTable) {
    searches(3, true);
    searches(13, false);
    searches(1, true);
    searches(60, true);
    searches(0, false);
    searches(61, false);
}
""",
    versions=[
        dict(
            name='Staircase from the corner',
            idea='Begin at the upper right corner and go left or down.',
            approach=r"""
**One row or column per step.** In the upper right corner, everything to the left is smaller and everything below is larger. If the value is too large, the column is excluded; if it is too small, the row is. This also works if only rows and columns are sorted, but it does not use the full order of this matrix.

* Time: **O(m + n)** — each step excludes a row or a column.
* Space: **O(1)**
""",
            code=r"""
class Search2DMatrix {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int r = 0, c = std::ssize(matrix[0]) - 1;
        while (r < std::ssize(matrix) && c >= 0) {
            if (matrix[r][c] == target) return true;
            if (matrix[r][c] > target) --c;
            else ++r;
        }
        return false;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(M, t) {
  let r = 0, c = M[0].length - 1; const X = {}; A.step(`Search ${t} from the upper right corner.`, A.grid('matrix', M)); while (r < M.length && c >= 0) { const v = M[r][c], k = `${r},${c}`; if (v === t) { A.step(`${v} found.`, A.grid('matrix', M, { hl: { ...X, [k]: 'ok' } })); A.step('Present.', A.text('Result', true, 'ok')); return; } A.step(v > t ? `${v} is too large: go left.` : `${v} is too small: go down.`, A.grid('matrix', M, { hl: { ...X, [k]: 'cur' } })); if (v > t) { M.forEach((_, i) => (X[`${i},${c}`] = 'bad')); c--; } else { M[0].forEach((_, j) => (X[`${r},${j}`] = 'bad')); r++; } } A.step('The matrix is left: absent.', A.grid('matrix', M, { hl: X }), A.text('Result', false, 'bad'));
}
const M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]];
A.scenario('Present', 'target = 11', () => run(M, 11));
A.scenario('Absent', 'target = 13', () => run(M, 13));
""",
        ),
        dict(
            name='Binary search on the flattened index',
            idea='Rows are sorted and each row starts after the previous one ends, so the matrix is one sorted list in disguise.',
            approach=r"""
**One virtual array.** Index `k` in `[0, m·n)` maps to `matrix[k / n][k % n]`. Run an ordinary binary search on `k`.

* Time: **O(log(m·n))** — standard binary search over m·n cells.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class Search2DMatrix {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), lo = 0, hi = m * n - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            int v = matrix[mid / n][mid % n];
            if (v == target) return true;
            if (v < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }
};
""",
            trace=r"""
function run(m, t) {
  const R = m.length, C = m[0].length; let lo = 0, hi = R * C - 1;
  const cell = k => `${Math.floor(k / C)},${k % C}`;
  const hl = (mid) => { const o = []; for (let k = 0; k < R * C; k++) o.push([cell(k), k === mid ? 'cur' : k < lo || k > hi ? 'dim' : 'sel']); return o; };
  A.step(`Read the rows one after another and the matrix is a single sorted list of ${R * C} values. Index k is cell (k ÷ ${C}, k mod ${C}).`, A.grid('matrix', m, { hl: hl(-1) }), A.vars({ target: t, lo, hi }));
  while (lo <= hi) {
    const mid = (lo + hi) >> 1, v = m[Math.floor(mid / C)][mid % C];
    if (v === t) { A.step(`k = ${mid} is cell (${cell(mid)}), holding ${v}. Found it.`, A.grid('matrix', m, { hl: [[cell(mid), 'ok']] }), A.text('Result', 'true', 'ok')); return; }
    A.step(`k = ${mid} is cell (${cell(mid)}), holding ${v}: ${v < t ? 'too small, so search right' : 'too big, so search left'}.`, A.grid('matrix', m, { hl: hl(mid) }), A.vars({ target: t, lo, hi, mid }));
    if (v < t) lo = mid + 1; else hi = mid - 1;
  }
  A.step(`The range is empty: ${t} is not in the matrix.`, A.grid('matrix', m, { hl: hl(-1) }), A.text('Result', 'false', 'bad'));
}
A.scenario('Present', 'target = 11', () => run([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 11));
A.scenario('Absent', 'target = 13', () => run([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13));
""",
        ),
    ],
)
