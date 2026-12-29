"""407. Trapping Rain Water II"""

PROBLEM = dict(
    num=407,
    slug='trapping-rain-water-ii',
    title='Trapping Rain Water II',
    diff='Hard',
    topic='Heap',
    spec=r"""
`heightMap[r][c]` is the height of a cell in a grid. Return how much water it can hold after rain.

**Example**
```
[[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]                        → 4
[[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]      → 10
```

**Constraints**
* `1 <= m, n <= 200`
""",
    test=r"""
static TrappingRainWaterII solution;

TEST(examples) {
    expectEqual(4, solution.trapRainWater({{1, 4, 3, 1, 3, 2}, {3, 2, 1, 3, 2, 4}, {2, 3, 3, 2, 3, 1}}));
    expectEqual(10, solution.trapRainWater(
                        {{3, 3, 3, 3, 3}, {3, 2, 2, 2, 3}, {3, 2, 1, 2, 3}, {3, 2, 2, 2, 3}, {3, 3, 3, 3, 3}}));
    expectEqual(0, solution.trapRainWater({{1, 2}, {3, 4}}));
    expectEqual(14, solution.trapRainWater(
                        {{12, 13, 1, 12}, {13, 4, 13, 12}, {13, 8, 10, 12}, {12, 13, 12, 12}, {13, 13, 13, 13}}));
}
""",
    versions=[
        dict(
            name='Lower the level until stable',
            idea='Fill everything to the top, then let water run off until nothing changes.',
            approach=r"""
**Relaxation.** Start inner cells at an unlimited level and border cells at their height. A cell's level is `max(height, lowest neighbouring level)`. Repeat sweeps until no level drops.

* Time: **O((m · n)²)** — up to m · n sweeps in the worst case.
* Space: **O(m · n)** — the levels.
""",
            code=r"""
class TrappingRainWaterII {
public:
    int trapRainWater(const std::vector<std::vector<int>>& heightMap) {
        int m = std::ssize(heightMap), n = std::ssize(heightMap[0]), water = 0;
        std::vector<std::vector<int>> level(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                level[r][c] = r == 0 || c == 0 || r == m - 1 || c == n - 1 ? heightMap[r][c] : INT_MAX;
        for (bool changed = true; changed;) {
            changed = false;
            for (int r = 1; r < m - 1; ++r) {
                for (int c = 1; c < n - 1; ++c) {
                    int low = std::min(std::min(level[r - 1][c], level[r + 1][c]),
                                       std::min(level[r][c - 1], level[r][c + 1]));
                    int next = std::max(heightMap[r][c], low);
                    if (next < level[r][c]) {
                        level[r][c] = next;
                        changed = true;
                    }
                }
            }
        }
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) water += level[r][c] - heightMap[r][c];
        return water;
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, L = g.map((r, i) => r.map((x, j) => (i && j && i < m - 1 && j < n - 1 ? Infinity : x))), V = hl => A.grid('water level', L.map(r => r.map(x => x === Infinity ? '∞' : x)), { hl }); A.step('Heights of the ground.', A.grid('height', g)); A.step('Fill the inside without limit. Only border levels are fixed.', V({}));
  for (let s = 1, ch = true; ch; s++) { ch = false; const hl = {}; for (let r = 1; r < m - 1; r++) for (let c = 1; c < n - 1; c++) { const x = Math.max(g[r][c], Math.min(L[r - 1][c], L[r + 1][c], L[r][c - 1], L[r][c + 1])); if (x < L[r][c]) { L[r][c] = x; ch = true; hl[`${r},${c}`] = 'cur'; } } A.step(ch ? `Sweep ${s}: the marked levels drop to their lowest outlet.` : `Sweep ${s}: nothing changes, so the water is still.`, A.grid('height', g), V(hl)); }
  const w = L.flat().reduce((a, x, i) => a + x - g.flat()[i], 0); A.step(`Trapped water: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two small pools', '3 × 6', () => run([[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]));
""",
        ),
        dict(
            name='Flood from the lowest border',
            idea='Water can only escape over the border, so close in from the outside, always from the lowest wall.',
            approach=r"""
**Shrinking wall.** Put all border cells into a min-heap. Take the lowest wall `h`; everything outside it is at least as high. For each unvisited neighbour, water rises to `h`, so it holds `max(0, h - height)`.
The neighbour joins the wall with level `max(h, height)`.

* Time: **O(m · n · log(m · n))** — each cell enters the heap once.
* Space: **O(m · n)** — heap and visited marks.
""",
            code=r"""
class TrappingRainWaterII {
public:
    int trapRainWater(const std::vector<std::vector<int>>& heightMap) {
        int m = std::ssize(heightMap), n = std::ssize(heightMap[0]), water = 0;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        auto wallOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[2] > b[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(wallOrder)> wall(wallOrder);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (r > 0 && c > 0 && r < m - 1 && c < n - 1) continue;
                seen[r][c] = true;
                wall.push({r, c, heightMap[r][c]});
            }
        }
        std::vector<int> d = {0, 1, 0, -1, 0};
        while (!wall.empty()) {
            std::vector<int> w = wall.top();
            wall.pop();
            for (int i = 0; i < 4; ++i) {
                int r = w[0] + d[i], c = w[1] + d[i + 1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                water += std::max(0, w[2] - heightMap[r][c]);
                wall.push({r, c, std::max(w[2], heightMap[r][c])});
            }
        }
        return water;
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, lev = g.map((r, i) => r.map((x, j) => (i && j && i < m - 1 && j < n - 1 ? '' : x))); let W = [], w = 0; g.forEach((r, i) => r.forEach((x, j) => { if (lev[i][j] !== '') W.push([i, j, x]); }));
  A.step('The border cells form the first wall.', A.grid('height', g, { hl: Object.fromEntries(W.map(q => [`${q[0]},${q[1]}`, 'sel'])) }), A.vars({ water: 0 }));
  while (W.length) { W.sort((a, b) => a[2] - b[2]); const [i, j, h] = W.shift(), hl = { [`${i},${j}`]: 'cur' }, say = []; for (const [a, b] of [[i, j + 1], [i + 1, j], [i, j - 1], [i - 1, j]]) if (lev[a]?.[b] === '') { const q = Math.max(0, h - g[a][b]); w += q; lev[a][b] = Math.max(h, g[a][b]); W.push([a, b, lev[a][b]]); hl[`${a},${b}`] = q ? 'ok' : 'alt'; say.push(`${g[a][b]} ${q ? `holds ${q}` : 'stays dry'}`); } if (say.length) A.step(`Lowest wall that still touches something: ${h}. Inside neighbour${say.length > 1 ? 's' : ''}: ${say.join(', ')}.`, A.grid('height', g, { hl }), A.grid('water level', lev), A.vars({ water: w })); }
  A.step(`Trapped water: ${w}.`, A.grid('water level', lev), A.text('Result', w, 'ok'));
}
A.scenario('Two small pools', '3 × 6', () => run([[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]));
A.scenario('One bowl', '5 × 5', () => run([[3, 3, 3, 3, 3], [3, 2, 2, 2, 3], [3, 2, 1, 2, 3], [3, 2, 2, 2, 3], [3, 3, 3, 3, 3]]));
""",
        ),
    ],
)
