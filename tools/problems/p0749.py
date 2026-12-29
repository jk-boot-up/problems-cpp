"""749. Contain Virus"""

PROBLEM = dict(
    num=749,
    slug='contain-virus',
    title='Contain Virus',
    diff='Hard',
    topic='Matrix',
    spec=r"""
Infected cells (1) spread every night to all neighbouring healthy cells (0) unless a wall is in between. Each day, one region can be surrounded completely with walls: the one that would infect the most healthy cells next. Return the number of walls used until the virus is contained or everything is infected.

**Example**
```
[[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]] → 10
[[1,1,1],[1,0,1],[1,1,1]]                                                 → 4
```

**Constraints**
* up to `50 × 50` cells; the region to choose is always unique
""",
    test=r"""
static ContainVirus solution;

TEST(examples) {
    expectEqual(
        10,
        solution.containVirus(
            {{0, 1, 0, 0, 0, 0, 0, 1}, {0, 1, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 0}}));
    expectEqual(4, solution.containVirus({{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
    expectEqual(13, solution.containVirus(
                        {{1, 1, 1, 0, 0, 0, 0, 0, 0}, {1, 0, 1, 0, 1, 1, 1, 1, 1}, {1, 1, 1, 0, 0, 0, 0, 0, 0}}));
    expectEqual(0, solution.containVirus({{1}}));
}
""",
    versions=[
        dict(
            name='Regions as sets of a union-find',
            idea='Join infected neighbours, then let every healthy cell look at the regions around it.',
            approach=r"""
**Look from the healthy side.** Each day, a union-find joins neighbouring infected cells. Every healthy cell then looks at its four neighbours: each infected one needs a wall, and each different region counts the cell as threatened once. After choosing the worst region, a healthy cell becomes infected if any other region touches it. No lists of cells and no recursion over the grid are needed.

* Time: **O(d · m · n)** — `d` days, at most about `m + n`; the union-find steps are practically constant.
* Space: **O(m · n)** — parents, counters and the next state.
""",
            code=r"""
class ContainVirus {
    inline static const std::vector<std::vector<int>> DIRS = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
    std::vector<int> parent;

public:
    int containVirus(const std::vector<std::vector<int>>& isInfected) {
        int m = std::ssize(isInfected), n = std::ssize(isInfected[0]), total = 0;
        std::vector<std::vector<int>> g(m);
        for (int r = 0; r < m; ++r) g[r] = isInfected[r];
        while (true) {
            joinRegions(g);
            std::vector<int> threatened(m * n);
            std::vector<int> walls(m * n);
            int worst = 0;
            for (int r = 0; r < m; ++r) {
                for (int c = 0; c < n; ++c) {
                    if (g[r][c] != 0) continue;
                    std::vector<int> around = regionsAround(g, r, c);
                    for (int i = 0; i < 4; ++i) {
                        if (around[i] < 0) continue;
                        ++walls[around[i]];
                        bool known = false;
                        for (int j = 0; j < i; ++j) known |= around[j] == around[i];
                        if (!known) ++threatened[around[i]];
                    }
                }
            }
            for (int i = 0; i < m * n; ++i)
                if (threatened[i] > threatened[worst]) worst = i;
            if (threatened[worst] == 0) return total;
            total += walls[worst];
            g = nextDay(g, worst);
        }
    }

private:
    void joinRegions(const std::vector<std::vector<int>>& g) {
        int m = std::ssize(g), n = std::ssize(g[0]);
        parent = std::vector<int>(m * n);
        for (int i = 0; i < m * n; ++i) parent[i] = i;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (g[r][c] != 1) continue;
                if (r > 0 && g[r - 1][c] == 1) parent[find(r * n + c)] = find((r - 1) * n + c);
                if (c > 0 && g[r][c - 1] == 1) parent[find(r * n + c)] = find(r * n + c - 1);
            }
        }
    }

    std::vector<int> regionsAround(const std::vector<std::vector<int>>& g, int r, int c) {
        std::vector<int> around(4);
        for (int i = 0; i < 4; ++i) {
            int a = r + DIRS[i][0], b = c + DIRS[i][1];
            bool infected = a >= 0 && b >= 0 && a < std::ssize(g) && b < std::ssize(g[0]) && g[a][b] == 1;
            around[i] = infected ? find(a * static_cast<int>(g[0].size()) + b) : -1;
        }
        return around;
    }

    std::vector<std::vector<int>> nextDay(const std::vector<std::vector<int>>& g, int isolated) {
        int m = std::ssize(g), n = std::ssize(g[0]);
        std::vector<std::vector<int>> next(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                next[r][c] = g[r][c] == 1 && find(r * n + c) == isolated ? -1 : g[r][c];
                if (g[r][c] != 0) continue;
                for (int region : regionsAround(g, r, c))
                    if (region >= 0 && region != isolated) next[r][c] = 1;
            }
        }
        return next;
    }

    int find(int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(G) {
  G = G.map(r => r.slice()); const m = G.length, n = G[0].length, D = [[0, 1], [1, 0], [0, -1], [-1, 0]], N = 'ABCDEFGH'; let t = 0; A.step('Infected cells are 1.', A.grid('world', G, { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'bad']] : [])))) })); for (let day = 1; ; day++) { const P = {}, find = k => (P[k] === k ? k : find(P[k])); G.forEach((r, i) => r.forEach((x, j) => { if (x !== 1) return; const k = `${i},${j}`; P[k] = k; for (const q of [`${i - 1},${j}`, `${i},${j - 1}`]) if (q in P) P[find(k)] = find(q); })); const R = [...new Set(Object.keys(P).map(find))]; if (!R.length) break; const T = R.map(() => 0), W = R.map(() => 0), H = {}, id = k => R.indexOf(find(k)); G.forEach((r, i) => r.forEach((x, j) => { if (x) return; const S = D.map(([a, b]) => `${i + a},${j + b}`).filter(k => k in P).map(id); S.forEach(q => W[q]++); new Set(S).forEach(q => T[q]++); if (S.length) H[`${i},${j}`] = S; })); const V = () => A.grid('regions', G.map((r, i) => r.map((x, j) => (x === 1 ? N[id(`${i},${j}`)] : x < 0 ? '■' : ''))), { hl: Object.fromEntries([...Object.keys(P).map(k => [k, 'bad']), ...Object.keys(H).map(k => [k, 'alt'])]) }); if (T.every(x => !x)) break; A.step(`Day ${day}: joining neighbours gives ${R.length} region${R.length > 1 ? 's' : ''}.`, V(), A.map('threatened cells', Object.fromEntries(R.map((_, i) => [N[i], T[i]]))), A.map('walls needed', Object.fromEntries(R.map((_, i) => [N[i], W[i]])))); const w = T.indexOf(Math.max(...T)); t += W[w]; A.step(`Isolate region ${N[w]} with ${W[w]} walls.`, V(), A.vars({ walls: t })); const X = G.map(r => r.slice()); Object.keys(P).forEach(k => { const [r, c] = k.split(','); if (id(k) === w) X[r][c] = -1; }); Object.entries(H).forEach(([k, S]) => { const [r, c] = k.split(','); if (S.some(q => q !== w)) X[r][c] = 1; }); G = X; } A.step('No healthy cell is in danger. ■ is isolated.', A.grid('world', G.map(r => r.map(x => (x < 0 ? '■' : x))))); A.step(`${t} walls.`, A.text('Result', t, 'ok'));
}
A.scenario('Two regions', '4 × 8', () => run([[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Healthy cell inside', '3 × 3', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
""",
        ),
        dict(
            name='Simulate day by day',
            idea='Find all regions, isolate the one that threatens most cells, and let the others grow.',
            approach=r"""
**Three steps per day.** (1) Flood fill finds each region, the different healthy cells it threatens, and the number of walls: one per border between an infected and a healthy cell, so one healthy cell can need several. (2) Mark the most dangerous region as isolated (-1) and count its walls. (3) All other regions infect their threatened cells.

* Time: **O(d · m · n)** — `d` days, at most about `m + n`.
* Space: **O(m · n)** — marks and lists of cells.
""",
            code=r"""
class ContainVirus {
public:
    int containVirus(const std::vector<std::vector<int>>& isInfected) {
        std::vector<std::vector<int>> g(isInfected.size());
        for (int r = 0; r < std::ssize(g); ++r) g[r] = isInfected[r];
        for (int total = 0;;) {
            std::vector<Region*> regions;
            std::vector<std::vector<bool>> seen(g.size(), std::vector<bool>(g[0].size()));
            std::vector<std::vector<int>> stamp(g.size(), std::vector<int>(g[0].size()));
            for (int r = 0; r < std::ssize(g); ++r) {
                for (int c = 0; c < std::ssize(g[0]); ++c) {
                    if (g[r][c] != 1 || seen[r][c]) continue;
                    Region* region = new Region();
                    regions.push_back(region);
                    explore(g, r, c, seen, stamp, static_cast<int>(regions.size()), region);
                }
            }
            Region* worst = nullptr;
            for (Region* x : regions)
                if (worst == nullptr || std::ssize(x->threatened) > std::ssize(worst->threatened)) worst = x;
            if (worst == nullptr || worst->threatened.empty()) return total;
            total += worst->walls;
            for (const std::vector<int>& p : worst->cells) g[p[0]][p[1]] = -1;
            for (Region* x : regions)
                if (x != worst)
                    for (const std::vector<int>& p : x->threatened) g[p[0]][p[1]] = 1;
        }
    }

private:
    struct Region {
        std::vector<std::vector<int>> cells;
        std::vector<std::vector<int>> threatened;
        int walls = 0;
    };

    void explore(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<bool>>& seen,
                 std::vector<std::vector<int>>& stamp, int id, Region* region) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g[0]) || g[r][c] == -1) return;
        if (g[r][c] == 0) {
            ++region->walls;
            if (stamp[r][c] != id) region->threatened.push_back({r, c});
            stamp[r][c] = id;
            return;
        }
        if (seen[r][c]) return;
        seen[r][c] = true;
        region->cells.push_back({r, c});
        explore(g, r + 1, c, seen, stamp, id, region);
        explore(g, r - 1, c, seen, stamp, id, region);
        explore(g, r, c + 1, seen, stamp, id, region);
        explore(g, r, c - 1, seen, stamp, id, region);
    }
};
""",
            trace=r"""
function run(G) {
  G = G.map(r => r.slice()); const S = () => G.map(r => r.map(x => (x < 0 ? '■' : x))); let t = 0; A.step('Infected cells are 1.', A.grid('world', S(), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, 'bad']] : [])))) })); for (let day = 1; ; day++) { const X = new Set(), Q = []; G.forEach((q, i) => q.forEach((v, j) => { if (v !== 1 || X.has(`${i},${j}`)) return; const R = { c: [], t: new Set(), w: 0 }, st = [[i, j]]; X.add(`${i},${j}`); while (st.length) { const [r, c] = st.pop(); R.c.push(`${r},${c}`); for (const [a, b] of [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]) { const y = G[a]?.[b], k = `${a},${b}`; if (y === 0) { R.w++; R.t.add(k); } if (y === 1 && !X.has(k)) { X.add(k); st.push([a, b]); } } } Q.push(R); })); if (!Q.length || Q.every(R => !R.t.size)) break; const W = Q.reduce((a, b) => (b.t.size > a.t.size ? b : a)), h = {}; Q.forEach(R => { R.c.forEach(k => (h[k] = R === W ? 'cur' : 'bad')); R.t.forEach(k => (h[k] = 'alt')); }); A.step(`Day ${day}: ${Q.length > 1 ? `the regions threaten ${Q.map(R => R.t.size).join(' and ')} cells` : `the only region threatens ${W.t.size} cell${W.t.size > 1 ? 's' : ''}`}. Isolate the ${Q.length > 1 ? 'worst' : 'region'} with ${W.w} walls.`, A.grid('world', S(), { hl: h }), A.vars({ walls: t += W.w })); W.c.forEach(k => { const [r, c] = k.split(','); G[r][c] = -1; }); Q.forEach(R => R !== W && R.t.forEach(k => { const [r, c] = k.split(','); G[r][c] = 1; })); A.step(Q.length > 1 ? 'The others spread at night. ■ is isolated.' : 'Nothing spreads any more. ■ is isolated.', A.grid('world', S(), { hl: Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (x ? [[`${i},${j}`, x < 0 ? 'ok' : 'bad']] : [])))) })); } A.step('No healthy cell is in danger.', A.grid('world', S())); A.step(`${t} walls.`, A.text('Result', t, 'ok'));
}
A.scenario('Two regions', '4 × 8', () => run([[0, 1, 0, 0, 0, 0, 0, 1], [0, 1, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0]]));
A.scenario('Healthy cell inside', '3 × 3', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
""",
        ),
    ],
)
