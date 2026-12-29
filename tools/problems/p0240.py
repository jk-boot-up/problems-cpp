"""240. Search a 2D Matrix II"""

PROBLEM = dict(
    num=240,
    slug='search-a-2d-matrix-ii',
    title='Search a 2D Matrix II',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Each row of the `m × n` matrix is sorted left to right and each column top to bottom. Return `true` if `target` is in the matrix.

**Example**
```
[[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]]
target 5 → true,  target 20 → false
```

**Constraints**
* `1 <= m, n <= 300`
""",
    test=r"""
static Search2DMatrixII solution;
static std::vector<std::vector<int>> m = {
    {1, 4, 7, 11, 15}, {2, 5, 8, 12, 19}, {3, 6, 9, 16, 22}, {10, 13, 14, 17, 24}, {18, 21, 23, 26, 30}};

static void searches(int target, bool expected) { expectEqual(expected, solution.searchMatrix(m, target)); }

TEST(searchesTable) {
    searches(5, true);
    searches(20, false);
    searches(30, true);
    searches(1, true);
    searches(0, false);
}
""",
    versions=[
        dict(
            name='Binary search in each row',
            idea='Every row is sorted, so search each one on its own.',
            approach=r"""
**Row by row.** A row can be skipped if its first number is too large; then all following rows are too large as well. The sorted columns are used only for this end condition.

* Time: **O(m · log n)** — one binary search per row.
* Space: **O(1)**
""",
            code=r"""
class Search2DMatrixII {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        for (const std::vector<int>& row : matrix) {
            if (row[0] > target) return false;
            if (std::binary_search(row.begin(), row.end(), target)) return true;
        }
        return false;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(M, t) {
  A.step(`Search ${t} in each row.`, A.grid('matrix', M)); for (let r = 0; r < M.length; r++) { if (M[r][0] > t) { A.step(`Row ${r} begins with ${M[r][0]}: this and all later rows are too large.`, A.grid('matrix', M, { hl: { [`${r},0`]: 'bad' } })); break; } let l = 0, h = M[r].length - 1; while (l <= h) { const m = (l + h) >> 1, v = M[r][m], H = {}; for (let c = l; c <= h; c++) H[`${r},${c}`] = 'sel'; H[`${r},${m}`] = v === t ? 'ok' : 'cur'; A.step(`Row ${r}, column ${m}: ${v} ${v === t ? 'is the target' : v < t ? 'is too small, go right' : 'is too large, go left'}.`, A.grid('matrix', M, { hl: H })); if (v === t) { A.step('Present.', A.text('Result', true, 'ok')); return; } if (v < t) l = m + 1; else h = m - 1; } } A.step('No row contains it.', A.text('Result', false, 'bad'));
}
const M = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]];
A.scenario('Present', 'target = 14', () => run(M, 14));
A.scenario('Absent', 'target = 0', () => run(M, 0));
""",
        ),
        dict(
            name='Staircase from the top-right',
            idea='Start at the top-right corner: moving left decreases, moving down increases, so each step discards a row or a column.',
            approach=r"""
**Staircase search.** At `(r, c)` starting from the top-right: if the value is larger than the target, the whole column below is larger
too, so `c--`; if smaller, the whole row to the left is smaller, so `r++`.

* Time: **O(m + n)** — each step removes a row or a column.
* Space: **O(1)** — two indices.
""",
            code=r"""
class Search2DMatrixII {
public:
    bool searchMatrix(const std::vector<std::vector<int>>& matrix, int target) {
        int r = 0, c = std::ssize(matrix[0]) - 1;
        while (r < std::ssize(matrix) && c >= 0) {
            int v = matrix[r][c];
            if (v == target) return true;
            if (v > target) --c;
            else ++r;
        }
        return false;
    }
};
""",
            trace=r"""
function run(m, t) {
  let r = 0, c = m[0].length - 1; const gone = {};
  A.step(`Start at the top-right corner. Look for ${t}.`, A.grid('matrix', m, { hl: { [`${r},${c}`]: 'cur' } }));
  while (r < m.length && c >= 0) {
    const v = m[r][c];
    if (v === t) { A.step(`Found ${t} at (${r},${c}).`, A.grid('matrix', m, { hl: { ...gone, [`${r},${c}`]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
    if (v > t) { for (let x = r; x < m.length; x++) gone[`${x},${c}`] = 'dim'; A.step(`${v} > ${t}: everything below in this column is even larger. Discard the column and move left.`, A.grid('matrix', m, { hl: { ...gone, [`${r},${c}`]: 'bad' } })); c--; }
    else { for (let y = 0; y <= c; y++) gone[`${r},${y}`] = 'dim'; A.step(`${v} < ${t}: everything to the left in this row is even smaller. Discard the row and move down.`, A.grid('matrix', m, { hl: { ...gone, [`${r},${c}`]: 'bad' } })); r++; }
  }
  A.step(`Fell off the matrix: ${t} is not present.`, A.text('Result', 'false', 'bad'));
}
const M = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]];
A.scenario('Present', 'target = 14', () => run(M, 14));
A.scenario('Absent', 'target = 20', () => run(M, 20));
""",
        ),
    ],
)
