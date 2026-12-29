"""529. Minesweeper"""

PROBLEM = dict(
    num=529,
    slug='minesweeper',
    title='Minesweeper',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
`M` is a hidden mine, `E` a hidden empty cell. Clicking a mine turns it into `X`. Clicking an empty cell shows the number of mines around it (`1`–`8`), or `B` if there are none; in that case all hidden neighbours are revealed in the same way. Return the board after one click.

**Example**
```
EEEEE         B1E1B
EEMEE  click  B1M1B
EEEEE  (3,0)  B111B
EEEEE   →     BBBBB
```

**Constraints**
* `1 <= m, n <= 50`
""",
    test=r"""
static Minesweeper solution;

static void check(const std::string& expected, int r, int c, const std::vector<std::string>& rows) {
    std::vector<std::string> b(rows.size());
    for (int i = 0; i < std::ssize(b); ++i) b[i] = rows[i];
    std::string got;
    for (const std::string& row : solution.updateBoard(b, {r, c})) {
        got += row;
        got += '/';
    }
    expectEqual(expected, got);
}

TEST(examples) {
    check("B1E1B/B1M1B/B111B/BBBBB/", 3, 0, {"EEEEE", "EEMEE", "EEEEE", "EEEEE"});
    check("B1E1B/B1X1B/B111B/BBBBB/", 1, 2, {"B1E1B", "B1M1B", "B111B", "BBBBB"});
    check("2M/ME/", 0, 0, {"EM", "ME"});
}
""",
    versions=[
        dict(
            name='BFS with a queue',
            idea='Reveal in rings around the click, without recursion.',
            approach=r"""
**Queue instead of recursion.** Mark neighbours as `B` when they are queued so that none is added twice. When a cell is taken out, count its mines: with mines it becomes a digit, without mines its hidden neighbours are queued.

* Time: **O(m · n)** — each cell once.
* Space: **O(m · n)** — the queue in the worst case.
""",
            code=r"""
class Minesweeper {
public:
    std::vector<std::string> updateBoard(std::vector<std::string>& board, const std::vector<int>& click) {
        if (board[click[0]][click[1]] == 'M') {
            board[click[0]][click[1]] = 'X';
            return board;
        }
        std::queue<std::vector<int>> queue;
        queue.push(click);
        board[click[0]][click[1]] = 'B';
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            int mines = 0;
            std::vector<std::vector<int>> hidden;
            for (int r = std::max(0, q[0] - 1); r <= std::min(q[0] + 1, static_cast<int>(board.size()) - 1); ++r) {
                for (int c = std::max(0, q[1] - 1); c <= std::min(q[1] + 1, static_cast<int>(board[0].size()) - 1);
                     ++c) {
                    if (board[r][c] == 'M') ++mines;
                    if (board[r][c] == 'E') hidden.push_back({r, c});
                }
            }
            if (mines > 0) board[q[0]][q[1]] = static_cast<char>('0' + mines);
            else
                for (const std::vector<int>& h : hidden) {
                    board[h[0]][h[1]] = 'B';
                    queue.push(h);
                }
        }
        return board;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(B, s) {
  const b = B.map(r => [...r]); let L = [s]; b[s[0]][s[1]] = 'B'; A.step(`Click on (${s.join(', ')}).`, A.grid('board', B.map(r => [...r]), { hl: { [s]: 'cur' } })); for (let d = 0; L.length; d++) { const N = [], hl = {}; for (const [r, c] of L) { let m = 0; const h = []; for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) { if (b[i]?.[j] === 'M') m++; if (b[i]?.[j] === 'E') h.push([i, j]); } hl[`${r},${c}`] = m ? 'alt' : 'ok'; if (m) b[r][c] = String(m); else h.forEach(q => { b[q[0]][q[1]] = 'B'; N.push(q); }); } A.step(`Distance ${d}: ${L.length} cell${L.length > 1 ? 's' : ''} handled, ${N.length} queued.`, A.grid('board', b.map((r, i) => r.map((x, j) => (N.some(q => q[0] === i && q[1] === j) ? '?' : x))), { hl })); L = N; } A.step('The queue is empty.', A.grid('Result', b));
}
A.scenario('Open an area', '4 × 5', () => run(['EEEEE', 'EEMEE', 'EEEEE', 'EEEEE'], [3, 0]));
""",
        ),
        dict(
            name='DFS from the click',
            idea='Reveal a cell; only if there is no mine around it, go on to its eight neighbours.',
            approach=r"""
**Flood fill with a stop rule.** Count the mines in the eight neighbours. If there are any, write the digit and stop there. Otherwise write `B` and continue with every hidden neighbour. Revealed cells are no longer `E`, so nothing is visited twice.

* Time: **O(m · n)** — each cell once, eight neighbours each.
* Space: **O(m · n)** — recursion depth in the worst case.
""",
            code=r"""
class Minesweeper {
public:
    std::vector<std::string> updateBoard(std::vector<std::string>& board, const std::vector<int>& click) {
        int r = click[0], c = click[1];
        if (board[r][c] == 'M') board[r][c] = 'X';
        else reveal(board, r, c);
        return board;
    }

private:
    void reveal(std::vector<std::string>& b, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(b) || c == std::ssize(b[0]) || b[r][c] != 'E') return;
        int mines = 0;
        for (int i = std::max(0, r - 1); i <= std::min(r + 1, static_cast<int>(b.size()) - 1); ++i)
            for (int j = std::max(0, c - 1); j <= std::min(c + 1, static_cast<int>(b[0].size()) - 1); ++j)
                if (b[i][j] == 'M') ++mines;
        if (mines > 0) {
            b[r][c] = static_cast<char>('0' + mines);
            return;
        }
        b[r][c] = 'B';
        for (int i = r - 1; i <= r + 1; ++i)
            for (int j = c - 1; j <= c + 1; ++j) reveal(b, i, j);
    }
};
""",
            trace=r"""
function run(B, [r0, c0]) {
  const b = B.map(r => [...r]); A.step(`Click on (${r0}, ${c0}).`, A.grid('board', b, { hl: { [`${r0},${c0}`]: 'cur' } })); if (b[r0][c0] === 'M') { b[r0][c0] = 'X'; A.step('It is a mine.', A.grid('board', b, { hl: { [`${r0},${c0}`]: 'bad' } })); A.step('Nothing else is revealed.', A.grid('board', b)); A.step('Game over.', A.grid('Result', b)); return; }
  const f = (r, c) => { if (b[r]?.[c] !== 'E') return; let m = 0; for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) if (b[i]?.[j] === 'M') m++; b[r][c] = m ? String(m) : 'B'; A.step(m ? `(${r}, ${c}): ${m} mine${m > 1 ? 's' : ''} nearby. Show the number and stop here.` : `(${r}, ${c}): no mine nearby. Continue with its neighbours.`, A.grid('board', b, { hl: { [`${r},${c}`]: m ? 'alt' : 'ok' } })); if (!m) for (let i = r - 1; i <= r + 1; i++) for (let j = c - 1; j <= c + 1; j++) f(i, j); }; f(r0, c0); A.step('No more cells can be revealed.', A.grid('Result', b));
}
A.scenario('Open an area', '4 × 4', () => run(['EEEE', 'EEME', 'EEEE', 'EEEE'], [3, 0]));
A.scenario('Hit a mine', '3 × 3', () => run(['EEE', 'EME', 'EEE'], [1, 1]));
""",
        ),
    ],
)
