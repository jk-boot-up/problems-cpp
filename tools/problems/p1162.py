"""1162. As Far from Land as Possible"""

PROBLEM = dict(
    num=1162,
    slug='as-far-from-land-as-possible',
    title='As Far from Land as Possible',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
In an `n × n` grid of `0` (water) and `1` (land), find a water cell whose Manhattan distance to the nearest land is as large as possible,
and return that distance. Return `-1` if there is no land or no water.

**Example**
```
[[1,0,1],[0,0,0],[1,0,1]] → 2
[[1,0,0],[0,0,0],[0,0,0]] → 4
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static AsFarFromLand solution;

TEST(examples) {
    expectEqual(2, solution.maxDistance({{1, 0, 1}, {0, 0, 0}, {1, 0, 1}}));
    expectEqual(4, solution.maxDistance({{1, 0, 0}, {0, 0, 0}, {0, 0, 0}}));
    expectEqual(-1, solution.maxDistance({{1, 1}, {1, 1}}));
    expectEqual(-1, solution.maxDistance({{0, 0}, {0, 0}}));
}
""",
    versions=[
        dict(
            name='Compare with all land cells',
            idea='Compute for each water cell the distance to the nearest land cell.',
            approach=r"""
**Brute force.** Nothing blocks the way, so the distance is the difference of the rows plus the difference of the columns. The result is the largest of the smallest distances.

* Time: **O(n⁴)** — up to `n²` water cells times `n²` land cells; the chart has no class above n³.
* Space: **O(n²)** — the list of land cells.
""",
            code=r"""
class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        std::vector<std::vector<int>> land;
        for (int r = 0; r < std::ssize(grid); ++r)
            for (int c = 0; c < std::ssize(grid); ++c)
                if (grid[r][c] == 1) land.push_back({r, c});
        if (land.empty()) return -1;
        int best = -1;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid); ++c) {
                if (grid[r][c] == 1) continue;
                int nearest = INT_MAX;
                for (const std::vector<int>& cell : land)
                    nearest = std::min(nearest, std::abs(cell[0] - r) + std::abs(cell[1] - c));
                best = std::max(best, nearest);
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(G) {
  const L = {}, W = []; G.forEach((q, r) => q.forEach((x, c) => (x ? (L[`${r},${c}`] = 'sel') : W.push([r, c])))); const K = Object.keys(L).map(k => k.split(',').map(Number)); let b = -1; A.step(`${K.length} land cell${K.length === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: L })); for (const [r, c] of W) { const D = K.map(([x, y]) => Math.abs(x - r) + Math.abs(y - c)), m = Math.min(...D), j = D.indexOf(m), n = m > b; if (n) b = m; A.step(`(${r}, ${c}): the nearest land is at distance ${m}${n ? ', a new maximum' : ''}.`, A.grid('grid', G, { hl: { ...L, [K[j].join(',')]: 'ok', [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four islands', '3 × 3 grid', () => run([[1, 0, 1], [0, 0, 0], [1, 0, 1]]));
A.scenario('Land in one corner', '3 × 3 grid', () => run([[1, 0, 0], [0, 0, 0], [0, 0, 0]]));
""",
        ),
        dict(
            name='Multi-source BFS',
            idea='Multi-source BFS from all land cells at once; the last water cell reached is the farthest.',
            approach=r"""
**All sources at once.** Put every land cell in the queue at distance 0 and BFS outward in 4 directions. On a grid without obstacles the
BFS distance equals the Manhattan distance to the nearest land. The number of BFS rounds needed to cover all water is the answer.

* Time: **O(n²)** — each cell enters the queue at most once.
* Space: **O(n²)** — the queue.
""",
            code=r"""
class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<std::vector<int>> dist(n, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 1) queue.push({r, c});
                else dist[r][c] = -1;
            }
        if (queue.empty() || std::ssize(queue) == n * n) return -1;
        int best = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!queue.empty()) {
            std::vector<int> p = std::move(queue.front());
            queue.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r < 0 || c < 0 || r >= n || c >= n || dist[r][c] != -1) continue;
                dist[r][c] = dist[p[0]][p[1]] + 1;
                best = std::max(best, dist[r][c]);
                queue.push({r, c});
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, d = g.map(r => r.map(v => (v ? 0 : ''))); let q = [];
  g.forEach((row, r) => row.forEach((v, c) => v && q.push([r, c])));
  A.step(`Start from all ${q.length} land cells at once (distance 0).`, A.grid('distance to land', d, { hl: Object.fromEntries(q.map(([r, c]) => [`${r},${c}`, 'ok'])) }));
  let level = 0;
  while (true) {
    const next = [];
    q.forEach(([r, c]) => [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dr, dc]) => { const a = r + dr, b = c + dc; if (a >= 0 && b >= 0 && a < n && b < n && d[a][b] === '') { d[a][b] = level + 1; next.push([a, b]); } }));
    if (!next.length) break;
    level++; q = next;
    A.step(`Round ${level}: ${next.length} water cell${next.length === 1 ? '' : 's'} are ${level} step${level === 1 ? '' : 's'} from the nearest land.`, A.grid('distance to land', d, { hl: Object.fromEntries(next.map(([a, b]) => [`${a},${b}`, 'cur'])) }));
  }
  A.step(`The last water cells were reached in round ${level}.`, A.text('Result', level || -1, 'ok'));
}
A.scenario('Four islands', '[[1,0,1],[0,0,0],[1,0,1]]', () => run([[1, 0, 1], [0, 0, 0], [1, 0, 1]]));
A.scenario('One corner', '[[1,0,0],[0,0,0],[0,0,0]]', () => run([[1, 0, 0], [0, 0, 0], [0, 0, 0]]));
""",
        ),
        dict(
            name='Two passes over the grid',
            idea='Distances come from the top left first, and from the bottom right afterwards.',
            approach=r"""
**DP without a queue.** A shortest way to land can be split into steps up or left and steps down or right. The first pass uses the neighbours above and on the left, the second one those below and on the right. After both, every distance is correct.

* Time: **O(n²)** — two passes.
* Space: **O(n²)** — the distances.
""",
            code=r"""
class AsFarFromLand {
public:
    int maxDistance(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid), far = 2 * n, best = 0;
        std::vector<std::vector<int>> d(n + 2, std::vector<int>(n + 2, far));
        for (int r = 1; r <= n; ++r)
            for (int c = 1; c <= n; ++c) d[r][c] = grid[r - 1][c - 1] == 1 ? 0 : 1 + std::min(d[r - 1][c], d[r][c - 1]);
        for (int r = n; r >= 1; --r) {
            for (int c = n; c >= 1; --c) {
                d[r][c] = std::min(d[r][c], 1 + std::min(d[r + 1][c], d[r][c + 1]));
                best = std::max(best, d[r][c]);
            }
        }
        return best == 0 || best >= far ? -1 : best;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  const n = G.length, D = G.map(r => r.map(() => '')), g = (r, c) => (D[r]?.[c] === undefined || D[r][c] === '∞' || D[r][c] === '' ? Infinity : D[r][c]), s = v => (v === Infinity ? '∞' : v); A.step('1 is land, 0 is water.', A.grid('grid', G)); for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { D[r][c] = G[r][c] ? 0 : s(1 + Math.min(g(r - 1, c), g(r, c - 1))); A.step(`First pass, (${r}, ${c}): ${G[r][c] ? 'land, 0' : D[r][c] === '∞' ? 'no land above or on the left' : `${D[r][c]} from above or the left`}.`, A.grid('distance', D, { hl: { [`${r},${c}`]: 'cur' } })); } for (let r = n - 1; r >= 0; r--) for (let c = n - 1; c >= 0; c--) { const o = D[r][c], v = Math.min(g(r, c), 1 + Math.min(g(r + 1, c), g(r, c + 1))); D[r][c] = s(v); if (o !== D[r][c]) A.step(`Second pass, (${r}, ${c}): ${D[r][c]} instead of ${o}.`, A.grid('distance', D, { hl: { [`${r},${c}`]: 'ok' } })); } const m = Math.max(...D.flat().map(x => (x === '∞' ? Infinity : x))), v = m === 0 || m === Infinity ? -1 : m; A.step(v < 0 ? 'Only one kind of cell exists.' : `The largest distance is ${v}.`, A.grid('distance', D, { hl: v < 0 ? {} : Object.fromEntries(D.flatMap((q, r) => q.map((x, c) => [r, c, x])).filter(t => t[2] === m).map(t => [`${t[0]},${t[1]}`, 'ok'])) }), A.text('Result', v, v < 0 ? 'bad' : 'ok'));
}
A.scenario('Four islands', '3 × 3 grid', () => run([[1, 0, 1], [0, 0, 0], [1, 0, 1]]));
A.scenario('Land in the last corner', '3 × 3 grid', () => run([[0, 0, 0], [0, 0, 0], [0, 0, 1]]));
""",
        ),
    ],
)
