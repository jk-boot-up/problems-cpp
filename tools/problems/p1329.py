"""1329. Sort the Matrix Diagonally"""

PROBLEM = dict(
    num=1329,
    slug='sort-the-matrix-diagonally',
    title='Sort the Matrix Diagonally',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Sort each diagonal of the matrix, from the upper left to the lower right, in ascending order. Return the matrix.

**Example**
```
[[3,3,1,1],[2,2,1,2],[1,1,1,2]] → [[1,1,1,1],[1,2,2,2],[1,2,3,3]]
```

**Constraints**
* up to `100 × 100` values from `1` to `100`
""",
    test=r"""
static DiagonalSort solution;

TEST(examples) {
    expectEqual({{1, 1, 1, 1}, {1, 2, 2, 2}, {1, 2, 3, 3}},
                solution.diagonalSort({{3, 3, 1, 1}, {2, 2, 1, 2}, {1, 1, 1, 2}}));
    expectEqual({{5, 17, 4, 1, 52, 7},
                 {11, 11, 25, 45, 8, 69},
                 {14, 23, 25, 44, 58, 15},
                 {22, 27, 31, 36, 50, 66},
                 {84, 28, 75, 33, 55, 68}},
                solution.diagonalSort({{11, 25, 66, 1, 69, 7},
                                       {23, 55, 17, 45, 15, 52},
                                       {75, 31, 36, 44, 58, 8},
                                       {22, 27, 33, 25, 68, 4},
                                       {84, 28, 14, 11, 5, 50}}));
    expectEqual({{7}}, solution.diagonalSort({{7}}));
}
""",
    versions=[
        dict(
            name='Collect all diagonals',
            idea='Put the values into one heap per diagonal and take them out in order.',
            approach=r"""
**Heaps by difference.** `row - column` is the same for all cells of a diagonal and serves as the number of its heap. The second pass takes the smallest value from the heap for each cell. This does not depend on the range of the values.

* Time: **O(m · n · log min(m, n))** — one insertion and one removal per cell.
* Space: **O(m · n)** — the heaps.
""",
            code=r"""
class DiagonalSort {
    using MinHeap = std::priority_queue<int, std::vector<int>, std::greater<>>;

public:
    std::vector<std::vector<int>> diagonalSort(std::vector<std::vector<int>> mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<MinHeap> heaps(m + n);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) heaps[r - c + n].push(mat[r][c]);
        }
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                mat[r][c] = heaps[r - c + n].top();
                heaps[r - c + n].pop();
            }
        }
        return mat;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M) {
  M = M.map(r => r.slice()); const n = M[0].length, H = {}; const V = () => A.map('heaps by row − column', Object.fromEntries(Object.entries(H).sort((a, b) => a[0] - b[0]).map(([k, v]) => [k, v.join(' ') || '–']))); M.forEach((r, i) => r.forEach((x, j) => (H[i - j] ??= []).push(x))); Object.values(H).forEach(h => h.sort((a, b) => a - b)); A.step('One heap per diagonal.', A.grid('mat', M), A.grid('row − column', M.map((r, i) => r.map((_, j) => i - j)))); A.step('All values are in the heaps.', V()); const D = {}; M.forEach((r, i) => r.forEach((_, j) => { const x = H[i - j].shift(); M[i][j] = x; A.step(`Heap ${i - j} gives ${x}.`, A.grid('mat', M, { hl: { ...D, [`${i},${j}`]: 'cur' } }), V()); D[`${i},${j}`] = 'ok'; })); A.step('All diagonals are sorted.', A.grid('Result', M));
}
A.scenario('Wide matrix', '3 × 4', () => run([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]));
""",
        ),
        dict(
            name='Counting sort per diagonal',
            idea='All values are between 1 and 100, so each diagonal can be sorted by counting.',
            approach=r"""
**One diagonal after the other.** Diagonals begin in the first row or the first column. Go down the diagonal and count the values, then go down again and write them in ascending order.

* Time: **O(m · n)** — two passes per diagonal, plus 100 counters each.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class DiagonalSort {
public:
    std::vector<std::vector<int>> diagonalSort(std::vector<std::vector<int>> mat) {
        for (int c = 0; c < std::ssize(mat[0]); ++c) sort(mat, 0, c);
        for (int r = 1; r < std::ssize(mat); ++r) sort(mat, r, 0);
        return mat;
    }

private:
    void sort(std::vector<std::vector<int>>& mat, int row, int col) {
        std::vector<int> count(101);
        int length = std::min(static_cast<int>(mat.size()) - row, static_cast<int>(mat[0].size()) - col);
        for (int i = 0; i < length; ++i) ++count[mat[row + i][col + i]];
        for (int i = 0, value = 0; i < length; ++i) {
            while (count[value] == 0) ++value;
            --count[value];
            mat[row + i][col + i] = value;
        }
    }
};
""",
            trace=r"""
function run(M) {
  M = M.map(r => r.slice()); const m = M.length, n = M[0].length, S = [...[...Array(n).keys()].map(c => [0, c]), ...[...Array(m - 1).keys()].map(r => [r + 1, 0])]; A.step('Diagonals begin in the first row or in the first column.', A.grid('mat', M, { hl: Object.fromEntries(S.map(s => [s.join(), 'alt'])) })); for (const [r, c] of S) { const l = Math.min(m - r, n - c), K = [...Array(l).keys()].map(i => `${r + i},${c + i}`), v = K.map((_, i) => M[r + i][c + i]), C = {}; v.forEach(x => (C[x] = (C[x] || 0) + 1)); if (l === 1) { A.step(`The diagonal from (${r}, ${c}) has one value.`, A.grid('mat', M, { hl: { [K[0]]: 'ok' } })); continue; } A.step(`Diagonal from (${r}, ${c}): count ${v.join(', ')}.`, A.grid('mat', M, { hl: Object.fromEntries(K.map(k => [k, 'cur'])) }), A.map('count', C)); v.sort((a, b) => a - b).forEach((x, i) => (M[r + i][c + i] = x)); A.step(`Write ${v.join(', ')}.`, A.grid('mat', M, { hl: Object.fromEntries(K.map(k => [k, 'ok'])) })); } A.step('All diagonals are sorted.', A.grid('Result', M));
}
A.scenario('Wide matrix', '3 × 4', () => run([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]));
A.scenario('Square matrix', '3 × 3', () => run([[9, 8, 7], [6, 5, 4], [3, 2, 1]]));
""",
        ),
    ],
)
