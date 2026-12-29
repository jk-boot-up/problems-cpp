"""2946. Matrix Similarity After Cyclic Shifts"""

PROBLEM = dict(
    num=2946,
    slug='matrix-similarity-after-cyclic-shifts',
    title='Matrix Similarity After Cyclic Shifts',
    diff='Easy',
    topic='Matrix',
    spec=r"""
In each of `k` steps, every row with an even index is shifted cyclically to the left by one, every row with an odd index to the right. Return whether the matrix equals the original after all steps.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]], k = 4       → false
[[1,2,1,2],[5,5,5,5],[6,3,6,3]], k = 2 → true
```

**Constraints**
* up to `25 × 25` numbers, `1 <= k <= 50`
""",
    test=r"""
static CyclicShifts solution;

TEST(examples) {
    expectFalse(solution.areSimilar({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 4));
    expectTrue(solution.areSimilar({{1, 2, 1, 2}, {5, 5, 5, 5}, {6, 3, 6, 3}}, 2));
    expectTrue(solution.areSimilar({{2, 2}, {2, 2}}, 3));
    expectTrue(solution.areSimilar({{1, 2, 3}}, 3));
}
""",
    versions=[
        dict(
            name='Simulate all steps',
            idea='Really shift the rows k times and compare at the end.',
            approach=r"""
**Simulation.** Work on a copy of each row; `std::rotate` moves everything by one place.

* Time: **O(k · m · n)** — all cells in each step.
* Space: **O(n)** — one copied row.
""",
            code=r"""
class CyclicShifts {
public:
    bool areSimilar(const std::vector<std::vector<int>>& mat, int k) {
        for (int r = 0; r < std::ssize(mat); ++r) {
            std::vector<int> row = mat[r];
            for (int step = 0; step < k; ++step) {
                if (r % 2 == 0) std::rotate(row.begin(), row.begin() + 1, row.end());  // one step to the left
                else std::rotate(row.begin(), row.end() - 1, row.end());               // one step to the right
            }
            if (row != mat[r]) return false;
        }
        return true;
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(M, k) {
  let C = M.map(r => r.slice()); A.step('Even rows go left, odd rows go right.', A.grid('mat', M)); for (let s = 1; s <= k; s++) { C = C.map((r, i) => (i % 2 ? [r.at(-1), ...r.slice(0, -1)] : [...r.slice(1), r[0]])); A.step(`After step ${s}.`, A.grid('mat', M), A.grid('shifted', C)); } const h = {}; let o = true; C.forEach((r, i) => r.forEach((x, j) => { const e = x === M[i][j]; o &&= e; h[`${i},${j}`] = e ? 'ok' : 'bad'; })); A.step('Compare with the original.', A.grid('mat', M), A.grid('shifted', C, { hl: h })); A.step(o ? 'Both are equal.' : 'They differ.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Repeating rows', 'k = 2', () => run([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2));
A.scenario('Rows change', 'k = 4', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 4));
""",
        ),
        dict(
            name='Compare with the shifted index',
            idea='A row is unchanged if every element equals the one k places further.',
            approach=r"""
**The direction does not matter.** Shifting left by `k` gives the original row exactly if shifting right by `k` does: one undoes the other. So compare each element with the one `k` places further, modulo the length.

* Time: **O(m · n)** — each cell once, independent of `k`.
* Space: **O(1)**
""",
            code=r"""
class CyclicShifts {
public:
    bool areSimilar(const std::vector<std::vector<int>>& mat, int k) {
        for (const std::vector<int>& row : mat)
            for (int c = 0; c < std::ssize(row); ++c)
                if (row[c] != row[(c + k) % std::ssize(row)]) return false;
        return true;
    }
};
""",
            trace=r"""
function run(M, k) {
  const n = M[0].length; A.step(`${k} steps shift each row by ${k % n} place${k % n === 1 ? '' : 's'}, modulo ${n}.`, A.grid('mat', M)); for (let r = 0; r < M.length; r++) for (let c = 0; c < n; c++) { const d = (c + k) % n, o = M[r][c] === M[r][d]; A.step(`Row ${r}: ${M[r][c]} at column ${c}, ${M[r][d]} at column ${d}: ${o ? 'equal' : 'different'}.`, A.grid('mat', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'bad', [`${r},${d}`]: o ? 'ok' : 'bad' } })); if (!o) { A.step('The matrix changes.', A.vars({ row: r })); A.step('Not similar.', A.text('Result', false, 'bad')); return; } } A.step('All rows stay the same.', A.text('Result', true, 'ok'));
}
A.scenario('Repeating rows', 'k = 2', () => run([[1, 2, 1, 2], [5, 5, 5, 5], [6, 3, 6, 3]], 2));
A.scenario('A row changes', 'k = 4', () => run([[7, 7, 7], [4, 5, 6]], 4));
""",
        ),
    ],
)
