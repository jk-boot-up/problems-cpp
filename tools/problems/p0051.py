"""51. N-Queens"""

PROBLEM = dict(
    num=51,
    slug='n-queens',
    title='N-Queens',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Return all distinct solutions to the `n`-queens puzzle as boards of strings, where `'Q'` is a queen and `'.'` an empty square.

**Example**
```
n = 4 → [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
```

**Constraints**
* `1 <= n <= 9`
""",
    test=r"""
static NQueens solution;

TEST(four) {
    expectEqual({{".Q..", "...Q", "Q...", "..Q."}, {"..Q.", "Q...", "...Q", ".Q.."}}, solution.solveNQueens(4));
}

TEST(counts) {
    expectEqual(1, std::ssize(solution.solveNQueens(1)));
    expectEqual(92, std::ssize(solution.solveNQueens(8)));
}
""",
    versions=[
        dict(
            name='Test all orders of columns',
            idea='Each row gets a different column; test the diagonals at the end.',
            approach=r"""
**Brute force over permutations.** Different columns are ensured from the start. Only complete boards are tested: two queens share a diagonal if their distance in rows equals their distance in columns. Most orders have a conflict in the first rows already, but this is noticed late.

* Time: **O(n! · n²)** — all orders, each with a comparison of all pairs.
* Space: **O(n)** — one order, besides the result.
""",
            code=r"""
class NQueens {
public:
    std::vector<std::vector<std::string>> solveNQueens(int n) {
        std::vector<std::vector<std::string>> out;
        std::vector<int> column(n);
        std::vector<bool> used(n);
        place(0, column, used, out);
        return out;
    }

private:
    void place(int row, std::vector<int>& column, std::vector<bool>& used, std::vector<std::vector<std::string>>& out) {
        int n = std::ssize(column);
        if (row == n) {
            if (peaceful(column)) out.push_back(board(column));
            return;
        }
        for (int c = 0; c < n; ++c) {
            if (used[c]) continue;
            used[c] = true;
            column[row] = c;
            place(row + 1, column, used, out);
            used[c] = false;
        }
    }

    bool peaceful(const std::vector<int>& column) {
        for (int a = 0; a < std::ssize(column); ++a)
            for (int b = a + 1; b < std::ssize(column); ++b)
                if (b - a == std::abs(column[a] - column[b])) return false;
        return true;
    }

    std::vector<std::string> board(const std::vector<int>& column) {
        std::vector<std::string> rows;
        for (int c : column) rows.push_back(std::string(c, '.') + "Q" + std::string(std::ssize(column) - c - 1, '.'));
        return rows;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let k = 0, t = 0; A.step('One queen per row, all in different columns.', A.vars({ n })); const f = p => { if (p.length === n) { t++; let x = null; for (let a = 0; a < n && !x; a++) for (let b = a + 1; b < n && !x; b++) if (b - a === Math.abs(p[a] - p[b])) x = [a, b]; if (!x) k++; const G = p.map(c => [...Array(n).keys()].map(j => (j === c ? 'Q' : '.'))); A.step(x ? `Columns ${p.join(', ')}: rows ${x[0]} and ${x[1]} share a diagonal.` : `Columns ${p.join(', ')}: a solution.`, A.grid('board', G, { hl: Object.fromEntries((x || [...p.keys()]).map(r => [`${r},${p[r]}`, x ? 'bad' : 'ok'])) }), A.vars({ tested: t, solutions: k })); return; } for (let c = 0; c < n; c++) if (!p.includes(c)) f([...p, c]); }; f([]); A.step(`${k} solutions in ${t} orders.`, A.text('Result', k, 'ok'));
}
A.scenario('Four queens', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Backtracking with attack sets',
            idea='Row by row, place a queen in a column not attacked by column or either diagonal; record full boards.',
            approach=r"""
**Backtracking.** Row by row, try each column whose `col[c]`, `d1[r + c]` and `d2[r - c + n - 1]` flags are free. When all rows are
filled, build the board strings.

* Time: **O(n!)** — at most n choices in the first row, n − 1 in the next, and so on.
* Space: **O(n)** — the flags and current placement (plus the output).
""",
            code=r"""
class NQueens {
public:
    std::vector<std::vector<std::string>> solveNQueens(int n) {
        std::vector<std::vector<std::string>> out;
        std::vector<int> queens(n);
        std::vector<bool> col(n);
        std::vector<bool> d1(2 * n);
        std::vector<bool> d2(2 * n);
        place(n, 0, queens, col, d1, d2, out);
        return out;
    }

private:
    void place(int n, int r, std::vector<int>& queens, std::vector<bool>& col, std::vector<bool>& d1,
               std::vector<bool>& d2, std::vector<std::vector<std::string>>& out) {
        if (r == n) {
            std::vector<std::string> board;
            for (int q : queens) {
                std::string row(n, '.');
                row[q] = 'Q';
                board.push_back(std::move(row));
            }
            out.push_back(board);
            return;
        }
        for (int c = 0; c < n; ++c) {
            if (col[c] || d1[r + c] || d2[r - c + n - 1]) continue;
            queens[r] = c;
            col[c] = d1[r + c] = d2[r - c + n - 1] = true;
            place(n, r + 1, queens, col, d1, d2, out);
            col[c] = d1[r + c] = d2[r - c + n - 1] = false;
        }
    }
};
""",
            trace=r"""
function run(n) {
  const qs = []; let count = 0;
  const board = () => { const g = [...Array(n)].map(() => new Array(n).fill('')); qs.forEach((c, r) => (g[r][c] = '♛')); return g; };
  (function place(r) {
    if (r === n) { count++; A.step(`Board #${count} complete.`, A.grid('board', board(), { hl: qs.map((c, rr) => [`${rr},${c}`, 'ok']) })); return; }
    for (let c = 0; c < n; c++) {
      if (qs.some((cc, rr) => cc === c || Math.abs(cc - c) === r - rr)) continue;
      qs.push(c); A.step(`Row ${r}: column ${c} is safe.`, A.grid('board', board(), { hl: qs.map((cc, rr) => [`${rr},${cc}`, rr === r ? 'cur' : 'sel']) }));
      place(r + 1); qs.pop();
    }
  })(0);
  A.step(`${count} boards for n = ${n}.`, A.text('Result', count, 'ok'));
}
A.scenario('n = 4', 'two boards', () => run(4));
""",
        ),
    ],
)
