"""36. Valid Sudoku"""

PROBLEM = dict(
    num=36,
    slug='valid-sudoku',
    title='Valid Sudoku',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Decide whether a partially filled 9×9 Sudoku board is **valid**. Only the filled cells need to follow the rules:
* each row has the digits `1-9` at most once,
* each column has the digits `1-9` at most once,
* each of the nine 3×3 boxes has the digits `1-9` at most once.

Empty cells are `'.'`. A valid board does not need to be solvable.

**Example**
```
Input: the classic example board (rows "53..7....", "6..195...", ...)
Output: true
Changing the top-left 5 to 8 makes column 0 contain 8 twice → false
```

**Constraints**
* `board` is 9×9; each cell is a digit `1-9` or `'.'`.
""",
    test=r"""
static ValidSudoku solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

static const std::vector<std::string> VALID = {"53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
                                               "7...2...6", ".6....28.", "...419..5", "....8..79"};

TEST(validBoard) { expectTrue(solution.isValidSudoku(board(VALID))); }

TEST(duplicateInColumn) {
    std::vector<std::string> rows = VALID;
    rows[0] = "83..7....";
    expectFalse(solution.isValidSudoku(board(rows)));
}

TEST(duplicateInBox) {
    std::vector<std::string> rows = VALID;
    rows[1] = "6.5195...";
    expectFalse(solution.isValidSudoku(board(rows)));
}
""",
    versions=[
        dict(
            name='Three separate checks',
            idea='Test all rows, then all columns, then all boxes.',
            approach=r"""
**One helper for all groups.** Each of the 27 groups consists of nine cells. A single method gets the position of the first cell and the step pattern, and looks for a repeated digit. The board is read three times.

* Time: **O(1)** — 3 · 81 cells.
* Space: **O(1)** — nine marks.
""",
            code=r"""
class ValidSudoku {
public:
    bool isValidSudoku(const std::vector<std::string>& board) {
        for (int i = 0; i < 9; ++i) {
            std::string column(9, '\0');
            std::string box(9, '\0');
            for (int k = 0; k < 9; ++k) {
                column[k] = board[k][i];
                box[k] = board[i / 3 * 3 + k / 3][i % 3 * 3 + k % 3];
            }
            if (repeats(board[i]) || repeats(column) || repeats(box)) return false;
        }
        return true;
    }

private:
    bool repeats(const std::string& group) {
        std::vector<bool> seen(10);
        for (char c : group) {
            if (c == '.') continue;
            if (seen[c - '0']) return true;
            seen[c - '0'] = true;
        }
        return false;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(B) {
  const G = B.map(r => [...r]), X = [...Array(9).keys()]; A.step('Collect row, column and box with the same number.', A.grid('board', G)); for (const i of X) for (const [n, K] of [['Row', X.map(k => [i, k])], ['Column', X.map(k => [k, i])], ['Box', X.map(k => [Math.floor(i / 3) * 3 + Math.floor(k / 3), i % 3 * 3 + k % 3])]]) { const v = K.map(([r, c]) => G[r][c]), d = v.find((x, j) => x !== '.' && v.indexOf(x) !== j); A.step(d ? `${n} ${i}: ${d} occurs twice.` : `${n} ${i}: no repetition.`, A.grid('board', G, { hl: Object.fromEntries(K.map(([r, c]) => [`${r},${c}`, d ? (G[r][c] === d ? 'bad' : 'sel') : 'ok'])) })); if (d) { A.step('The board is not valid.', A.vars({ digit: d })); A.step('Not valid.', A.text('Result', false, 'bad')); return; } } A.step('All 27 groups are fine.', A.text('Result', true, 'ok'));
}
const good = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'];
A.scenario('Valid board', '30 digits', () => run(good));
A.scenario('Digit twice in a box', 'second row 6.5195...', () => run([good[0], '6.5195...', ...good.slice(2)]));
""",
        ),
        dict(
            name='Seen sets in one pass',
            idea='One pass over the cells, remembering each digit per row, per column and per 3×3 box.',
            approach=r"""
**Boolean tables.** Keep `rows[9][9]`, `cols[9][9]` and `boxes[9][9]`. For each digit `d` at `(r, c)`, the box index is
`(r / 3) * 3 + c / 3`. If any of the three tables already marks `d`, the board is invalid; otherwise mark it.

* Time: **O(1)** — the board is always 81 cells.
* Space: **O(1)** — three fixed 9×9 tables.
""",
            code=r"""
class ValidSudoku {
public:
    bool isValidSudoku(const std::vector<std::string>& board) {
        std::vector<std::vector<bool>> rows(9, std::vector<bool>(9));
        std::vector<std::vector<bool>> cols(9, std::vector<bool>(9));
        std::vector<std::vector<bool>> boxes(9, std::vector<bool>(9));
        for (int r = 0; r < 9; ++r) {
            for (int c = 0; c < 9; ++c) {
                char ch = board[r][c];
                if (ch == '.') continue;
                int d = ch - '1', b = (r / 3) * 3 + c / 3;
                if (rows[r][d] || cols[c][d] || boxes[b][d]) return false;
                rows[r][d] = cols[c][d] = boxes[b][d] = true;
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(rowsStr, title) {
  const g = rowsStr.map(r => [...r].map(c => (c === '.' ? '' : c)));
  const R = Array.from({ length: 9 }, () => new Set()), C = Array.from({ length: 9 }, () => new Set()), B = Array.from({ length: 9 }, () => new Set());
  const hl = [];
  A.step('Visit every filled cell once. Each digit must be new in its row, its column and its 3×3 box.', A.grid('board', g));
  for (let r = 0; r < 9; r++) for (let c = 0; c < 9; c++) {
    const d = g[r][c]; if (!d) continue;
    const b = Math.floor(r / 3) * 3 + Math.floor(c / 3);
    const where = R[r].has(d) ? 'row ' + r : C[c].has(d) ? 'column ' + c : B[b].has(d) ? 'box ' + b : '';
    if (where) {
      const clash = [];
      for (let x = 0; x < 9; x++) for (let y = 0; y < 9; y++) if (g[x][y] === d && ((where.startsWith('row') && x === r) || (where.startsWith('col') && y === c) || (where.startsWith('box') && Math.floor(x / 3) * 3 + Math.floor(y / 3) === b))) clash.push([`${x},${y}`, 'bad']);
      A.step(`Digit ${d} at (${r}, ${c}) already appears in ${where}. The board is invalid.`, A.grid('board', g, { hl: hl.concat(clash) }), A.text('Result', 'false', 'bad'));
      return;
    }
    R[r].add(d); C[c].add(d); B[b].add(d); hl.push([`${r},${c}`, 'ok']);
    if (hl.length % 6 === 1 || hl.length < 4) A.step(`Digit ${d} at (${r}, ${c}) is new in row ${r}, column ${c} and box ${b}.`, A.grid('board', g, { hl: hl.slice(0, -1).concat([[`${r},${c}`, 'cur']]) }), A.vars({ checked: hl.length }));
  }
  A.step('Every digit was unique in its row, column and box. The board is valid.', A.grid('board', g, { hl }), A.text('Result', 'true', 'ok'));
}
const VALID = ['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'];
A.scenario('Valid board', 'the classic example', () => run(VALID));
A.scenario('Duplicate in a box', 'row 1 = "6.5195..."', () => run(['53..7....', '6.5195...'].concat(VALID.slice(2))));
""",
        ),
    ],
)
