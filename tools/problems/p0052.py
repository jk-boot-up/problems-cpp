"""52. N-Queens II"""

PROBLEM = dict(
    num=52,
    slug='n-queens-ii',
    title='N-Queens II',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Place `n` queens on an `n × n` chessboard so that no two attack each other (no shared row, column or diagonal). Return the number of
distinct solutions.

**Example**
```
Input:  n = 4
Output: 2
```

**Constraints**
* `1 <= n <= 9`
""",
    test=r"""
static NQueensII solution;

static void counts(int n, int expected) { expectEqual(expected, solution.totalNQueens(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 0);
    counts(3, 0);
    counts(4, 2);
    counts(5, 10);
    counts(8, 92);
    counts(9, 352);
}
""",
    versions=[
        dict(
            name='Boolean arrays',
            idea='Same row-by-row search, tracking attacked columns and diagonals in boolean arrays.',
            approach=r"""
**Three boolean arrays.** `col[c]`, `d1[r + c]` and `d2[r - c + n - 1]` mark attacked columns and diagonals.

* Time: **O(n!)** — same search tree as the bitmask version, with slightly more work per step.
* Space: **O(n)** — the arrays and recursion.
""",
            code=r"""
class NQueensII {
    std::vector<bool> col;
    std::vector<bool> d1;
    std::vector<bool> d2;

public:
    int totalNQueens(int n) {
        col = std::vector<bool>(n);
        d1 = std::vector<bool>(2 * n);
        d2 = std::vector<bool>(2 * n);
        return place(n, 0);
    }

private:
    int place(int n, int r) {
        if (r == n) return 1;
        int count = 0;
        for (int c = 0; c < n; ++c) {
            if (col[c] || d1[r + c] || d2[r - c + n - 1]) continue;
            col[c] = d1[r + c] = d2[r - c + n - 1] = true;
            count += place(n, r + 1);
            col[c] = d1[r + c] = d2[r - c + n - 1] = false;
        }
        return count;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  const qs = []; let count = 0;
  (function place(r) {
    if (r === n) { count++; const g = [...Array(n)].map(() => new Array(n).fill('')); qs.forEach((c, rr) => (g[rr][c] = '♛')); A.step(`Solution #${count}.`, A.grid('board', g, { hl: qs.map((c, rr) => [`${rr},${c}`, 'ok']) })); return; }
    for (let c = 0; c < n; c++) if (qs.every((cc, rr) => cc !== c && Math.abs(cc - c) !== r - rr)) { qs.push(c); place(r + 1); qs.pop(); }
  })(0);
  A.step(`${count} solutions.`, A.text('Result', count, 'ok'));
}
A.scenario('n = 4', 'two solutions', () => run(4));
""",
        ),
        dict(
            name='Bitmask backtracking',
            idea='Place one queen per row; three bitmasks track attacked columns and both diagonals.',
            approach=r"""
**Bitmasks.** Go row by row. `cols`, `diag1` and `diag2` mark attacked squares for the current row (the diagonal masks shift by one
column per row). Free squares are `~(cols | diag1 | diag2) & full`; take the lowest free bit, recurse, repeat.

* Time: **O(n!)** — at most n choices in row 0, n − 1 in row 1, and so on (far fewer after pruning).
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class NQueensII {
public:
    int totalNQueens(int n) { return place(n, 0, 0, 0, 0); }

private:
    int place(int n, int row, int cols, int diag1, int diag2) {
        if (row == n) return 1;
        int count = 0, full = (1 << n) - 1;
        int free = ~(cols | diag1 | diag2) & full;
        while (free != 0) {
            int bit = free & -free;  // lowest free column
            free -= bit;
            count += place(n, row + 1, cols | bit, (diag1 | bit) << 1, (diag2 | bit) >> 1);
        }
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  const qs = []; let count = 0;
  const board = () => { const g = [...Array(n)].map(() => new Array(n).fill('')); qs.forEach((c, r) => (g[r][c] = '♛')); return g; };
  const attacked = r => { const s = new Set(); qs.forEach((c, rr) => { const d = r - rr; [c, c - d, c + d].forEach(x => x >= 0 && x < n && s.add(x)); }); return s; };
  A.step(`Place one queen per row on a ${n} × ${n} board. Red squares in the next row are attacked.`, A.grid('board', board()));
  (function place(r) {
    if (r === n) { count++; A.step(`All ${n} queens are placed: solution #${count}.`, A.grid('board', board(), { hl: qs.map((c, rr) => [`${rr},${c}`, 'ok']) }), A.vars({ solutions: count })); return; }
    const att = attacked(r);
    for (let c = 0; c < n; c++) {
      if (att.has(c)) continue;
      qs.push(c);
      A.step(`Row ${r}: column ${c} is safe. Place a queen.`, A.grid('board', board(), { hl: qs.map((cc, rr) => [`${rr},${cc}`, rr === r ? 'cur' : 'sel']).concat(r + 1 < n ? [...attacked(r + 1)].map(x => [`${r + 1},${x}`, 'bad']) : []) }), A.vars({ solutions: count }));
      place(r + 1);
      qs.pop();
    }
    if (r > 0 && [...Array(n).keys()].every(c => att.has(c))) A.step(`Row ${r}: every column is attacked. Backtrack.`, A.grid('board', board(), { hl: [...Array(n).keys()].map(c => [`${r},${c}`, 'bad']) }));
  })(0);
  A.step(`${count} solutions for n = ${n}.`, A.text('Result', count, 'ok'));
}
A.scenario('n = 4', 'two solutions', () => run(4));
""",
        ),
    ],
)
