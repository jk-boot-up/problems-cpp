"""1424. Diagonal Traverse II"""

PROBLEM = dict(
    num=1424,
    slug='diagonal-traverse-ii',
    title='Diagonal Traverse II',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Given a jagged 2-D list `nums` (rows may have different lengths), return all elements in diagonal order: anti-diagonals `i + j = 0, 1, 2,
…`, each read from bottom-left to top-right.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,4,2,7,5,3,8,6,9]
[[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16]] → [1,6,2,8,7,3,9,4,12,10,5,13,11,14,15,16]
```

**Constraints**
* Up to `10^5` elements in total
""",
    test=r"""
static DiagonalTraverseII solution;

TEST(examples) {
    expectEqual({1, 4, 2, 7, 5, 3, 8, 6, 9}, solution.findDiagonalOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({1, 6, 2, 8, 7, 3, 9, 4, 12, 10, 5, 13, 11, 14, 15, 16},
                solution.findDiagonalOrder({{1, 2, 3, 4, 5}, {6, 7}, {8}, {9, 10, 11}, {12, 13, 14, 15, 16}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1, 2, 3}}));
}
""",
    versions=[
        dict(
            name='Buckets by i + j',
            idea='Cells on one anti-diagonal share i + j; bucket them, visiting rows bottom-up so each bucket is already in output order.',
            approach=r"""
**Group by diagonal.** Element `(i, j)` belongs to diagonal `i + j`. Walk the rows from the **last** to the first and append each element to
its diagonal's bucket: within a bucket the larger `i` comes first, which is the bottom-left-to-top-right order. Concatenate the buckets.
Only existing cells are touched, which matters for very jagged input.

* Time: **O(N)** — `N` elements.
* Space: **O(N)** — the buckets.
""",
            code=r"""
class DiagonalTraverseII {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& nums) {
        std::vector<std::vector<int>> buckets;
        int total = 0;
        for (int i = std::ssize(nums) - 1; i >= 0; --i) {
            const std::vector<int>& row = nums[i];
            for (int j = 0; j < std::ssize(row); ++j) {
                while (std::ssize(buckets) <= i + j) buckets.emplace_back();
                buckets[i + j].push_back(row[j]);
                ++total;
            }
        }
        std::vector<int> out(total);
        int k = 0;
        for (const std::vector<int>& b : buckets)
            for (int v : b) out[k++] = v;
        return out;
    }
};
""",
            trace=r"""
function run(rows) {
  const w = Math.max(...rows.map(r => r.length)), grid = rows.map(r => [...r, ...new Array(w - r.length).fill('')]), buckets = [];
  A.step('Cells on the same anti-diagonal share the same i + j.', A.grid('nums', grid));
  for (let i = rows.length - 1; i >= 0; i--) {
    rows[i].forEach((v, j) => { while (buckets.length <= i + j) buckets.push([]); buckets[i + j].push(v); });
    A.step(`Row ${i} (walking bottom-up): each value joins bucket i + j. Lower rows go first, so each bucket reads bottom-left to top-right.`, A.grid('nums', grid, { hl: Object.fromEntries(rows[i].map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('buckets', buckets.map(b => b.join(',') || '·')));
  }
  const out = buckets.flat();
  A.step(`Concatenate the buckets: [${out}].`, A.arr('result', out));
}
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Jagged', 'rows of different lengths', () => run([[1, 2, 3, 4, 5], [6, 7], [8], [9, 10, 11], [12, 13, 14, 15, 16]]));
""",
        ),
        dict(
            name='Breadth-first search',
            idea='Walk from the first cell down and to the right.',
            approach=r"""
**Without buckets.** From a cell in the first column, the cell below is added first; from every cell, its right neighbour follows. So the queue delivers the diagonals one after the other, each from bottom left to top right. No cell is added twice.

* Time: **O(N)** — for `N` numbers in total.
* Space: **O(d)** — the queue holds about one diagonal; up to `N`.
""",
            code=r"""
class DiagonalTraverseII {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& nums) {
        std::vector<int> out;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            int r = cell[0], c = cell[1];
            out.push_back(nums[r][c]);
            if (c == 0 && r + 1 < std::ssize(nums)) queue.push({r + 1, 0});
            if (c + 1 < std::ssize(nums[r])) queue.push({r, c + 1});
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(M) {
  const w = Math.max(...M.map(r => r.length)), G = M.map(r => [...r, ...Array(w - r.length).fill('')]), Q = [[0, 0]], O = [], D = {}; A.step('Begin at the top left.', A.grid('nums', G, { hl: { '0,0': 'cur' } })); while (Q.length) { const [r, c] = Q.shift(), N = []; O.push(M[r][c]); if (!c && r + 1 < M.length) N.push([r + 1, 0]); if (c + 1 < M[r].length) N.push([r, c + 1]); Q.push(...N); A.step(`Write ${M[r][c]}${N.length ? `, add ${N.map(([x, y]) => M[x][y]).join(' and ')}` : ''}.`, A.grid('nums', G, { hl: { ...D, ...Object.fromEntries(Q.map(p => [p.join(','), 'sel'])), [`${r},${c}`]: 'cur' } }), A.arr('queue', Q.map(([x, y]) => M[x][y]), { noIdx: true }), A.arr('output', O, { noIdx: true })); D[`${r},${c}`] = 'ok'; } A.step('Done.', A.arr('Result', O));
}
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Different lengths', 'three rows', () => run([[1, 2, 3, 4], [5], [6, 7, 8]]));
""",
        ),
    ],
)
