"""79. Word Search"""

PROBLEM = dict(
    num=79,
    slug='word-search',
    title='Word Search',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given an `m × n` grid of letters and a `word`, return `true` if the word can be traced through **adjacent** cells (horizontally or
vertically), using each cell at most once.

**Example**
```
Input:  board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
        word = "ABCCED" → true,  "SEE" → true,  "ABCB" → false
```

**Constraints**
* `1 <= m, n <= 6`; `1 <= word.length <= 15`
""",
    test=r"""
static WordSearch solution;

static std::vector<std::string> board() { return {{'A', 'B', 'C', 'E'}, {'S', 'F', 'C', 'S'}, {'A', 'D', 'E', 'E'}}; }

static void searches(const std::string& word, bool expected) { expectEqual(expected, solution.exist(board(), word)); }

TEST(searchesTable) {
    searches("ABCCED", true);
    searches("SEE", true);
    searches("ABCB", false);
    searches("ASADFBCCEESE", true);
}
""",
    versions=[
        dict(
            name='Extend all paths at the same time',
            idea='Keep every path that spells the first letters, and lengthen all of them by one letter.',
            approach=r"""
**Level by level.** The board has at most 36 cells, so the visited cells of a path fit into the bits of a `long long`. Begin with one path for each cell that holds the first letter. For every further letter, continue each path to all fitting unvisited neighbours. If paths are left at the end, the word exists. In contrast to backtracking, all partial paths are stored.

* Time: **O(m · n · 3^L)** — `L` is the length of the word.
* Space: **O(m · n · 3^L)** — all paths of one length.
""",
            code=r"""
class WordSearch {
    struct Path {
        int cell;
        long long visited;
    };

public:
    bool exist(const std::vector<std::string>& board, const std::string& word) {
        int m = std::ssize(board), n = std::ssize(board[0]);
        std::vector<Path> paths;
        for (int i = 0; i < m * n; ++i)
            if (board[i / n][i % n] == word[0]) paths.push_back(Path{i, 1LL << i});
        for (int k = 1; k < std::ssize(word); ++k) {
            std::vector<Path> longer;
            for (const Path& p : paths) {
                for (int d = 0; d < 4; ++d) {
                    int r = p.cell / n + (d - 1) % 2, c = p.cell % n + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || board[r][c] != word[k]) continue;
                    long long bit = 1LL << (r * n + c);
                    if ((p.visited & bit) == 0) longer.push_back(Path{r * n + c, p.visited | bit});
                }
            }
            paths = std::move(longer);
        }
        return !paths.empty();
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(B, w) {
  B = B.map(r => [...r]); let P = []; B.forEach((r, i) => r.forEach((c, j) => { if (c === w[0]) P.push([`${i},${j}`]); })); const V = () => { const h = {}; P.forEach(p => { p.forEach(k => (h[k] = 'sel')); }); P.forEach(p => (h[p.at(-1)] = 'cur')); return A.grid('board', B, { hl: h }); }; A.step(`Search ${w}.`, A.grid('board', B)); A.step(`${P.length} path${P.length === 1 ? '' : 's'} for ${w[0]}.`, V(), A.vars({ paths: P.length })); for (let k = 1; k < w.length; k++) { const N = []; for (const p of P) { const [r, c] = p.at(-1).split(',').map(Number); for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (B[a]?.[b] === w[k] && !p.includes(`${a},${b}`)) N.push([...p, `${a},${b}`]); } P = N; A.step(`Letter ${w[k]}: ${P.length} path${P.length === 1 ? '' : 's'} for ${w.slice(0, k + 1)}.`, V(), A.vars({ paths: P.length })); if (!P.length) break; } A.step(P.length ? 'A path spells the whole word.' : 'No path is left.', A.text('Result', !!P.length, P.length ? 'ok' : 'bad'));
}
A.scenario('Found', 'ABCCED', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCCED'));
A.scenario('Cell needed twice', 'ABCB', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCB'));
""",
        ),
        dict(
            name='DFS backtracking',
            idea='DFS from every cell, matching one letter per step and marking cells as used along the current path.',
            approach=r"""
**Backtracking.** Try each cell as the start. `dfs(r, c, i)` fails if out of bounds or the letter differs from `word[i]`; otherwise
mark the cell (`'#'`), try the four neighbours for `i + 1`, then restore the letter.

* Time: **O(m·n·3^L)** — each start explores up to 3 new directions per letter (the cell it came from is used).
* Space: **O(L)** — the recursion depth.
""",
            code=r"""
class WordSearch {
public:
    bool exist(std::vector<std::string> board, const std::string& word) {
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (dfs(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

private:
    bool dfs(std::vector<std::string>& b, int r, int c, const std::string& word, int i) {
        if (i == std::ssize(word)) return true;
        if (r < 0 || c < 0 || r >= std::ssize(b) || c >= std::ssize(b[0]) || b[r][c] != word[i]) return false;
        char ch = b[r][c];
        b[r][c] = '#';
        bool found = dfs(b, r + 1, c, word, i + 1) || dfs(b, r - 1, c, word, i + 1) || dfs(b, r, c + 1, word, i + 1) ||
                     dfs(b, r, c - 1, word, i + 1);
        b[r][c] = ch;
        return found;
    }
};
""",
            trace=r"""
function run(rows, word) {
  const b = rows.map(r => [...r]), m = b.length, n = b[0].length, path = [];
  let found = false;
  const view = (msg, extra = []) => A.step(msg, A.grid('board', rows.map(r => [...r]), { hl: path.map(([x, y], k) => [`${x},${y}`, k === path.length - 1 ? 'cur' : 'ok']).concat(extra) }), A.chars('word', word, { hl: [...word].map((_, k) => [k, k < path.length ? 'ok' : '']) }));
  const dfs = (x, y, i) => {
    if (i === word.length) return true;
    if (x < 0 || y < 0 || x >= m || y >= n || b[x][y] !== word[i]) return false;
    const ch = b[x][y]; b[x][y] = '#'; path.push([x, y]);
    view(`'${ch}' at (${x},${y}) matches letter ${i + 1}. Look at its neighbours for '${word[i + 1] || ''}'.`);
    const ok = dfs(x + 1, y, i + 1) || dfs(x - 1, y, i + 1) || dfs(x, y + 1, i + 1) || dfs(x, y - 1, i + 1);
    if (!ok) { path.pop(); view(`No neighbour continues the word. Backtrack from (${x},${y}) and unmark it.`, [[`${x},${y}`, 'bad']]); }
    b[x][y] = ch; return ok;
  };
  for (let r = 0; r < m && !found; r++) for (let c = 0; c < n && !found; c++) if (b[r][c] === word[0]) found = dfs(r, c, 0);
  view(found ? `"${word}" was traced through adjacent cells.` : `"${word}" cannot be traced.`);
  A.step(found ? 'Found.' : 'Not found.', A.text('Result', String(found), found ? 'ok' : 'bad'));
}
A.scenario('Found', 'word = "ABCCED"', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCCED'));
A.scenario('Cell reuse needed', 'word = "ABCB"', () => run(['ABCE', 'SFCS', 'ADEE'], 'ABCB'));
""",
        ),
    ],
)
