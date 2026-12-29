"""542. 01 Matrix"""

PROBLEM = dict(
    num=542,
    slug='01-matrix',
    title='01 Matrix',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
For each cell of a binary matrix, return the distance to the nearest 0 (moving in four directions).

**Example**
```
[[0,0,0],[0,1,0],[1,1,1]] → [[0,0,0],[0,1,0],[1,2,1]]
```

**Constraints**
* `1 <= m * n <= 10^4`, at least one 0
""",
    test=r"""
static ZeroOneMatrix solution;

TEST(examples) {
    expectEqual({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}, solution.updateMatrix({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
    expectEqual({{0, 0, 0}, {0, 1, 0}, {1, 2, 1}}, solution.updateMatrix({{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}));
    expectEqual({{4, 3, 2, 1, 0}}, solution.updateMatrix({{1, 1, 1, 1, 0}}));
    expectEqual({{2, 1, 2}, {1, 0, 1}, {2, 1, 2}}, solution.updateMatrix({{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
}
""",
    versions=[
        dict(
            name='Search from each cell',
            idea='Run a BFS from every 1 until a 0 is found.',
            approach=r"""
**One search per cell.** Simple, but cells far away from any 0 search almost the entire matrix.

* Time: **O((m · n)²)** — a BFS for each cell.
* Space: **O(m · n)** — queue and visited marks.
""",
            code=r"""
class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        std::vector<std::vector<int>> d(mat.size(), std::vector<int>(mat[0].size()));
        for (int r = 0; r < std::ssize(mat); ++r)
            for (int c = 0; c < std::ssize(mat[0]); ++c) d[r][c] = nearest(mat, r, c);
        return d;
    }

private:
    int nearest(const std::vector<std::vector<int>>& mat, int r0, int c0) {
        std::vector<std::vector<bool>> seen(mat.size(), std::vector<bool>(mat[0].size()));
        std::queue<std::vector<int>> queue;
        queue.push({r0, c0, 0});
        while (true) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == std::ssize(mat) || c == std::ssize(mat[0]) || seen[r][c]) continue;
            if (mat[r][c] == 0) return q[2];
            seen[r][c] = true;
            queue.push({r + 1, c, q[2] + 1});
            queue.push({r - 1, c, q[2] + 1});
            queue.push({r, c + 1, q[2] + 1});
            queue.push({r, c - 1, q[2] + 1});
        }
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(M) {
  const d = M.map(r => r.map(x => (x ? '' : 0))); A.step('Start a search at every 1.', A.grid('mat', M)); M.forEach((r, i) => r.forEach((x, j) => { if (!x) return; const s = { [`${i},${j}`]: 'cur' }; let L = [[i, j]], k = 0; for (; ;) { const z = L.find(([a, b]) => !M[a][b]); if (z) { s[z] = 'ok'; break; } const N = []; L.forEach(([a, b]) => [[a + 1, b], [a - 1, b], [a, b + 1], [a, b - 1]].forEach(q => { if (M[q[0]]?.[q[1]] !== undefined && !s[q]) { s[q] = 'sel'; N.push(q); } })); L = N; k++; } d[i][j] = k; A.step(`From (${i}, ${j}): ${Object.keys(s).length} cells looked at, distance ${k}.`, A.grid('mat', M, { hl: s }), A.grid('distance', d)); })); A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('Zeros at the top', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]]));
""",
        ),
        dict(
            name='BFS from all zeros',
            idea='Start with every 0 in the queue; the distance grows by one with each ring.',
            approach=r"""
**Many sources.** Put all zeros in the queue with distance 0. The first time a cell is reached is along a shortest path to its nearest 0.

* Time: **O(m · n)** — each cell enters the queue once.
* Space: **O(m · n)** — the queue.
""",
            code=r"""
class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<std::vector<int>> d(m, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                d[r][c] = mat[r][c] == 0 ? 0 : -1;
                if (d[r][c] == 0) queue.push({r, c});
            }
        }
        std::vector<int> step = {0, 1, 0, -1, 0};
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + step[i], c = q[1] + step[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || d[r][c] >= 0) continue;
                d[r][c] = d[q[0]][q[1]] + 1;
                queue.push({r, c});
            }
        }
        return d;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M) {
  const d = M.map(r => r.map(x => (x ? '' : 0))); let L = []; M.forEach((r, i) => r.forEach((x, j) => x || L.push([i, j]))); A.step('All zeros start in the queue.', A.grid('distance', d, { hl: Object.fromEntries(L.map(q => [q, 'cur'])) })); for (let k = 1; L.length; k++) { const N = []; L.forEach(([a, b]) => [[a + 1, b], [a - 1, b], [a, b + 1], [a, b - 1]].forEach(q => { if (d[q[0]]?.[q[1]] === '') { d[q[0]][q[1]] = k; N.push(q); } })); A.step(N.length ? `Ring ${k}: ${N.length} cell${N.length > 1 ? 's' : ''}.` : 'Nothing new is reached.', A.grid('distance', d, { hl: Object.fromEntries(N.map(q => [q, 'ok'])) })); L = N; } A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('One zero in the corner', '3 × 4', () => run([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0]]));
""",
        ),
        dict(
            name='Two sweeps',
            idea='The nearest 0 is reached through a neighbour: look up and left first, then down and right.',
            approach=r"""
**Dynamic programming in two directions.** A shortest way to a 0 never needs to zigzag: some shortest path only uses one vertical and one horizontal direction. The first sweep takes the distance from the upper and left neighbours, the second from the lower and right ones.

* Time: **O(m · n)** — two passes.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class ZeroOneMatrix {
public:
    std::vector<std::vector<int>> updateMatrix(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]), far = m + n;
        std::vector<std::vector<int>> d(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (mat[r][c] == 0) continue;
                d[r][c] = far;
                if (r > 0) d[r][c] = std::min(d[r][c], d[r - 1][c] + 1);
                if (c > 0) d[r][c] = std::min(d[r][c], d[r][c - 1] + 1);
            }
        }
        for (int r = m - 1; r >= 0; --r) {
            for (int c = n - 1; c >= 0; --c) {
                if (r < m - 1) d[r][c] = std::min(d[r][c], d[r + 1][c] + 1);
                if (c < n - 1) d[r][c] = std::min(d[r][c], d[r][c + 1] + 1);
            }
        }
        return d;
    }
};
""",
            trace=r"""
function run(M) {
  const m = M.length, n = M[0].length, d = M.map(r => r.map(x => (x ? '∞' : 0))), v = x => (x === '∞' || x === undefined ? 1e9 : x); A.step('Cells with 0 have distance 0.', A.grid('mat', M), A.grid('distance', d)); for (let r = 0; r < m; r++) { const hl = {}; for (let c = 0; c < n; c++) { const b = Math.min(v(d[r - 1]?.[c]), v(d[r][c - 1])) + 1; if (b < v(d[r][c])) { d[r][c] = b; hl[`${r},${c}`] = 'cur'; } } A.step(`Downwards, row ${r}: use the upper and left neighbours.`, A.grid('distance', d, { hl })); } for (let r = m - 1; r >= 0; r--) { const hl = {}; for (let c = n - 1; c >= 0; c--) { const b = Math.min(v(d[r + 1]?.[c]), v(d[r][c + 1])) + 1; if (b < v(d[r][c])) { d[r][c] = b; hl[`${r},${c}`] = 'ok'; } } A.step(`Upwards, row ${r}: use the lower and right neighbours.`, A.grid('distance', d, { hl })); } A.step('Every distance is final.', A.grid('Result', d));
}
A.scenario('Zeros at the top', '3 × 3', () => run([[0, 0, 0], [0, 1, 0], [1, 1, 1]]));
A.scenario('One zero in the corner', '3 × 4', () => run([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0]]));
""",
        ),
    ],
)
