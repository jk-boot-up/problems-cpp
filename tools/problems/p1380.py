"""1380. Lucky Numbers in a Matrix"""

PROBLEM = dict(
    num=1380,
    slug='lucky-numbers-in-a-matrix',
    title='Lucky Numbers in a Matrix',
    diff='Easy',
    topic='Matrix',
    spec=r"""
All numbers of the matrix are different. A lucky number is the smallest in its row and the largest in its column. Return all lucky numbers.

**Example**
```
[[3,7,8],[9,11,13],[15,16,17]]     → [15]
[[1,10,4,2],[9,3,8,7],[15,16,17,12]] → [12]
```

**Constraints**
* up to `50 × 50` numbers
""",
    test=r"""
static LuckyNumbers solution;

TEST(examples) {
    expectEqual({15}, solution.luckyNumbers({{3, 7, 8}, {9, 11, 13}, {15, 16, 17}}));
    expectEqual({12}, solution.luckyNumbers({{1, 10, 4, 2}, {9, 3, 8, 7}, {15, 16, 17, 12}}));
    expectEqual({7}, solution.luckyNumbers({{7, 8}, {1, 2}}));
    expectEqual({}, solution.luckyNumbers({{1, 4}, {3, 2}}));
}
""",
    versions=[
        dict(
            name='Test each cell',
            idea='Look through the whole row and column of every cell.',
            approach=r"""
**Definition as code.** Stop as soon as a smaller number in the row or a larger one in the column is found.

* Time: **O(m · n · (m + n))** — up to one row and one column per cell.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class LuckyNumbers {
public:
    std::vector<int> luckyNumbers(const std::vector<std::vector<int>>& matrix) {
        std::vector<int> lucky;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c)
                if (isLucky(matrix, r, c)) lucky.push_back(matrix[r][c]);
        return lucky;
    }

private:
    bool isLucky(const std::vector<std::vector<int>>& matrix, int r, int c) {
        for (int x : matrix[r])
            if (x < matrix[r][c]) return false;
        for (const std::vector<int>& row : matrix)
            if (row[c] > matrix[r][c]) return false;
        return true;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(M) {
  const L = []; A.step('Test every cell.', A.grid('matrix', M)); M.forEach((row, r) => row.forEach((x, c) => { const i = row.findIndex(y => y < x), j = M.findIndex(q => q[c] > x), o = i < 0 && j < 0; if (o) L.push(x); A.step(i >= 0 ? `${x}: ${row[i]} in the row is smaller.` : j >= 0 ? `${x}: ${M[j][c]} in the column is larger.` : `${x} is lucky.`, A.grid('matrix', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'cur', ...(i >= 0 ? { [`${r},${i}`]: 'bad' } : j >= 0 ? { [`${j},${c}`]: 'bad' } : {}) } }), A.arr('lucky', L, { noIdx: true })); })); A.step(L.length ? `Lucky: ${L.join(', ')}.` : 'There is no lucky number.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('One lucky number', '3 × 4', () => run([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]));
""",
        ),
        dict(
            name='Row minima and column maxima',
            idea='Compute both extremes first; a lucky number is equal to both.',
            approach=r"""
**Two arrays.** One pass gives the minimum of each row and the maximum of each column. Then compare each row minimum with each column maximum: since all numbers are different, equal values mean the same cell.

* Time: **O(m · n)** — two passes.
* Space: **O(m + n)** — the two arrays.
""",
            code=r"""
class LuckyNumbers {
public:
    std::vector<int> luckyNumbers(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<int> rowMin(m);
        std::vector<int> colMax(n);
        std::fill(rowMin.begin(), rowMin.end(), INT_MAX);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                rowMin[r] = std::min(rowMin[r], matrix[r][c]);
                colMax[c] = std::max(colMax[c], matrix[r][c]);
            }
        }
        std::vector<int> lucky;
        for (int min : rowMin)
            for (int max : colMax)
                if (min == max) lucky.push_back(min);
        return lucky;
    }
};
""",
            trace=r"""
function run(M) {
  const R = M.map(r => Math.min(...r)), C = M[0].map((_, c) => Math.max(...M.map(r => r[c]))), L = []; A.step('First the smallest number of each row.', A.grid('matrix', M)); M.forEach((r, i) => A.step(`Row ${i}: ${R[i]}.`, A.grid('matrix', M, { hl: { [`${i},${r.indexOf(R[i])}`]: 'alt' } }), A.arr('row minimum', R.slice(0, i + 1)))); C.forEach((x, c) => A.step(`Column ${c}: largest number ${x}.`, A.grid('matrix', M, { hl: { [`${M.findIndex(r => r[c] === x)},${c}`]: 'cur' } }), A.arr('row minimum', R), A.arr('column maximum', C.slice(0, c + 1)))); R.forEach((x, i) => { const c = C.indexOf(x); if (c >= 0) L.push(x); A.step(c >= 0 ? `${x} is in both arrays: lucky.` : `${x} is not a column maximum.`, A.grid('matrix', M, { hl: { [`${i},${M[i].indexOf(x)}`]: c >= 0 ? 'ok' : 'bad' } }), A.arr('row minimum', R, { hl: { [i]: c >= 0 ? 'ok' : 'bad' } }), A.arr('column maximum', C, { hl: { [c]: 'ok' } })); }); A.step(L.length ? `Lucky: ${L.join(', ')}.` : 'There is no lucky number.', A.arr('Result', L, { noIdx: true }));
}
A.scenario('One lucky number', '3 × 4', () => run([[1, 10, 4, 2], [9, 3, 8, 7], [15, 16, 17, 12]]));
A.scenario('No lucky number', '2 × 2', () => run([[1, 4], [3, 2]]));
""",
        ),
    ],
)
