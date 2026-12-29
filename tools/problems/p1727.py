"""1727. Largest Submatrix With Rearrangements"""

PROBLEM = dict(
    num=1727,
    slug='largest-submatrix-with-rearrangements',
    title='Largest Submatrix With Rearrangements',
    diff='Medium',
    topic='Matrix',
    spec=r"""
The columns of a binary matrix may be put into any order. Return the largest area of a rectangle that contains only ones.

**Example**
```
[[0,0,1],[1,1,1],[1,0,1]] → 4
[[1,0,1,0,1]]             → 3
[[1,1,0],[1,0,1]]         → 2
```

**Constraints**
* `1 <= m * n <= 10^5`
""",
    test=r"""
static LargestRearrangedSubmatrix solution;

TEST(examples) {
    expectEqual(4, solution.largestSubmatrix({{0, 0, 1}, {1, 1, 1}, {1, 0, 1}}));
    expectEqual(3, solution.largestSubmatrix({{1, 0, 1, 0, 1}}));
    expectEqual(2, solution.largestSubmatrix({{1, 1, 0}, {1, 0, 1}}));
    expectEqual(0, solution.largestSubmatrix({{0}}));
}
""",
    versions=[
        dict(
            name='Sort the heights of each row',
            idea='Compute the heights and sort them for every row.',
            approach=r"""
**Greedy by height.** With the heights in falling order, the first `k` columns have at least the height of the `k`-th.

* Time: **O(m · n log n)** — sorting per row.
* Space: **O(n)** — heights and their sorted copy.
""",
            code=r"""
class LargestRearrangedSubmatrix {
public:
    int largestSubmatrix(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix[0]), best = 0;
        std::vector<int> height(n);
        for (const std::vector<int>& row : matrix) {
            for (int c = 0; c < n; ++c) height[c] = row[c] == 0 ? 0 : height[c] + 1;
            std::vector<int> sorted = height;
            std::sort(sorted.begin(), sorted.end());
            for (int i = 0; i < n; ++i) best = std::max(best, sorted[i] * (n - i));
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(M) {
  let b = 0; const h = M[0].map(() => 0); A.step('Compute the height of the ones above each cell.', A.grid('matrix', M)); M.forEach((r, i) => { r.forEach((x, j) => (h[j] = x ? h[j] + 1 : 0)); A.step(`Heights at row ${i}.`, A.grid('matrix', M, { hl: Object.fromEntries(r.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('height', h)); const s = h.slice().sort((x, y) => y - x), a = s.map((x, j) => x * (j + 1)), m = Math.max(...a); b = Math.max(b, m); A.step(`Sorted: the best area here is ${m}.`, A.arr('sorted heights', s, { noIdx: true, hl: m ? Object.fromEntries([...Array(a.indexOf(m) + 1).keys()].map(j => [j, 'ok'])) : {} }), A.vars({ best: b })); }); A.step(`Largest area: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[0, 0, 1], [1, 1, 1], [1, 0, 1]]));
""",
        ),
        dict(
            name='Keep the columns ordered by height',
            idea='Columns whose run of ones goes on stay in front, in their old order.',
            approach=r"""
**Heights in falling order without sorting.** The height of a cell is the number of ones directly above, including itself. In a row, the `k` highest columns form a rectangle with the smallest of these heights. From one row to the next, all surviving columns grow by one, so their order stays the same; columns with a new run of height 1 follow at the end. So the list of columns can be rebuilt in linear time.

* Time: **O(m · n)** — two passes per row.
* Space: **O(n)** — the column list with heights.
""",
            code=r"""
class LargestRearrangedSubmatrix {
public:
    int largestSubmatrix(const std::vector<std::vector<int>>& matrix) {
        int best = 0;
        std::vector<std::vector<int>> columns;  // column and height, highest first
        for (const std::vector<int>& row : matrix) {
            std::vector<std::vector<int>> next;
            std::vector<bool> kept(row.size());
            for (const std::vector<int>& c : columns) {
                if (row[c[0]] == 0) continue;
                next.push_back({c[0], c[1] + 1});
                kept[c[0]] = true;
            }
            for (int c = 0; c < std::ssize(row); ++c)
                if (row[c] == 1 && !kept[c]) next.push_back({c, 1});
            for (int i = 0; i < std::ssize(next); ++i) best = std::max(best, (i + 1) * next[i][1]);
            columns = std::move(next);
        }
        return best;
    }
};
""",
            trace=r"""
function run(M) {
  let b = 0, C = []; A.step('For every row, keep the columns ordered by the height of their ones.', A.grid('matrix', M)); M.forEach((r, i) => { const o = C.length, k = C.filter(c => r[c[0]]).map(c => [c[0], c[1] + 1]), n = r.map((x, j) => j).filter(j => r[j] && !k.some(c => c[0] === j)).map(j => [j, 1]); C = [...k, ...n]; A.step(`Row ${i}: ${k.length} of ${o} column${o === 1 ? '' : 's'} continue${n.length ? `, new at the end: ${n.map(c => c[0]).join(', ')}` : ''}.`, A.grid('matrix', M, { hl: Object.fromEntries(r.map((x, j) => [`${i},${j}`, x ? 'cur' : ''])) }), A.arr('columns', C.map(c => `col ${c[0]}`), { noIdx: true }), A.arr('height', C.map(c => c[1]), { noIdx: true })); const a = C.map((c, j) => (j + 1) * c[1]), m = Math.max(0, ...a); b = Math.max(b, m); A.step(C.length ? `Areas with 1, 2, … columns: ${a.join(', ')}.` : 'No ones in this row.', A.arr('height', C.map(c => c[1]), { noIdx: true, hl: Object.fromEntries([...Array(a.indexOf(m) + 1).keys()].map(j => [j, 'ok'])) }), A.vars({ best: b })); }); A.step(`Largest area: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[0, 0, 1], [1, 1, 1], [1, 0, 1]]));
A.scenario('Columns come and go', '4 × 4', () => run([[1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 0, 1], [0, 1, 1, 1]]));
""",
        ),
    ],
)
