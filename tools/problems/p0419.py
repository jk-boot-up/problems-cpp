"""419. Battleships in a Board"""

PROBLEM = dict(
    num=419,
    slug='battleships-in-a-board',
    title='Battleships in a Board',
    diff='Medium',
    topic='Matrix',
    spec=r"""
A board of `'X'` (ship) and `'.'` (water) holds straight horizontal or vertical ships, never touching each other. Count the ships in one
pass, using O(1) extra memory and without modifying the board.

**Example**
```
X . . X
. . . X    → 2
. . . X
```

**Constraints**
* `1 <= m, n <= 200`
""",
    test=r"""
static BattleshipsInBoard solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) {
    std::vector<std::string> b(rows.size());
    for (int i = 0; i < std::ssize(rows); ++i) b[i] = rows[i];
    return b;
}

TEST(examples) {
    expectEqual(2, solution.countBattleships(board({"X..X", "...X", "...X"})));
    expectEqual(0, solution.countBattleships(board({"."})));
    expectEqual(3, solution.countBattleships(board({"XX.X", "...X", "X..."})));
}
""",
    versions=[
        dict(
            name='Sink each ship',
            idea='Find a ship, count it and mark all of its cells.',
            approach=r"""
**Flood fill.** This also works for ships of any shape. Here, it needs more than necessary: a copy of the marks and a visit of every ship cell from its neighbours.

* Time: **O(m · n)** — each cell is marked at most once.
* Space: **O(m · n)** — the marks.
""",
            code=r"""
class BattleshipsInBoard {
public:
    int countBattleships(const std::vector<std::string>& board) {
        std::vector<std::vector<bool>> seen(board.size(), std::vector<bool>(board[0].size()));
        int ships = 0;
        for (int r = 0; r < std::ssize(board); ++r)
            for (int c = 0; c < std::ssize(board[0]); ++c)
                if (mark(board, seen, r, c)) ++ships;
        return ships;
    }

private:
    bool mark(const std::vector<std::string>& board, std::vector<std::vector<bool>>& seen, int r, int c) {
        if (r < 0 || c < 0 || r == std::ssize(board) || c == std::ssize(board[0]) || seen[r][c] || board[r][c] == '.')
            return false;
        seen[r][c] = true;
        mark(board, seen, r + 1, c);
        mark(board, seen, r - 1, c);
        mark(board, seen, r, c + 1);
        mark(board, seen, r, c - 1);
        return true;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(B) {
  const G = B.map(r => [...r]), S = {}; let k = 0; A.step('Search ship cells that are not marked.', A.grid('board', G)); const f = (r, c, L) => { if (G[r]?.[c] !== 'X' || S[`${r},${c}`]) return; S[`${r},${c}`] = 'sel'; L.push(`${r},${c}`); f(r + 1, c, L); f(r - 1, c, L); f(r, c + 1, L); f(r, c - 1, L); }; G.forEach((q, r) => q.forEach((x, c) => { if (x !== 'X') return; if (S[`${r},${c}`]) { A.step(`(${r}, ${c}) is already marked.`, A.grid('board', G, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.vars({ ships: k })); return; } const L = []; f(r, c, L); k++; A.step(`New ship at (${r}, ${c}) with ${L.length} cell${L.length > 1 ? 's' : ''}.`, A.grid('board', G, { hl: { ...S, ...Object.fromEntries(L.map(p => [p, 'ok'])) } }), A.vars({ ships: k })); })); A.step(`${k}.`, A.text('Result', k, 'ok'));
}
A.scenario('Two ships', '3 × 4 board', () => run(['X..X', '...X', '...X']));
A.scenario('Three ships', '3 × 4 board', () => run(['XX.X', '...X', 'X...']));
""",
        ),
        dict(
            name='Count ship heads',
            idea='Count only the top-left cell of each ship: an X with no X above it and no X to its left.',
            approach=r"""
**Heads only.** Every ship has exactly one cell with no ship cell directly above it or directly to its left: its top-left end. Count
those cells.

* Time: **O(mn)** — each cell looks only at its upper and left neighbour.
* Space: **O(1)**.
""",
            code=r"""
class BattleshipsInBoard {
public:
    int countBattleships(const std::vector<std::string>& board) {
        int count = 0;
        for (int r = 0; r < std::ssize(board); ++r)
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (board[r][c] != 'X') continue;
                if (r > 0 && board[r - 1][c] == 'X') continue;
                if (c > 0 && board[r][c - 1] == 'X') continue;
                ++count;
            }
        return count;
    }
};
""",
            trace=r"""
function run(rows) {
  const g = rows.map(r => [...r]), hl = {}; let count = 0;
  A.step('Scan row by row. A ship is counted at its top-left cell only.', A.grid('board', g));
  for (let r = 0; r < g.length; r++) for (let c = 0; c < g[0].length; c++) {
    if (g[r][c] !== 'X') continue;
    const up = r > 0 && g[r - 1][c] === 'X', left = c > 0 && g[r][c - 1] === 'X';
    if (up || left) { hl[`${r},${c}`] = 'dim'; A.step(`(${r},${c}) continues the ship ${up ? 'above' : 'to the left'}. Not a new ship.`, A.grid('board', g, { hl }), A.vars({ ships: count })); }
    else { count++; hl[`${r},${c}`] = 'ok'; A.step(`(${r},${c}) has no ship cell above or to its left: ship #${count} starts here.`, A.grid('board', g, { hl }), A.vars({ ships: count })); }
  }
  A.step(`${count} ships.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '3 × 4 board', () => run(['X..X', '...X', '...X']));
""",
        ),
    ],
)
