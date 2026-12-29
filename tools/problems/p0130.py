"""130. Surrounded Regions"""

PROBLEM = dict(
    num=130,
    slug='surrounded-regions',
    title='Surrounded Regions',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Given an `m × n` board of `'X'` and `'O'`, capture every region of `'O'` that is **completely surrounded** by `'X'` (connected
horizontally or vertically) by flipping it to `'X'`. Regions touching the border are not surrounded.

**Example**
```
Input:          Output:
X X X X         X X X X
X O O X         X X X X
X X O X         X X X X
X O X X         X O X X
```

**Constraints**
* `1 <= m, n <= 200`
""",
    test=r"""
static SurroundedRegions solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

TEST(example) {
    std::vector<std::string> b = board({"XXXX", "XOOX", "XXOX", "XOXX"});
    solution.solve(b);
    expectEqual(board({"XXXX", "XXXX", "XXXX", "XOXX"}), b);
}

TEST(borderConnected) {
    std::vector<std::string> b = board({"OOO", "OXO", "OOO"});
    solution.solve(b);
    expectEqual(board({"OOO", "OXO", "OOO"}), b);
}

TEST(single) {
    std::vector<std::string> b = board({"X"});
    solution.solve(b);
    expectEqual(board({"X"}), b);
}
""",
    versions=[
        dict(
            name='Test each region',
            idea='Collect a region completely, and capture it if it never touched the border.',
            approach=r"""
**One search per region.** A breadth-first search collects the cells of a region and notes whether one of them is on the border. The decision is possible only after the whole region is known. Marks avoid a second visit.

* Time: **O(m · n)** — each cell is collected at most once.
* Space: **O(m · n)** — marks and one region.
""",
            code=r"""
class SurroundedRegions {
public:
    void solve(std::vector<std::string>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (board[r][c] == 'O' && !seen[r][c]) check(board, seen, r, c);
    }

private:
    void check(std::vector<std::string>& board, std::vector<std::vector<bool>>& seen, int startRow, int startColumn) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<std::vector<int>> region{{startRow, startColumn}};
        seen[startRow][startColumn] = true;
        bool border = false;
        for (int i = 0; i < std::ssize(region); ++i) {
            int r = region[i][0], c = region[i][1];
            if (r == 0 || c == 0 || r == m - 1 || c == n - 1) border = true;
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int a = r + d[0], b = c + d[1];
                if (a < 0 || b < 0 || a == m || b == n || board[a][b] != 'O' || seen[a][b]) continue;
                seen[a][b] = true;
                region.push_back({a, b});
            }
        }
        if (!border)
            for (const std::vector<int>& cell : region) board[cell[0]][cell[1]] = 'X';
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(B) {
  const G = B.map(r => [...r]), m = G.length, n = G[0].length, S = {}; A.step('Collect each region of O.', A.grid('board', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { if (G[r][c] !== 'O' || S[`${r},${c}`]) continue; const R = [[r, c]]; S[`${r},${c}`] = 1; let e = false; for (let i = 0; i < R.length; i++) { const [x, y] = R[i], b = !x || !y || x === m - 1 || y === n - 1; if (b) e = true; for (const [p, q] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) if (G[p]?.[q] === 'O' && !S[`${p},${q}`]) { S[`${p},${q}`] = 1; R.push([p, q]); } A.step(`Collect (${x}, ${y})${b ? ': it is on the border' : ''}.`, A.grid('board', G, { hl: { ...Object.fromEntries(R.map(k => [k.join(','), 'sel'])), [`${x},${y}`]: b ? 'alt' : 'cur' } }), A.vars({ 'touches the border': e })); } const H = Object.fromEntries(R.map(k => [k.join(','), e ? 'ok' : 'bad'])); if (!e) R.forEach(([x, y]) => (G[x][y] = 'X')); A.step(e ? 'The region touches the border and stays.' : 'The region is surrounded: capture it.', A.grid('board', G, { hl: H })); } A.step('All regions are decided.', A.grid('Result', G));
}
A.scenario('One region is captured', '4 × 4 board', () => run(['XXXX', 'XOOX', 'XXOX', 'XOXX']));
A.scenario('Region with an exit', '4 × 5 board', () => run(['XXXXX', 'XOOXX', 'XXOOO', 'XOXXX']));
""",
        ),
        dict(
            name='Flood fill from the border',
            idea='Only O regions touching the border survive; mark them from the border, then flip everything else.',
            approach=r"""
**Think in reverse.** Flood fill from every border `'O'` and mark its region as safe (`'#'`). Then scan: remaining `'O'` cells are
surrounded, so flip them to `'X'`; turn `'#'` back into `'O'`.

* Time: **O(m·n)** — each cell is visited a constant number of times.
* Space: **O(m·n)** — the flood-fill stack in the worst case.
""",
            code=r"""
class SurroundedRegions {
public:
    void solve(std::vector<std::string>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::stack<std::vector<int>> stack;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && board[r][c] == 'O') {
                    board[r][c] = '#';
                    stack.push({r, c});
                }
            }
        }
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> cell = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int nr = cell[0] + d[0], nc = cell[1] + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && board[nr][nc] == 'O') {
                    board[nr][nc] = '#';
                    stack.push({nr, nc});
                }
            }
        }
        for (std::string& row : board) {
            for (int c = 0; c < n; ++c) {
                row[c] = row[c] == '#' ? 'O' : 'X';
            }
        }
    }
};
""",
            trace=r"""
function run(rows) {
  const b = rows.map(r => [...r]), m = b.length, n = b[0].length;
  const view = (msg, extra = {}) => A.step(msg, A.grid('board', b, { hl: b.flatMap((r, i) => r.map((ch, j) => [`${i},${j}`, extra[`${i},${j}`] || (ch === '#' ? 'ok' : ch === 'O' ? 'sel' : 'dim')])) }));
  view('O regions that touch the border can never be surrounded. Start from the border.');
  const st = [];
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if ((r === 0 || c === 0 || r === m - 1 || c === n - 1) && b[r][c] === 'O') { b[r][c] = '#'; st.push([r, c]); }
  view(`Mark the ${st.length} border O cell${st.length === 1 ? '' : 's'} as safe (#).`);
  while (st.length) { const [x, y] = st.pop(); for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + dx, c = y + dy; if (a >= 0 && a < m && c >= 0 && c < n && b[a][c] === 'O') { b[a][c] = '#'; st.push([a, c]); view(`(${a},${c}) connects to a safe cell, so it is safe too.`, { [`${a},${c}`]: 'cur' }); } } }
  const flipped = {};
  b.forEach((r, i) => r.forEach((ch, j) => { if (ch === 'O') flipped[`${i},${j}`] = 'bad'; }));
  view('Any O still unmarked is surrounded by X.', flipped);
  b.forEach(r => r.forEach((ch, j) => (r[j] = ch === '#' ? 'O' : 'X')));
  view('Flip surrounded O cells to X and restore the safe ones to O.');
}
A.scenario('Classic', '4 × 4 board', () => run(['XXXX', 'XOOX', 'XXOX', 'XOXX']));
A.scenario('Region reaching the border', '5 × 5 board', () => run(['XXXXX', 'XOOXX', 'XXOXX', 'XXOOO', 'XOXXX']));
""",
        ),
    ],
)
