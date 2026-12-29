"""289. Game of Life"""

PROBLEM = dict(
    num=289,
    slug='game-of-life',
    title='Game of Life',
    diff='Medium',
    topic='Matrix',
    spec=r"""
The board is an `m × n` grid of cells, each live (`1`) or dead (`0`). Each cell looks at its 8 neighbours and, **all at the
same time**:
1. a live cell with fewer than 2 live neighbours dies;
2. a live cell with 2 or 3 live neighbours lives on;
3. a live cell with more than 3 live neighbours dies;
4. a dead cell with exactly 3 live neighbours becomes live.

Update `board` in place to the next state.

**Example**
```
Input:  [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
Output: [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
```

**Constraints**
* `1 <= m, n <= 25`

**Follow-up:** solve it in place.
""",
    test=r"""
static GameOfLife solution;

TEST(glider) {
    std::vector<std::vector<int>> b = {{0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {0, 0, 0}};
    solution.gameOfLife(b);
    expectEqual({{0, 0, 0}, {1, 0, 1}, {0, 1, 1}, {0, 1, 0}}, b);
}

TEST(block) {
    std::vector<std::vector<int>> b = {{1, 1}, {1, 0}};
    solution.gameOfLife(b);
    expectEqual({{1, 1}, {1, 1}}, b);
}

TEST(blinker) {
    std::vector<std::vector<int>> b = {{0, 0, 0}, {1, 1, 1}, {0, 0, 0}};
    solution.gameOfLife(b);
    expectEqual({{0, 1, 0}, {0, 1, 0}, {0, 1, 0}}, b);
}
""",
    versions=[
        dict(
            name='Copy of the board',
            idea='Read neighbours from an untouched copy and write the new states into the board.',
            approach=r"""
**Snapshot.** Copy the board; count neighbours in the copy and write each cell's next state into the original.

* Time: **O(m·n)** — 8 neighbour checks per cell.
* Space: **O(m·n)** — the copy.
""",
            code=r"""
class GameOfLife {
public:
    void gameOfLife(std::vector<std::vector<int>>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<std::vector<int>> old(m);
        for (int i = 0; i < m; ++i) old[i] = board[i];
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                int live = 0;
                for (int di = -1; di <= 1; ++di) {
                    for (int dj = -1; dj <= 1; ++dj) {
                        if ((di != 0 || dj != 0) && i + di >= 0 && i + di < m && j + dj >= 0 && j + dj < n) {
                            live += old[i + di][j + dj];
                        }
                    }
                }
                board[i][j] = (live == 3 || (live == 2 && old[i][j] == 1)) ? 1 : 0;
            }
        }
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(b) {
  const old = b.map(r => r.slice()), m = b.length, n = b[0].length;
  const g = (x, i, j) => x.flatMap((r, a) => r.map((v, c) => [`${a},${c}`, a === i && c === j ? 'cur' : v ? 'ok' : '']));
  A.step('Keep a snapshot of the current generation; write the next generation into the board.', A.grid('snapshot', old, { hl: g(old, -1, -1) }), A.grid('board', b, { hl: g(b, -1, -1) }));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    let live = 0;
    for (let di = -1; di <= 1; di++) for (let dj = -1; dj <= 1; dj++) if ((di || dj) && old[i + di] && old[i + di][j + dj] !== undefined) live += old[i + di][j + dj];
    b[i][j] = live === 3 || (live === 2 && old[i][j]) ? 1 : 0;
    A.step(`(${i},${j}) has ${live} live neighbours in the snapshot, so it becomes ${b[i][j] ? 'alive' : 'dead'}.`, A.grid('snapshot', old, { hl: g(old, i, j) }), A.grid('board', b, { hl: g(b, i, j) }));
  }
  A.step('Done. The snapshot cost O(m·n) extra space.', A.grid('board', b, { hl: g(b, -1, -1) }));
}
A.scenario('Blinker', 'board = [[0,0,0],[1,1,1],[0,0,0]]', () => run([[0, 0, 0], [1, 1, 1], [0, 0, 0]]));
""",
        ),
        dict(
            name='In-place two-bit states',
            idea='Update in place by encoding both the old and new state in each cell (bit 0 = now, bit 1 = next).',
            approach=r"""
**Two bits per cell.** Bit 0 is the current state, bit 1 the next state. Count live neighbours using `cell & 1`, so cells
already updated still report their old state. Set bit 1 when the cell lives next round. Finally shift every cell right by one.

* Time: **O(m·n)** — 8 neighbour checks per cell.
* Space: **O(1)** — the board stores both generations.
""",
            code=r"""
class GameOfLife {
public:
    void gameOfLife(std::vector<std::vector<int>>& board) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                int live = 0;
                for (int di = -1; di <= 1; ++di) {
                    for (int dj = -1; dj <= 1; ++dj) {
                        if ((di != 0 || dj != 0) && i + di >= 0 && i + di < m && j + dj >= 0 && j + dj < n) {
                            live += board[i + di][j + dj] & 1;
                        }
                    }
                }
                if (live == 3 || (live == 2 && (board[i][j] & 1) == 1)) {
                    board[i][j] |= 2;
                }
            }
        }
        for (std::vector<int>& row : board) {
            for (int j = 0; j < n; ++j) row[j] >>= 1;
        }
    }
};
""",
            trace=r"""
function run(b) {
  const m = b.length, n = b[0].length;
  const view = (i, j) => A.grid('board (bit1 = next, bit0 = now)', b.map(r => r.map(v => ['0', '1', '2', '3'][v])), { hl: b.flatMap((r, x) => r.map((v, y) => [`${x},${y}`, x === i && y === j ? 'cur' : v & 1 ? 'ok' : v & 2 ? 'sel' : ''])) });
  A.step('Green cells are alive. Each cell stores two bits: bit 0 is now, bit 1 is the next state. Neighbours are counted with bit 0 only.', view(-1, -1));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    let live = 0;
    for (let di = -1; di <= 1; di++) for (let dj = -1; dj <= 1; dj++) if ((di || dj) && b[i + di] && b[i + di][j + dj] !== undefined) live += b[i + di][j + dj] & 1;
    const alive = b[i][j] & 1, next = live === 3 || (live === 2 && alive);
    if (next) b[i][j] |= 2;
    A.step(`(${i},${j}) is ${alive ? 'alive' : 'dead'} with ${live} live neighbour${live === 1 ? '' : 's'}, so next round it is ${next ? 'alive' : 'dead'}${next ? '. Set bit 1' : ''}.`, view(i, j));
  }
  b.forEach(r => r.forEach((v, j) => (r[j] = v >> 1)));
  A.step('Shift every cell right by one bit: the next state becomes the current state.', A.grid('board', b, { hl: b.flatMap((r, x) => r.map((v, y) => [`${x},${y}`, v ? 'ok' : ''])) }));
}
A.scenario('Blinker', 'board = [[0,0,0],[1,1,1],[0,0,0]]', () => run([[0, 0, 0], [1, 1, 1], [0, 0, 0]]));
A.scenario('Glider', 'board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]', () => run([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]));
""",
        ),
    ],
)
