"""1275. Find Winner on a Tic Tac Toe Game"""

PROBLEM = dict(
    num=1275,
    slug='find-winner-on-a-tic-tac-toe-game',
    title='Find Winner on a Tic Tac Toe Game',
    diff='Easy',
    topic='Matrix',
    spec=r"""
`moves` lists the moves of a tic-tac-toe game, starting with A. Return `"A"` or `"B"` if that player has won, `"Draw"` if the board is full, and `"Pending"` otherwise.

**Example**
```
[[0,0],[2,0],[1,1],[2,1],[2,2]]       → "A"
[[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]] → "B"
```

**Constraints**
* `1 <= moves.length <= 9`, moves are valid
""",
    test=r"""
static TicTacToeWinner solution;

TEST(examples) {
    expectEqual("A", solution.tictactoe({{0, 0}, {2, 0}, {1, 1}, {2, 1}, {2, 2}}));
    expectEqual("B", solution.tictactoe({{0, 0}, {1, 1}, {0, 1}, {0, 2}, {1, 0}, {2, 0}}));
    expectEqual("Draw", solution.tictactoe({{0, 0}, {1, 1}, {2, 0}, {1, 0}, {1, 2}, {2, 1}, {0, 1}, {0, 2}, {2, 2}}));
    expectEqual("Pending", solution.tictactoe({{0, 0}, {1, 1}}));
}
""",
    versions=[
        dict(
            name='Play and check all lines',
            idea='Fill the board, then test the eight lines.',
            approach=r"""
**Finished board.** The moves are valid, so at most one player has a full line. Fill in all marks and compare the three cells of each line.

* Time: **O(m)** — the moves and eight lines.
* Space: **O(1)** — the board.
""",
            code=r"""
class TicTacToeWinner {
public:
    std::string tictactoe(const std::vector<std::vector<int>>& moves) {
        std::string board = "         ";
        for (int i = 0; i < std::ssize(moves); ++i) board[3 * moves[i][0] + moves[i][1]] = i % 2 == 0 ? 'A' : 'B';
        std::vector<std::vector<int>> lines = {{0, 1, 2}, {3, 4, 5}, {6, 7, 8}, {0, 3, 6},
                                               {1, 4, 7}, {2, 5, 8}, {0, 4, 8}, {2, 4, 6}};
        for (const std::vector<int>& l : lines)
            if (board[l[0]] != ' ' && board[l[0]] == board[l[1]] && board[l[1]] == board[l[2]])
                return std::string(1, board[l[0]]);
        return std::ssize(moves) == 9 ? std::string("Draw") : "Pending";
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(M) {
  const b = new Array(9).fill(''); M.forEach(([r, c], i) => (b[3 * r + c] = i % 2 ? 'O' : 'X')); const G = [0, 3, 6].map(i => b.slice(i, i + 3)); A.step('Fill in all moves.', A.grid('board', G)); for (const l of [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]) { const w = b[l[0]] && l.every(i => b[i] === b[l[0]]); A.step(w ? 'Three equal marks!' : 'This line is not complete.', A.grid('board', G, { hl: Object.fromEntries(l.map(i => [`${Math.floor(i / 3)},${i % 3}`, w ? 'ok' : 'cur'])) })); if (w) { const n = b[l[0]] === 'X' ? 'A' : 'B'; A.step(`${n} wins.`, A.text('Result', n, 'ok')); return; } } const s = M.length === 9 ? 'Draw' : 'Pending'; A.step(`No line is complete: ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('A wins on the diagonal', '5 moves', () => run([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]));
""",
        ),
        dict(
            name='Count marks per line',
            idea='Add 1 for A and subtract 1 for B in each row, column and diagonal; 3 marks win.',
            approach=r"""
**Eight counters.** Each move changes one row, one column and maybe the diagonals. As soon as one of them reaches 3 or -3, the player who moved has won.

* Time: **O(m)** — `m` moves, constant work each.
* Space: **O(1)** — eight counters.
""",
            code=r"""
class TicTacToeWinner {
public:
    std::string tictactoe(const std::vector<std::vector<int>>& moves) {
        std::vector<int> rows(3);
        std::vector<int> cols(3);
        int down = 0, up = 0;
        for (int i = 0; i < std::ssize(moves); ++i) {
            int r = moves[i][0], c = moves[i][1], p = i % 2 == 0 ? 1 : -1;
            rows[r] += p;
            cols[c] += p;
            if (r == c) down += p;
            if (r + c == 2) up += p;
            if (rows[r] == 3 * p || cols[c] == 3 * p || down == 3 * p || up == 3 * p)
                return p == 1 ? std::string("A") : "B";
        }
        return std::ssize(moves) == 9 ? std::string("Draw") : "Pending";
    }
};
""",
            trace=r"""
function run(M) {
  const G = [['', '', ''], ['', '', ''], ['', '', '']], R = [0, 0, 0], C = [0, 0, 0]; let d = 0, u = 0; const V = h => [A.grid('board', G, { hl: h }), A.arr('rows', R), A.arr('columns', C), A.vars({ 'diagonal ↘': d, 'diagonal ↗': u })]; A.step('A counts +1, B counts −1.', V({})); for (let i = 0; i < M.length; i++) { const [r, c] = M[i], p = i % 2 ? -1 : 1, n = i % 2 ? 'B' : 'A'; G[r][c] = i % 2 ? 'O' : 'X'; R[r] += p; C[c] += p; if (r === c) d += p; if (r + c === 2) u += p; const w = [R[r], C[c], d, u].includes(3 * p); A.step(`${n} plays (${r}, ${c}).${w ? ` A line reaches ${3 * p}!` : ''}`, V({ [`${r},${c}`]: w ? 'ok' : 'cur' })); if (w) { A.step(`${n} wins.`, A.text('Result', n, 'ok')); return; } } const s = M.length === 9 ? 'Draw' : 'Pending'; A.step(s === 'Draw' ? 'The board is full and nobody has won.' : 'The game can go on.', A.text('Result', s, 'ok'));
}
A.scenario('A wins on the diagonal', '5 moves', () => run([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]]));
A.scenario('Nobody wins', '9 moves', () => run([[0, 0], [1, 1], [2, 0], [1, 0], [1, 2], [2, 1], [0, 1], [0, 2], [2, 2]]));
""",
        ),
    ],
)
