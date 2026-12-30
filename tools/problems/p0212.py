"""212. Word Search II"""

PROBLEM = dict(
    num=212,
    slug='word-search-ii',
    title='Word Search II',
    diff='Hard',
    topic='Trie',
    spec=r"""
Given an `m × n` board of letters and a list of `words`, return all words that can be formed by a path of **adjacent** cells
(horizontally or vertically). A cell may be used at most once per word. Return the words in any order.

**Example**
```
Input:  board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
        words = ["oath","pea","eat","rain"]
Output: ["eat","oath"]
```

**Constraints**
* `1 <= m, n <= 12`; `1 <= words.length <= 3 * 10^4`; `1 <= words[i].length <= 10`
""",
    test=r"""
static WordSearchII solution;

static std::vector<std::string> board(const std::vector<std::string>& rows) { return rows; }

TEST(example) {
    std::vector<std::string> found =
        solution.findWords(board({"oaan", "etae", "ihkr", "iflv"}), {"oath", "pea", "eat", "rain"});
    expectEqual(std::set<std::string>{"oath", "eat"}, asSet(found));
    expectEqual(2, std::ssize(found));
}

TEST(cellUsedOnce) { expectEqual({}, solution.findWords(board({"ab", "cd"}), {"abcb"})); }

TEST(duplicatesReportedOnce) { expectEqual({"aa"}, solution.findWords(board({"aa"}), {"aa"})); }
""",
    versions=[
        dict(
            name='Separate DFS for every word',
            idea='Run the single-word search (Word Search I) for each word independently.',
            approach=r"""
**One search per word.** For each word, try every cell as a start and backtrack along matching letters.

* Time: **O(W·m·n·3^L)** — the board is searched again for every one of the W words.
* Space: **O(L)** — the recursion depth.
""",
            code=r"""
class WordSearchII {
public:
    std::vector<std::string> findWords(std::vector<std::string> board, const std::vector<std::string>& words) {
        std::vector<std::string> found;
        for (const std::string& w : words) {
            if (exists(board, w) && !(std::find(found.begin(), found.end(), w) != found.end())) found.push_back(w);
        }
        return found;
    }

private:
    bool exists(std::vector<std::string>& board, const std::string& word) {
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (dfs(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

    bool dfs(std::vector<std::string>& board, int r, int c, const std::string& word, int i) {
        if (i == std::ssize(word)) return true;
        if (r < 0 || c < 0 || r >= std::ssize(board) || c >= std::ssize(board[0]) || board[r][c] != word[i])
            return false;
        char ch = board[r][c];
        board[r][c] = '#';
        bool ok = dfs(board, r + 1, c, word, i + 1) || dfs(board, r - 1, c, word, i + 1) ||
                  dfs(board, r, c + 1, word, i + 1) || dfs(board, r, c - 1, word, i + 1);
        board[r][c] = ch;
        return ok;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(rows, words) {
  const b = rows.map(r => [...r]), m = b.length, n = b[0].length, found = [];
  for (const w of words) {
    let path = null;
    const dfs = (x, y, i, p) => { if (i === w.length) { path = p.slice(); return true; } if (x < 0 || y < 0 || x >= m || y >= n || b[x][y] !== w[i]) return false; const ch = b[x][y]; b[x][y] = '#'; p.push([x, y]); const ok = dfs(x + 1, y, i + 1, p) || dfs(x - 1, y, i + 1, p) || dfs(x, y + 1, i + 1, p) || dfs(x, y - 1, i + 1, p); p.pop(); b[x][y] = ch; return ok; };
    for (let r = 0; r < m && !path; r++) for (let c = 0; c < n && !path; c++) dfs(r, c, 0, []);
    if (path) found.push(w);
    A.step(path ? `Search the whole board for "${w}": found.` : `Search the whole board for "${w}": not found.`, A.grid('board', b, { hl: (path || []).map(([i, j]) => [`${i},${j}`, 'ok']) }), A.arr('found', found));
  }
  A.step('Each word needed its own full board search.', A.text('Result', JSON.stringify(found), 'ok'));
}
A.scenario('Classic', 'words = [oath, pea, eat, rain]', () => run(['oaan', 'etae', 'ihkr', 'iflv'], ['oath', 'pea', 'eat', 'rain']));
""",
        ),
        dict(
            name='Trie + backtracking',
            idea='Put all words in a trie and DFS the board once; the trie prunes any path that is not a prefix of some word.',
            approach=r"""
**Shared trie.** Build a trie of all words, storing the full word at its end node. DFS from every cell, following the trie child for
the cell's letter; mark cells as used (`'#'`) during the path. When a node holds a word, record it and clear it (no duplicates).
Prune leaf nodes once they are exhausted.

* Time: **O(m·n·3^L)** — from each cell, a path of length up to L branches into at most 3 new directions per step.
* Space: **O(total letters)** — the trie (plus O(L) recursion).
""",
            code=r"""
class WordSearchII {
    struct Node {
        std::array<std::unique_ptr<Node>, 26> children;
        std::string word;  // empty unless a word ends here
    };

public:
    std::vector<std::string> findWords(std::vector<std::string> board, const std::vector<std::string>& words) {
        Node root;
        for (const std::string& w : words) {
            Node* n = &root;
            for (char c : w) {
                std::unique_ptr<Node>& child = n->children[c - 'a'];
                if (child == nullptr) child = std::make_unique<Node>();
                n = child.get();
            }
            n->word = w;
        }
        std::vector<std::string> found;
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) dfs(board, r, c, &root, found);
        }
        return found;
    }

private:
    void dfs(std::vector<std::string>& board, int r, int c, Node* parent, std::vector<std::string>& found) {
        if (r < 0 || c < 0 || r >= std::ssize(board) || c >= std::ssize(board[0])) return;
        char ch = board[r][c];
        if (ch == '#' || parent->children[ch - 'a'] == nullptr) return;
        Node* node = parent->children[ch - 'a'].get();
        if (!node->word.empty()) {
            found.push_back(node->word);
            node->word.clear();
        }
        board[r][c] = '#';
        dfs(board, r + 1, c, node, found);
        dfs(board, r - 1, c, node, found);
        dfs(board, r, c + 1, node, found);
        dfs(board, r, c - 1, node, found);
        board[r][c] = ch;
    }
};
""",
            trace=r"""
function run(rows, words) {
  const b = rows.map(r => [...r]), m = b.length, n = b[0].length, found = [];
  const root = {}; words.forEach(w => { let t = root; for (const c of w) t = t[c] = t[c] || {}; t.$ = w; });
  A.step(`Put all the words (${words.join(', ')}) in one trie, then DFS the board, following only trie paths.`, A.grid('board', b), A.arr('words', words));
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) {
    if (!root[b[r][c]]) continue;
    const path = [];
    const dfs = (x, y, node) => {
      if (x < 0 || y < 0 || x >= m || y >= n || b[x][y] === '#' || !node[b[x][y]]) return;
      const ch = b[x][y], nx = node[ch]; path.push([x, y]);
      if (nx.$) { found.push(nx.$); A.step(`Path ${path.map(([i, j]) => rows[i][j]).join('')} spells "${nx.$}". Record it.`, A.grid('board', rows.map(rw => [...rw]), { hl: path.map(([i, j]) => [`${i},${j}`, 'ok']) }), A.arr('found', found, { hl: { [found.length - 1]: 'ok' } })); delete nx.$; }
      b[x][y] = '#';
      dfs(x + 1, y, nx); dfs(x - 1, y, nx); dfs(x, y + 1, nx); dfs(x, y - 1, nx);
      b[x][y] = ch; path.pop();
    };
    A.step(`Start at (${r},${c}) = '${b[r][c]}', which begins a trie path.`, A.grid('board', b, { hl: { [`${r},${c}`]: 'cur' } }), A.arr('found', found));
    dfs(r, c, root);
  }
  A.step(`Found: ${found.join(', ') || 'none'}. Paths that are not a prefix of any word were cut off immediately.`, A.text('Result', JSON.stringify(found), 'ok'));
}
A.scenario('Classic', 'words = [oath, pea, eat, rain]', () => run(['oaan', 'etae', 'ihkr', 'iflv'], ['oath', 'pea', 'eat', 'rain']));
""",
        ),
    ],
)
