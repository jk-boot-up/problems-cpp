"""37. Sudoku Solver"""

PROBLEM = dict(
    num=37,
    slug='sudoku-solver',
    title='Sudoku Solver',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Fill the empty cells (`'.'`) of a 9×9 Sudoku so that every row, column and 3×3 box contains `1-9` exactly once. The input has exactly
one solution; modify `board` in place.

**Constraints**
* `board` is 9×9; the puzzle has exactly one solution.
""",
    test=r"""
TEST(classic) {
    std::vector<std::string> in = {"53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
                                   "7...2...6", ".6....28.", "...419..5", "....8..79"};
    std::vector<std::string> out = {"534678912", "672195348", "198342567", "859761423", "426853791",
                                    "713924856", "961537284", "287419635", "345286179"};
    std::vector<std::string> board = in;
    SudokuSolver().solveSudoku(board);
    for (int i = 0; i < 9; ++i) expectEqual(out[i], board[i]);
}
""",
    versions=[
        dict(
            name='Try the next empty cell',
            idea='Fill the empty cells in order and scan row, column and box for every digit.',
            approach=r"""
**Plain backtracking.** For each candidate, compare the 27 cells of its three groups. If no digit fits, go back to the previous cell. Nothing is remembered between the tests.

* Time: **O(9^E · 27)** — `E` is the number of empty cells; in practice, conflicts cut off most branches.
* Space: **O(E)** — recursion depth.
""",
            code=r"""
class SudokuSolver {
public:
    void solveSudoku(std::vector<std::string>& board) { solve(board, 0); }

private:
    bool solve(std::vector<std::string>& board, int cell) {
        if (cell == 81) return true;
        int r = cell / 9, c = cell % 9;
        if (board[r][c] != '.') return solve(board, cell + 1);
        for (char digit = '1'; digit <= '9'; ++digit) {
            if (!fits(board, r, c, digit)) continue;
            board[r][c] = digit;
            if (solve(board, cell + 1)) return true;
            board[r][c] = '.';
        }
        return false;
    }

    bool fits(const std::vector<std::string>& board, int r, int c, char digit) {
        for (int k = 0; k < 9; ++k) {
            if (board[r][k] == digit || board[k][c] == digit) return false;
            if (board[r / 3 * 3 + k / 3][c / 3 * 3 + k % 3] == digit) return false;
        }
        return true;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(B, max) {
  const G = B.map(r => [...r]); let n = 0, back = 0; const show = () => n <= max; const fit = (r, c, d) => { for (let k = 0; k < 9; k++) if (G[r][k] === d || G[k][c] === d || G[Math.floor(r / 3) * 3 + Math.floor(k / 3)][Math.floor(c / 3) * 3 + k % 3] === d) return false; return true; }; A.step('Fill the empty cells from the top left.', A.grid('board', G)); const f = p => { if (p === 81) return true; const r = Math.floor(p / 9), c = p % 9; if (G[r][c] !== '.') return f(p + 1); for (let d = 1; d <= 9; d++) { if (!fit(r, c, String(d))) continue; G[r][c] = String(d); n++; if (show()) A.step(`Row ${r}, column ${c}: ${d} fits.`, A.grid('board', G, { hl: { [`${r},${c}`]: 'ok' } }), A.vars({ placed: n, 'steps back': back })); if (f(p + 1)) return true; G[r][c] = '.'; back++; if (show()) A.step(`Take ${d} back.`, A.grid('board', G, { hl: { [`${r},${c}`]: 'bad' } }), A.vars({ placed: n, 'steps back': back })); } return false; }; f(0); A.step(`Skip ahead: after ${n} attempts and ${back} steps back, the board is full.`, A.grid('board', G), A.vars({ placed: n, 'steps back': back })); A.step('Solved.', A.grid('Result', G));
}
A.scenario('Classic puzzle', '30 given digits', () => run(['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79'], 24));
""",
        ),
        dict(
            name='Backtracking with bitmasks',
            idea='Fill empty cells one by one with digits allowed by row, column and box masks; undo on dead ends.',
            approach=r"""
**Backtracking + bitmasks.** Keep a 9-bit mask of used digits per row, column and box. Collect the empty cells; `solve(k)` tries each
digit free in all three masks for cell `k`, recurses, and undoes on failure.

* Time: **O(9^E)** — E empty cells in the worst case (much faster in practice thanks to pruning).
* Space: **O(E)** — the recursion depth.
""",
            code=r"""
class SudokuSolver {
    std::vector<int> rows = std::vector<int>(9);
    std::vector<int> cols = std::vector<int>(9);
    std::vector<int> boxes = std::vector<int>(9);
    std::vector<std::vector<int>> empty;

public:
    void solveSudoku(std::vector<std::string>& board) {
        for (int r = 0; r < 9; ++r) {
            for (int c = 0; c < 9; ++c) {
                if (board[r][c] == '.') empty.push_back({r, c});
                else toggle(r, c, board[r][c] - '1');
            }
        }
        solve(board, 0);
    }

private:
    bool solve(std::vector<std::string>& board, int k) {
        if (k == std::ssize(empty)) return true;
        int r = empty[k][0], c = empty[k][1];
        int used = rows[r] | cols[c] | boxes[(r / 3) * 3 + c / 3];
        for (int d = 0; d < 9; ++d) {
            if (((used >> d) & 1) == 1) continue;
            toggle(r, c, d);
            board[r][c] = static_cast<char>('1' + d);
            if (solve(board, k + 1)) return true;
            toggle(r, c, d);
        }
        board[r][c] = '.';
        return false;
    }

    void toggle(int r, int c, int d) {
        rows[r] ^= 1 << d;
        cols[c] ^= 1 << d;
        boxes[(r / 3) * 3 + c / 3] ^= 1 << d;
    }
};
""",
            trace=r"""
function run(rows) {
  const b = rows.map(r => [...r].map(c => (c === '.' ? '' : c))), given = b.map(r => r.map(Boolean)), empty = [];
  b.forEach((r, i) => r.forEach((v, j) => !v && empty.push([i, j])));
  const ok = (r, c, d) => { for (let k = 0; k < 9; k++) if (b[r][k] === d || b[k][c] === d) return false; const br = r - r % 3, bc = c - c % 3; for (let x = 0; x < 3; x++) for (let y = 0; y < 3; y++) if (b[br + x][bc + y] === d) return false; return true; };
  let steps = 0;
  const hl = cur => b.flatMap((r, i) => r.map((v, j) => [`${i},${j}`, i === cur[0] && j === cur[1] ? 'cur' : given[i][j] ? 'dim' : v ? 'ok' : '']));
  A.step(`Grey digits are given. Fill the ${empty.length} empty cells one by one; when a cell has no legal digit, back up.`, A.grid('board', b, { hl: hl([-1, -1]) }));
  (function solve(k) {
    if (k === empty.length) return true;
    const [r, c] = empty[k];
    for (let d = 1; d <= 9; d++) { const s = String(d); if (!ok(r, c, s)) continue; b[r][c] = s; steps++; if (steps <= 12 || k === empty.length - 1) A.step(`Cell (${r},${c}): ${s} is allowed by its row, column and box.`, A.grid('board', b, { hl: hl([r, c]) })); if (solve(k + 1)) return true; b[r][c] = ''; }
    if (steps <= 12) A.step(`Cell (${r},${c}) has no legal digit left: back up.`, A.grid('board', b, { hl: hl([r, c]).concat([[`${r},${c}`, 'bad']]) }));
    return false;
  })(0);
  A.step(`Solved after ${steps} placements.`, A.grid('board', b, { hl: hl([-1, -1]) }));
}
A.scenario('Classic puzzle', 'the classic board from LeetCode', () => run(['53..7....', '6..195...', '.98....6.', '8...6...3', '4..8.3..1', '7...2...6', '.6....28.', '...419..5', '....8..79']));
""",
        ),
    ],
)
