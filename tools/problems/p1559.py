"""1559. Detect Cycles in 2D Grid"""

PROBLEM = dict(
    num=1559,
    slug='detect-cycles-in-2d-grid',
    title='Detect Cycles in 2D Grid',
    diff='Medium',
    topic='Union Find',
    spec=r"""
Return whether the grid contains a cycle of cells with the same letter: at least 4 cells, moving in four directions, without going straight back to the previous cell.

**Example**
```
[[a,a,a,a],[a,b,b,a],[a,b,b,a],[a,a,a,a]] → true
[[a,b,b],[b,z,b],[b,b,a]]                 → false
```

**Constraints**
* `1 <= m, n <= 500`
""",
    test=r"""
static CyclesInGrid solution;

static bool solve(const std::vector<std::string>& rows) {
    std::vector<std::string> g(rows.size());
    for (int i = 0; i < std::ssize(g); ++i) g[i] = rows[i];
    return solution.containsCycle(g);
}

TEST(examples) {
    expectTrue(solve({"aaaa", "abba", "abba", "aaaa"}));
    expectTrue(solve({"ccca", "cdcc", "ccec", "fccc"}));
    expectFalse(solve({"abb", "bzb", "bba"}));
    expectFalse(solve({"aaa"}));
}
""",
    versions=[
        dict(
            name='Depth-first search with the previous cell',
            idea='A visited cell that is not the one we came from proves a cycle.',
            approach=r"""
**Search each region.** From each unvisited cell, visit all equal neighbours. Skip only the cell from which we came; any other visited neighbour is reached in a second way. An explicit stack avoids deep recursion.

* Time: **O(m · n)** — each cell once.
* Space: **O(m · n)** — marks and stack.
""",
            code=r"""
class CyclesInGrid {
public:
    bool containsCycle(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<bool> seen(m * n);
        std::vector<std::vector<int>> directions = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
        for (int start = 0; start < m * n; ++start) {
            if (seen[start]) continue;
            seen[start] = true;
            std::stack<std::vector<int>> stack;
            stack.push({start, -1});
            while (!stack.empty()) {
                std::vector<int> s = std::move(stack.top());
                stack.pop();
                int r = s[0] / n, c = s[0] % n;
                for (const std::vector<int>& d : directions) {
                    int x = r + d[0], y = c + d[1], to = x * n + y;
                    if (x < 0 || y < 0 || x == m || y == n || grid[x][y] != grid[r][c] || to == s[1]) continue;
                    if (seen[to]) return true;
                    seen[to] = true;
                    stack.push({to, s[0]});
                }
            }
        }
        return false;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(R) {
  const m = R.length, n = R[0].length, G = R.map(r => [...r]), S = {}; A.step('Search every region of equal letters.', A.grid('grid', G)); for (let i = 0; i < m * n; i++) { const k0 = `${Math.floor(i / n)},${i % n}`; if (S[k0]) continue; S[k0] = 'sel'; const Q = [[Math.floor(i / n), i % n, -1, -1]]; while (Q.length) { const [r, c, a, b] = Q.pop(), h = {}; for (const [x, y] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) { if (x < 0 || y < 0 || x >= m || y >= n || R[x][y] !== R[r][c] || (x === a && y === b)) continue; if (S[`${x},${y}`]) { A.step(`From (${r}, ${c}), the neighbour (${x}, ${y}) was visited already: a cycle.`, A.grid('grid', G, { hl: { ...S, [`${r},${c}`]: 'cur', [`${x},${y}`]: 'ok' } }), A.text('Result', true, 'ok')); return; } S[`${x},${y}`] = 'sel'; h[`${x},${y}`] = 'alt'; Q.push([x, y, r, c]); } A.step(`Visit (${r}, ${c}): ${Object.keys(h).length} new neighbour${Object.keys(h).length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: { ...S, ...h, [`${r},${c}`]: 'cur' } })); } } A.step('All cells are visited without a cycle.', A.text('Result', false, 'bad'));
}
A.scenario('Ring of a', '3 × 3', () => run(['aaa', 'aba', 'aaa']));
A.scenario('Almost a ring', '3 × 3', () => run(['abb', 'bzb', 'bba']));
""",
        ),
        dict(
            name='Union with right and lower neighbour',
            idea='An edge between two cells that are already connected closes a cycle.',
            approach=r"""
**Each edge once.** Connect every cell with its right and its lower neighbour if the letters are equal. If both already belong to the same group, there are now two different ways between them: a cycle. Cycles in a grid automatically have at least 4 cells.

* Time: **O(m · n)** — practically; two unions per cell with path halving.
* Space: **O(m · n)** — the parent array.
""",
            code=r"""
class CyclesInGrid {
public:
    bool containsCycle(const std::vector<std::string>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<int> parent(m * n);
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (c + 1 < n && grid[r][c] == grid[r][c + 1] && !union_(parent, r * n + c, r * n + c + 1)) return true;
                if (r + 1 < m && grid[r][c] == grid[r + 1][c] && !union_(parent, r * n + c, r * n + n + c)) return true;
            }
        }
        return false;
    }

private:
    bool union_(std::vector<int>& parent, int a, int b) {
        a = find(parent, a);
        b = find(parent, b);
        parent[a] = b;
        return a != b;
    }

    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(R) {
  const m = R.length, n = R[0].length, p = [...Array(m * n).keys()], f = x => (p[x] === x ? x : f(p[x])), G = R.map(r => [...r]), K = i => `${Math.floor(i / n)},${i % n}`; A.step('Connect equal neighbours to the right and below.', A.grid('grid', G)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const a = r * n + c, E = []; if (c + 1 < n && R[r][c] === R[r][c + 1]) E.push(a + 1); if (r + 1 < m && R[r][c] === R[r + 1][c]) E.push(a + n); for (const b of E) { if (f(a) === f(b)) { const g = f(a), hl = Object.fromEntries(p.map((_, i) => [K(i), f(i) === g ? 'sel' : ''])); A.step(`(${K(a)}) and (${K(b)}) are connected already: a cycle.`, A.grid('grid', G, { hl: { ...hl, [K(a)]: 'ok', [K(b)]: 'ok' } }), A.text('Result', true, 'ok')); return; } p[f(a)] = f(b); } if (E.length) A.step(`(${K(a)}): connect with ${E.map(b => `(${K(b)})`).join(' and ')}.`, A.grid('grid', G, { hl: { ...Object.fromEntries(p.map((_, i) => [K(i), f(i) === f(a) ? 'sel' : ''])), [K(a)]: 'cur' } })); } A.step('No edge closed a cycle.', A.text('Result', false, 'bad'));
}
A.scenario('Ring of a', '3 × 3', () => run(['aaa', 'aba', 'aaa']));
A.scenario('Almost a ring', '3 × 3', () => run(['abb', 'bzb', 'bba']));
""",
        ),
    ],
)
