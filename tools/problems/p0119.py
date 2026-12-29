"""119. Pascal's Triangle II"""

PROBLEM = dict(
    num=119,
    slug='pascals-triangle-ii',
    title="Pascal's Triangle II",
    diff='Easy',
    topic='1D DP',
    spec=r"""
Return row `rowIndex` (0-based) of Pascal's triangle.

**Example**
```
3 → [1,3,3,1],   0 → [1],   1 → [1,1]
```

**Constraints**
* `0 <= rowIndex <= 33`

**Follow-up:** O(rowIndex) extra space.
""",
    test=r"""
static PascalsTriangleII solution;

TEST(examples) {
    expectEqual({1, 3, 3, 1}, solution.getRow(3));
    expectEqual({1}, solution.getRow(0));
    expectEqual({1, 1}, solution.getRow(1));
    expectEqual(1166803110, solution.getRow(33)[16]);
}
""",
    versions=[
        dict(
            name='Build the whole triangle',
            idea='Compute all rows and return the last one.',
            approach=r"""
**Direct translation.** Each inner number is the sum of the two above. All rows are stored, although only the last one is needed.

* Time: **O(k²)** — all numbers of the triangle.
* Space: **O(k²)** — all rows.
""",
            code=r"""
class PascalsTriangleII {
public:
    std::vector<int> getRow(int rowIndex) {
        std::vector<std::vector<int>> rows;
        for (int r = 0; r <= rowIndex; ++r) {
            std::vector<int> row;
            for (int c = 0; c <= r; ++c) row.push_back(c == 0 || c == r ? 1 : rows[r - 1][c - 1] + rows[r - 1][c]);
            rows.push_back(std::move(row));
        }
        return rows[rowIndex];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(k) {
  const T = []; const G = () => T.map(r => [...r, ...Array(k + 1 - r.length).fill('')]); for (let r = 0; r <= k; r++) { T.push([]); for (let c = 0; c <= r; c++) T[r].push(c === 0 || c === r ? 1 : T[r - 1][c - 1] + T[r - 1][c]); A.step(r < 2 ? `Row ${r} contains only ones.` : `Row ${r}: add neighbours of row ${r - 1}.`, A.grid('triangle', G(), { hl: Object.fromEntries(T[r].map((_, c) => [`${r},${c}`, 'cur'])) })); } A.step(`Return row ${k}.`, A.arr('Result', T[k]));
}
A.scenario('Row 5', 'rowIndex = 5', () => run(5));
A.scenario('Row 3', 'rowIndex = 3', () => run(3));
""",
        ),
        dict(
            name='One row, updated right to left',
            idea='Update one row in place from right to left: row[j] += row[j − 1].',
            approach=r"""
**In-place update.** Start with `[1]`. For each new row, append 1 and update `j` from right to left with `row[j] += row[j-1]`, so each
update still reads the previous row's values.

* Time: **O(k²)** — k rows of up to k updates.
* Space: **O(k)** — the single row.
""",
            code=r"""
class PascalsTriangleII {
public:
    std::vector<int> getRow(int rowIndex) {
        std::vector<int> row = {1};
        for (int i = 1; i <= rowIndex; ++i) {
            row.push_back(1);
            for (int j = i - 1; j >= 1; --j) row[j] = row[j] + row[j - 1];
        }
        return row;
    }
};
""",
            trace=r"""
function run(k) {
  const row = [1];
  A.step('Start with row 0: [1].', A.arr('row', row));
  for (let i = 1; i <= k; i++) { row.push(1); for (let j = i - 1; j >= 1; j--) row[j] += row[j - 1]; A.step(`Row ${i}: append 1, then from right to left add each value's left neighbour.`, A.arr('row', row, { hl: Object.fromEntries(row.map((_, j) => [j, j === 0 || j === i ? 'dim' : 'ok'])) })); }
}
A.scenario('Row 5', 'rowIndex = 5', () => run(5));
""",
        ),
        dict(
            name='Direct formula',
            idea='Each number follows from its left neighbour.',
            approach=r"""
**Binomial coefficients.** The number at `c` in row `k` is the one before it, multiplied by `k - c + 1` and divided by `c`. The division always leaves no rest. The product needs a `long long`.

* Time: **O(k)** — one step per number.
* Space: **O(k)** — the row.
""",
            code=r"""
class PascalsTriangleII {
public:
    std::vector<int> getRow(int rowIndex) {
        std::vector<int> row;
        long long value = 1;
        row.push_back(1);
        for (int c = 1; c <= rowIndex; ++c) {
            value = value * (rowIndex - c + 1) / c;
            row.push_back(static_cast<int>(value));
        }
        return row;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(k) {
  const R = [1]; A.step('Every row begins with 1.', A.arr(`row ${k}`, R)); for (let c = 1; c <= k; c++) { R.push(R[c - 1] * (k - c + 1) / c); A.step(`${R[c - 1]} · ${k - c + 1} / ${c} = ${R[c]}.`, A.arr(`row ${k}`, R, { hl: { [c - 1]: 'sel', [c]: 'ok' } })); } A.step('Done.', A.arr('Result', R));
}
A.scenario('Row 5', 'rowIndex = 5', () => run(5));
A.scenario('Row 8', 'rowIndex = 8', () => run(8));
""",
        ),
    ],
)
