"""3071. Minimum Operations to Write the Letter Y on a Grid"""

PROBLEM = dict(
    num=3071,
    slug='minimum-operations-to-write-the-letter-y-on-a-grid',
    title='Minimum Operations to Write the Letter Y on a Grid',
    diff='Medium',
    topic='Counting',
    spec=r"""
In an `n × n` grid (`n` odd) with values 0, 1, 2, the letter Y consists of the two diagonals from the upper corners to the centre and the vertical line from the centre down. All Y cells must be equal, all other cells must be equal, and both values must differ. Return the smallest number of changed cells.

**Example**
```
[[1,2,2],[1,1,0],[0,1,0]]                                   → 3
[[0,1,0,1,0],[2,1,0,1,2],[2,2,2,0,1],[2,2,2,2,2],[2,1,2,2,2]] → 12
```

**Constraints**
* `3 <= n <= 49`
""",
    test=r"""
static WriteLetterY solution;

TEST(examples) {
    expectEqual(3, solution.minimumOperationsToWriteY({{1, 2, 2}, {1, 1, 0}, {0, 1, 0}}));
    expectEqual(12, solution.minimumOperationsToWriteY(
                        {{0, 1, 0, 1, 0}, {2, 1, 0, 1, 2}, {2, 2, 2, 0, 1}, {2, 2, 2, 2, 2}, {2, 1, 2, 2, 2}}));
    expectEqual(4, solution.minimumOperationsToWriteY({{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Try all six patterns',
            idea='Compare the grid with each possible picture.',
            approach=r"""
**Brute force.** There are only six pictures: three values for the Y, two for the rest. Count the differing cells for each of them.

* Time: **O(n²)** — six passes over the grid.
* Space: **O(1)**
""",
            code=r"""
class WriteLetterY {
public:
    int minimumOperationsToWriteY(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), best = n * n;
        for (int a = 0; a < 3; ++a) {
            for (int b = 0; b < 3; ++b) {
                if (a == b) continue;
                int changes = 0;
                for (int r = 0; r < n; ++r) {
                    for (int c = 0; c < n; ++c) {
                        bool y = r > n / 2 ? c == n / 2 : c == r || c + r == n - 1;
                        if (grid[r][c] != (y ? a : b)) ++changes;
                    }
                }
                best = std::min(best, changes);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(g) {
  const n = g.length, Y = (r, c) => (r <= n >> 1 ? c === r || c === n - 1 - r : c === n >> 1); let m = n * n; A.step('Compare with every possible picture.', A.grid('grid', g)); for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) { if (a === b) continue; const h = {}; let k = 0; const p = g.map((q, r) => q.map((x, c) => { const w = Y(r, c) ? a : b; if (w !== x) { h[`${r},${c}`] = 'bad'; k++; } else h[`${r},${c}`] = 'ok'; return w; })); m = Math.min(m, k); A.step(`Y of ${a} on ${b}: ${k} cells differ.`, A.grid('grid', g, { hl: h }), A.grid('picture', p), A.vars({ best: m })); } A.step(`${m} changes.`, A.text('Result', m, 'ok'));
}
A.scenario('Small grid', '3 × 3', () => run([[1, 2, 2], [1, 1, 0], [0, 1, 0]]));
""",
        ),
        dict(
            name='Count values inside and outside',
            idea='Count each value on the Y and off it; then compare the nine combinations.',
            approach=r"""
**Keep as many as possible.** Cell `(r, c)` belongs to the Y if `r <= n/2` and it lies on a diagonal, or `r > n/2` and `c = n/2`. Count the values in both areas. For a value `a` inside and `b ≠ a` outside, `inside[a] + outside[b]` cells stay as they are.

* Time: **O(n²)** — one pass over the grid.
* Space: **O(1)** — six counters.
""",
            code=r"""
class WriteLetterY {
public:
    int minimumOperationsToWriteY(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), keep = 0;
        std::vector<int> inside(3);
        std::vector<int> outside(3);
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                bool y = r <= n / 2 ? c == r || c == n - 1 - r : c == n / 2;
                ++(y ? inside : outside)[grid[r][c]];
            }
        }
        for (int a = 0; a < 3; ++a)
            for (int b = 0; b < 3; ++b)
                if (a != b) keep = std::max(keep, inside[a] + outside[b]);
        return n * n - keep;
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, Y = (r, c) => (r <= n >> 1 ? c === r || c === n - 1 - r : c === n >> 1), I = [0, 0, 0], O = [0, 0, 0], h = {}; g.forEach((q, r) => q.forEach((_, c) => { if (Y(r, c)) h[`${r},${c}`] = 'sel'; })); A.step('The marked cells form the Y.', A.grid('grid', g, { hl: h })); g.forEach((q, r) => { q.forEach((x, c) => (Y(r, c) ? I : O)[x]++); A.step(`Count row ${r}.`, A.grid('grid', g, { hl: { ...h, ...Object.fromEntries(q.map((_, c) => [`${r},${c}`, Y(r, c) ? 'ok' : 'cur'])) } }), A.arr('on the Y', I), A.arr('elsewhere', O)); }); let k = 0; for (let a = 0; a < 3; a++) { const b = [0, 1, 2].filter(x => x !== a).sort((x, y) => O[y] - O[x])[0], s = I[a] + O[b]; k = Math.max(k, s); A.step(`Y of ${a}: the best other value is ${b}; ${I[a]} + ${O[b]} = ${s} cells can stay.`, A.arr('on the Y', I, { hl: { [a]: 'ok' } }), A.arr('elsewhere', O, { hl: { [b]: 'ok' } }), A.vars({ 'most cells kept': k })); } A.step(`${n * n} − ${k} = ${n * n - k} changes.`, A.text('Result', n * n - k, 'ok'));
}
A.scenario('Small grid', '3 × 3', () => run([[1, 2, 2], [1, 1, 0], [0, 1, 0]]));
A.scenario('Larger grid', '5 × 5', () => run([[0, 1, 0, 1, 0], [2, 1, 0, 1, 2], [2, 2, 2, 0, 1], [2, 2, 2, 2, 2], [2, 1, 2, 2, 2]]));
""",
        ),
    ],
)
